"""Finds duplicate files: a worker thread wakes the window, and a table folds.

The window sleeps until the worker calls `App.wake`, so nothing polls. Each
group of identical files is a CUI 1.6 `table_group_row`; Next opens the next
group and scrolls to it with `table_reveal_row`. Nothing is deleted.

    python examples/dupes.py [folder]
"""

from __future__ import annotations

import hashlib
import os
import queue
import sys
import threading
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path

import cui

COLUMNS = [
    cui.TableColumn(title="File", width=cui.grow(1)),
    cui.TableColumn(title="Size", width=cui.px(110), align=cui.ALIGN_END),
]


def size_text(n: float) -> str:
    for unit in ("B", "KB", "MB"):
        if n < 1000:
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1000
    return f"{n:.1f} GB"


@dataclass
class Group:
    size: int
    files: list[Path]
    open: bool = True

    @property
    def wasted(self) -> int:
        return self.size * (len(self.files) - 1)


@dataclass
class Scan:
    """Hashes files on a thread. The UI thread takes results from `found`."""

    root: Path
    wake: Callable[[], None]
    found: queue.SimpleQueue[tuple[str, int, Path]] = field(
        default_factory=queue.SimpleQueue
    )
    hashed: int = 0
    total: int = 0
    done: bool = False

    def __post_init__(self) -> None:
        self.cancel = threading.Event()
        self.thread = threading.Thread(target=self.work)

    def start(self) -> None:
        self.thread.start()

    def stop(self) -> None:
        self.cancel.set()
        self.thread.join()

    def candidates(self) -> Iterator[tuple[int, Path]]:
        """Files that share their size with another; only those can be equal."""
        sizes: dict[int, list[Path]] = {}
        inodes = set()  # a hard link takes no space of its own
        for folder, _, names in os.walk(self.root):
            if self.cancel.is_set():
                return
            for name in names:
                p = Path(folder, name)
                try:
                    st = p.stat(follow_symlinks=False)
                except OSError:
                    continue
                inode = (st.st_dev, st.st_ino)
                if p.is_symlink() or not p.is_file() or not st.st_size:
                    continue
                if inode not in inodes:
                    inodes.add(inode)
                    sizes.setdefault(st.st_size, []).append(p)
        for size, files in sizes.items():
            if len(files) > 1:
                yield from ((size, p) for p in files)

    def work(self) -> None:
        todo = list(self.candidates())
        self.total = len(todo)
        for size, p in todo:
            if self.cancel.is_set():
                return
            try:
                with p.open("rb") as f:
                    digest = hashlib.file_digest(f, "sha256").hexdigest()
            except OSError:
                digest = ""
            if digest:
                self.found.put((digest, size, p))
            self.hashed += 1
            self.wake()  # calls made before the next frame draw only one
        self.done = True
        self.wake()


@dataclass
class Dupes:
    scan: Scan
    by_digest: dict[str, Group] = field(default_factory=dict)
    current: str = ""  # the digest Next went to
    reveal: int = 0  # frames left to scroll to it

    def take(self) -> None:
        while not self.scan.found.empty():
            digest, size, path = self.scan.found.get()
            self.by_digest.setdefault(digest, Group(size, [])).files.append(path)

    def groups(self) -> list[tuple[str, Group]]:
        """Groups of two or more, the most wasted space first."""
        found = [(d, g) for d, g in self.by_digest.items() if len(g.files) > 1]
        return sorted(found, key=lambda dg: (-dg[1].wasted, dg[0]))

    def next(self, groups: list[tuple[str, Group]]) -> None:
        digests = [d for d, _ in groups]
        at = digests.index(self.current) if self.current in digests else -1
        self.current, group = groups[(at + 1) % len(groups)]
        group.open = True
        self.reveal = 2  # a group just opened is laid out one frame later

    def table(self, ui: cui.Context, groups: list[tuple[str, Group]]) -> None:
        row = 0  # table_reveal_row counts file rows, not group rows
        target = -1
        with ui.table("files", COLUMNS, height=cui.FILL) as t:
            if not t:
                return
            for digest, g in groups:
                _, g.open = ui.table_group_row(g.open)
                ui.table_cell_text(f"{len(g.files)} x {g.files[0].name}")
                ui.table_cell_text(f"{size_text(g.wasted)} extra")
                if not g.open:
                    continue
                for p in g.files:
                    ui.table_row(digest == self.current)
                    ui.table_cell_text(str(p.relative_to(self.scan.root)))
                    ui.table_cell_text(size_text(g.size))
                    row += 1
                if digest == self.current:
                    target = row - 1
            if self.reveal and target >= 0:
                ui.table_reveal_row(target)
        if self.reveal:
            self.reveal -= 1
            ui.request_redraw()

    def build(self, ui: cui.Context) -> None:
        self.take()
        groups = self.groups()
        s = self.scan
        with ui.column(
            width=cui.FILL,
            height=cui.FILL,
            pad=16,
            gap=12,
            bg=cui.COLOR_BACKGROUND,
        ):
            with ui.row(gap=8, align=cui.ALIGN_CENTER, width=cui.FILL):
                wasted = sum(g.wasted for _, g in groups)
                ui.text(f"{len(groups)} groups, {size_text(wasted)} extra")
                ui.spacer()
                if ui.button("Fold all", variant=cui.BUTTON_GHOST):
                    for _, g in groups:
                        g.open = False
                if ui.button("Next", icon=cui.ICON_ARROW_DOWN, disabled=not groups):
                    self.next(groups)
            if not s.done:
                ui.progress(
                    s.hashed / s.total if s.total else 0,
                    indeterminate=not s.total,
                    label=f"{s.hashed} of {s.total} files",
                )
            if groups:
                self.table(ui, groups)
            elif s.done:
                ui.empty_state(
                    "No duplicates", icon=cui.ICON_COPY, description=str(s.root)
                )


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    with cui.App("Duplicate files", 820, 600) as app:
        scan = Scan(root, app.wake)
        scan.start()
        try:
            app.run(Dupes(scan).build)
        finally:
            scan.stop()  # before the App closes, since the thread calls it


if __name__ == "__main__":
    main()
