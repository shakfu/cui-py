"""A small IDE: a file tree, tabbed editors and an embedded terminal.

Run (Cmd/Ctrl R) saves the current Python file and runs it in the terminal.
The terminal is a `cui.Pty` shown by `ui.pty`, so it needs CUI_PY_PTY=ON;
without it the panel says so and the rest works.

    python examples/ide.py [FOLDER]

The terminal panel can be resized but not hidden. A Pty whose view is not
built stalls its child, and a view kept 1 pt high to drain it still has
keyboard focus, so it would run what you type without showing it.
"""

from __future__ import annotations

import shlex
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import cui

LANGS = {
    ".py": "python", ".c": "c", ".h": "c", ".cpp": "cpp", ".js": "js",
    ".ts": "ts", ".rs": "rust", ".go": "go", ".json": "json", ".sh": "shell",
    ".sql": "sql",
}  # fmt: skip
SKIP = {"__pycache__", "node_modules", "build", "dist"}
MAX_ENTRIES = 500  # per folder
MIN_CAPACITY = 1 << 16


@dataclass
class Tab:
    path: Path
    buf: cui.TextBuffer
    saved: str

    @classmethod
    def load(cls, path: Path) -> Tab:
        text = path.read_text(encoding="utf-8")
        n = len(text.encode("utf-8"))
        return cls(path, cui.TextBuffer(max(MIN_CAPACITY, 2 * n + 1), text), text)

    @property
    def dirty(self) -> bool:
        return self.buf.value != self.saved

    def save(self) -> None:
        self.path.write_text(self.buf.value, encoding="utf-8")
        self.saved = self.buf.value

    @property
    def editor_id(self) -> str:
        return f"editor:{self.path}"


