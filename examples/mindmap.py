"""A mind map on CUI 1.6's board: notes on a canvas, joined by labelled lines.

The app owns every note and line. The board moves the rectangles it is given
and reports what the user deleted, joined or asked to add.

    python examples/mindmap.py [mindmap.json]

Double-click the canvas to add a note, or drag a note's side handle to the
canvas or to another note. Right-click for the menu; F11 is full screen. The
map is saved when the window closes.
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

import cui

BOARD = "map"
SIZE = (220.0, 48.0)
TONES = [
    ("Plain", cui.TONE_NEUTRAL),
    ("Blue", cui.TONE_INFO),
    ("Green", cui.TONE_SUCCESS),
    ("Amber", cui.TONE_WARNING),
    ("Rose", cui.TONE_ROSE),
]


@dataclass
class Note:
    text: cui.TextBuffer
    rect: cui.Rect
    tone: int = cui.TONE_NEUTRAL


@dataclass
class Line:
    a: int
    b: int
    label: cui.TextBuffer


@dataclass
class MindMap:
    app: cui.App | None = None
    notes: dict[int, Note] = field(default_factory=dict)
    lines: dict[int, Line] = field(default_factory=dict)
    view: cui.NodeView = field(default_factory=lambda: cui.NodeView(zoom=1.0))
    next_id: int = 1

    # -- document --------------------------------------------------------

    def new_id(self) -> int:
        self.next_id += 1
        return self.next_id - 1

    def add_note(self, text: str, x: float, y: float, tone: int = 0) -> int:
        """Adds a note centred on (x, y), in canvas points."""
        w, h = SIZE
        i = self.new_id()
        rect = cui.Rect(x - w / 2, y - h / 2, w, h)
        self.notes[i] = Note(cui.TextBuffer(128, text), rect, tone)
        return i

    def join(self, a: int, b: int, label: str = "") -> int:
        i = self.new_id()
        self.lines[i] = Line(a, b, cui.TextBuffer(64, label))
        return i

    def remove_note(self, i: int) -> None:
        self.notes.pop(i, None)
        self.lines = {k: ln for k, ln in self.lines.items() if i not in (ln.a, ln.b)}

    def sample(self) -> None:
        root = self.add_note("CUI 1.6", 380, 260, cui.TONE_INFO)
        for text, x, y, label in [
            ("Board", 120, 120, "draws this"),
            ("Threads wake the app", 640, 120, "dupes.py"),
            ("Ask before closing", 640, 400, "notepad.py"),
            ("Full screen", 120, 400, "F11"),
        ]:
            self.join(root, self.add_note(text, x, y), label)

    def dumps(self) -> str:
        # Notes are written by position, so lines name them by index.
        index = {i: n for n, i in enumerate(self.notes)}
        return json.dumps(
            {
                "notes": [
                    {"text": n.text.value, "rect": list(n.rect), "tone": n.tone}
                    for n in self.notes.values()
                ],
                "lines": [
                    [index[ln.a], index[ln.b], ln.label.value]
                    for ln in self.lines.values()
                ],
            },
            indent=1,
        )

    def loads(self, text: str) -> None:
        data = json.loads(text)
        ids = []
        for n in data["notes"]:
            i = self.add_note(n["text"], 0, 0, n["tone"])
            self.notes[i].rect = cui.Rect(*n["rect"])
            ids.append(i)
        for a, b, label in data["lines"]:
            self.join(ids[a], ids[b], label)

    # -- frame -----------------------------------------------------------

    def events(self, ui: cui.Context) -> None:
        """What the user did, read before the items so a deleted one is not built."""
        while (gone := ui.board_item_deleted())[0]:
            self.remove_note(gone[1])
        while (gone := ui.board_link_removed())[0]:
            self.lines.pop(gone[1], None)
        while (made := ui.board_link_created())[0]:
            self.join(made[1], made[2])
        while (drop := ui.board_link_dropped())[0]:
            self.join(drop[1], self.add_note("New note", drop[2], drop[3]))
        while (act := ui.board_activated())[0]:
            if act[1] < 0:  # the empty canvas
                self.add_note("New note", act[2], act[3])

    def board(self, ui: cui.Context) -> None:
        with ui.board(BOARD, self.view, height=cui.FILL, snap=10, minimap=True) as b:
            if b:
                self.events(ui)
                for i, note in self.notes.items():
                    with ui.board_item(i, note.rect, tone=note.tone) as item:
                        if item:
                            ui.inline_edit("text", note.text, placeholder="Empty")
                    note.rect = item.rect
                for i, ln in self.lines.items():
                    ui.board_link(
                        i,
                        ln.a,
                        ln.b,
                        label_edit=ln.label,
                        end_cap=cui.BOARD_CAP_ARROW,
                    )
        self.view = b.view

        with ui.board_menu(BOARD) as m:
            if not m:
                return
            at = m.target
            if at.item in self.notes:
                note = self.notes[at.item]
                for name, tone in TONES:
                    if ui.menu_item(name, checked=note.tone == tone):
                        note.tone = tone
                ui.menu_separator()
                if ui.menu_item("Delete note", icon=cui.ICON_TRASH_2, danger=True):
                    self.remove_note(at.item)
            elif at.link in self.lines:
                if ui.menu_item("Delete line", icon=cui.ICON_TRASH_2, danger=True):
                    del self.lines[at.link]
            elif ui.menu_item("Add note", icon=cui.ICON_PLUS):
                self.add_note("New note", at.x, at.y)

    def toggle_fullscreen(self) -> None:
        if self.app and self.app.window_state() == cui.WINDOW_FULLSCREEN:
            self.app.restore()
        elif self.app:
            self.app.fullscreen()

    def build(self, ui: cui.Context) -> None:
        if ui.key_pressed(cui.KEY_F11):
            self.toggle_fullscreen()
        with ui.column(width=cui.FILL, height=cui.FILL, bg=cui.COLOR_BACKGROUND):
            self.board(ui)
            with ui.status_bar("status"):
                ui.status_bar_text(f"{len(self.notes)} notes, {len(self.lines)} lines")
                ui.status_bar_spacer()
                ui.status_bar_text("Double-click to add, drag a handle to join")


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "mindmap.json")
    app = cui.App("Mind map", 900, 640)
    mind = MindMap(app)
    if path.exists():
        mind.loads(path.read_text(encoding="utf-8"))
    else:
        mind.sample()
    app.run(mind.build)  # also redraws while the window's edge is dragged
    path.write_text(mind.dumps(), encoding="utf-8")


if __name__ == "__main__":
    main()