@dataclass
class Ide:
    root: Path
    app: cui.App | None = None  # None when headless: Quit does nothing
    shell: list[str] | None = None  # None runs $SHELL
    tabs: list[Tab] = field(default_factory=list)
    current: int = -1
    open_dirs: dict[Path, bool] = field(default_factory=dict)
    listings: dict[Path, list[tuple[Path, bool]]] = field(default_factory=dict)
    pty: cui.Pty | None = None
    tree_ratio: float = 0.24
    term_ratio: float = 0.62
    confirm: tuple[str, Callable[[], None]] | None = None  # question, then action
    about_open: bool = False
    message: str = ""
    cursor: tuple[int, int] = (1, 1)
    shown_title: str = ""

    def __post_init__(self) -> None:
        self.root = self.root.resolve()
        self.open_dirs[self.root] = True
        self.start_terminal()

    # -- files -----------------------------------------------------------

    def listing(self, folder: Path) -> list[tuple[Path, bool]]:
        """(path, is folder) for each entry, folders first; cached until refresh."""
        if folder not in self.listings:
            try:
                kids = [
                    (p, p.is_dir())
                    for p in folder.iterdir()
                    if not p.name.startswith(".") and p.name not in SKIP
                ]
            except OSError:
                kids = []
            kids.sort(key=lambda k: (not k[1], k[0].name.lower()))
            self.listings[folder] = kids[:MAX_ENTRIES]
        return self.listings[folder]

    def refresh(self) -> None:
        self.listings.clear()

    @property
    def tab(self) -> Tab | None:
        return self.tabs[self.current] if 0 <= self.current < len(self.tabs) else None

    def open_file(self, path: Path) -> None:
        for i, t in enumerate(self.tabs):
            if t.path == path:
                self.current = i
                return
        try:
            self.tabs.append(Tab.load(path))
        except (OSError, UnicodeDecodeError) as e:
            self.message = f"Cannot open {path.name}: {e}"
            return
        self.current = len(self.tabs) - 1

    def save(self, tab: Tab | None = None) -> bool:
        tab = tab or self.tab
        if not tab:
            return False
        try:
            tab.save()
        except OSError as e:
            self.message = f"Cannot save {tab.path.name}: {e}"
            return False
        self.message = f"Saved {tab.path.name}"
        return True

    def save_all(self) -> None:
        for t in self.tabs:
            if t.dirty:
                self.save(t)

    def close_tab(self, i: int) -> None:
        def close() -> None:
            del self.tabs[i]
            if self.current >= i:
                self.current = max(self.current - 1, 0 if self.tabs else -1)

        if self.tabs[i].dirty:
            self.confirm = (f"Close {self.tabs[i].path.name} without saving?", close)
        else:
            close()

    def quit(self) -> None:
        if not self.app:
            return
        app = self.app
        if any(t.dirty for t in self.tabs):
            self.confirm = ("Quit without saving?", app.quit)
        else:
            app.quit()

    # -- terminal --------------------------------------------------------

    def start_terminal(self) -> None:
        if cui.PTY_AVAILABLE:
            if self.pty:
                self.pty.close()
            self.pty = cui.Pty(self.shell, cwd=self.root)

    @property
    def terminal_running(self) -> bool:
        return self.pty is not None and not self.pty.exited

    @property
    def can_run(self) -> bool:
        return (
            cui.PTY_AVAILABLE and self.tab is not None and self.tab.path.suffix == ".py"
        )

    def run_file(self) -> None:
        tab = self.tab
        if not tab or not self.save(tab):
            return
        if not self.terminal_running:
            self.start_terminal()
        assert self.pty
        rel = (
            tab.path.relative_to(self.root)
            if tab.path.is_relative_to(self.root)
            else tab.path
        )
        self.pty.write(f"{shlex.quote(sys.executable)} {shlex.quote(str(rel))}\n")

    def interrupt(self) -> None:
        if self.pty and self.terminal_running:
            self.pty.write("\x03")

    def close(self) -> None:
        if self.pty:
            self.pty.close()

    # -- frame -----------------------------------------------------------

    def build(self, ui: cui.Context) -> None:
        with ui.column(width=cui.FILL, height=cui.FILL, bg=cui.COLOR_BACKGROUND):
            build_menus(ui, self)
            with ui.split("main", self.tree_ratio, min_first=140, min_second=320) as s:
                with ui.scroll(id="files", width=cui.FILL, height=cui.FILL, pad=8):
                    self.tree(ui, self.root)
                ui.split_next()
                with ui.split(
                    "work", self.term_ratio, vertical=True, min_first=120, min_second=80
                ) as w:
                    with ui.column(width=cui.FILL, height=cui.FILL):
                        self.editors(ui)
                    ui.split_next()
                    with ui.column(width=cui.FILL, height=cui.FILL):
                        self.terminal(ui)
                self.term_ratio = w.ratio
            self.tree_ratio = s.ratio
            self.status(ui)
        self.dialogs(ui)
        # After ui.pty: on Linux the primary modifier is Ctrl, and a focused
        # terminal takes Ctrl keys for the shell. Checked here, they are gone.
        run_shortcuts(ui, self)
        title = f"{self.tab.path.name if self.tab else self.root.name} - IDE"
        if self.app and title != self.shown_title:
            self.shown_title = title
            self.app.set_title(title)

    def tree(self, ui: cui.Context, folder: Path) -> None:
        for p, is_dir in self.listing(folder):
            with ui.id_scope(p.name):
                if is_dir:
                    with ui.tree(
                        p.name, self.open_dirs.get(p, False), icon=cui.ICON_FOLDER
                    ) as t:
                        if t:
                            self.tree(ui, p)
                    self.open_dirs[p] = t.open
                else:
                    selected = self.tab is not None and self.tab.path == p
                    with ui.tree(p.name, False, leaf=True, selected=selected):
                        if ui.tree_clicked():
                            self.open_file(p)

    def editors(self, ui: cui.Context) -> None:
        if not self.tabs:
            ui.empty_state(
                "No file open",
                icon=cui.ICON_FILE_TEXT,
                description="Choose a file in the tree on the left.",
            )
            return
        r, self.current = ui.doc_tabs(
            "tabs",
            [
                cui.DocTab(
                    title=f"{t.path.name}##{t.path}", tooltip=str(t.path), dirty=t.dirty
                )
                for t in self.tabs
            ],
            self.current,
            shortcuts=True,
        )
        if r.move_from >= 0:
            self.tabs.insert(r.move_to, self.tabs.pop(r.move_from))
        tab = self.tab
        if tab:
            e = ui.code_editor(
                tab.editor_id,
                tab.buf,
                lang=LANGS.get(tab.path.suffix, "text"),
                width=cui.FILL,
                height=-1,
                autofocus=True,  # once per tab: else the terminal keeps Ctrl keys
            )
            self.cursor = (e.line, e.column)
            if e.refused:
                self.message = "The buffer is full: save and reopen the file."
        if r.close >= 0:  # after the editor, so this frame used the old list
            self.close_tab(r.close)

    def terminal(self, ui: cui.Context) -> None:
        with ui.row(width=cui.FILL, pad=6, gap=8, align=cui.ALIGN_CENTER):
            ui.text("Terminal", font=cui.FONT_MEDIUM)
            ui.spacer()
            if self.pty and ui.button(
                "Restart", size=cui.SIZE_SM, variant=cui.BUTTON_GHOST
            ):
                self.start_terminal()
        if not cui.PTY_AVAILABLE:
            ui.empty_state(
                "No terminal",
                icon=cui.ICON_TERMINAL,
                description="This cui-py was built without CUI_PY_PTY.",
            )
        elif self.pty and self.pty.exited:
            ui.empty_state(
                f"Process exited with code {self.pty.exit_code}",
                icon=cui.ICON_TERMINAL,
                description="Restart starts a new shell.",
            )
        elif self.pty:
            ui.pty("terminal", self.pty)

    def status(self, ui: cui.Context) -> None:
        with ui.status_bar("status"):
            ui.status_bar_text(str(self.root), icon=cui.ICON_FOLDER)
            if self.message:
                ui.status_bar_text(self.message)
            ui.status_bar_spacer()
            if self.tab:
                ui.status_bar_text(f"Ln {self.cursor[0]}, Col {self.cursor[1]}")
            if self.pty:
                ui.status_bar_text(
                    self.pty.title or "shell",
                    icon=cui.ICON_TERMINAL,
                    tone=cui.TONE_NEUTRAL
                    if self.terminal_running
                    else cui.TONE_WARNING,
                )

    def dialogs(self, ui: cui.Context) -> None:
        if self.confirm:
            question, action = self.confirm
            close = False
            with ui.dialog(
                question, True, description="Unsaved changes will be lost.", width=380
            ) as d:
                if d:
                    with ui.dialog_footer():
                        close = ui.button("Cancel")
                        if ui.button("Discard", variant=cui.BUTTON_DANGER):
                            close = True
                            action()
            if close or not d.open:
                self.confirm = None
        with ui.dialog("About", self.about_open, width=380) as d:
            if d:
                ui.text(
                    "A cui-py example: a file tree, doc tabs, code editors "
                    "and a terminal on a pty."
                )
                with ui.dialog_footer():
                    if ui.button("OK", variant=cui.BUTTON_PRIMARY):
                        self.about_open = False
        self.about_open = self.about_open and d.open


# -- the action table: see tictactoe.py ----------------------------------

Shortcut = tuple[int, int]


@dataclass(frozen=True)
class Action:
    menu: str
    label: str
    run: Callable[[Ide], object]
    shortcut: Shortcut | None = None
    enabled: Callable[[Ide], bool] = lambda ide: True
    icon: str | None = None
    separator: bool = False


# fmt: off
ACTIONS: list[Action] = [
    Action("File", "Save", Ide.save, (cui.MOD_PRIMARY, cui.KEY_S), enabled=lambda ide: ide.tab is not None, icon=cui.ICON_SAVE),
    Action("File", "Save all", Ide.save_all, (cui.MOD_PRIMARY | cui.MOD_ALT, cui.KEY_S), enabled=lambda ide: any(t.dirty for t in ide.tabs)),
    Action("File", "Close tab", lambda ide: ide.close_tab(ide.current), enabled=lambda ide: ide.tab is not None),
    Action("File", "Refresh tree", Ide.refresh, separator=True),
    Action("File", "Quit", Ide.quit, (cui.MOD_PRIMARY, cui.KEY_Q), enabled=lambda ide: ide.app is not None, separator=True),
    Action("Run", "Run file", Ide.run_file, (cui.MOD_PRIMARY, cui.KEY_R), enabled=lambda ide: ide.can_run, icon=cui.ICON_PLAY),
    Action("Run", "Interrupt", Ide.interrupt, enabled=lambda ide: ide.terminal_running),
    Action("Run", "Restart terminal", Ide.start_terminal, enabled=lambda ide: ide.pty is not None, separator=True),
    Action("Help", "About", lambda ide: setattr(ide, "about_open", True), icon=cui.ICON_INFO),
]
# fmt: on
MENUS = list(dict.fromkeys(a.menu for a in ACTIONS))


def build_menus(ui: cui.Context, ide: Ide) -> None:
    with ui.menu_bar("menubar"):
        for menu in MENUS:
            with ui.menu_bar_menu(menu) as m:
                if not m:
                    continue
                for a in (a for a in ACTIONS if a.menu == menu):
                    if a.separator:
                        ui.menu_separator()
                    if ui.menu_item(
                        a.label,
                        icon=a.icon,
                        shortcut=ui.shortcut_label(a.shortcut) if a.shortcut else None,
                        disabled=not a.enabled(ide),
                    ):
                        a.run(ide)


def run_shortcuts(ui: cui.Context, ide: Ide) -> None:
    if ide.confirm or ide.about_open:
        return  # a dialog is open
    for a in ACTIONS:
        if a.shortcut and ui.shortcut(*a.shortcut) and a.enabled(ide):
            a.run(ide)
            return


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    app = cui.App("IDE", 1200, 780, min_width=640, min_height=420)
    ide = Ide(root, app)
    try:
        app.run(ide.build)
    finally:
        ide.close()


if __name__ == "__main__":
    main()
