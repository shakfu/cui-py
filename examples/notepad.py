"""A plain text editor with a menu bar, keyboard shortcuts and a status bar.

Shows File / Edit / View / Help menus, the same actions bound to shortcuts,
native open and save dialogs, checked menu items for view options, and a
confirmation before unsaved changes are discarded.

    python examples/notepad.py [FILE]
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import cui

EDITOR = "doc"
MIN_CAPACITY = 1 << 16
SIZES = (11.0, 12.0, 13.0, 14.0, 16.0, 18.0, 20.0, 24.0)
DEFAULT_SIZE = 3

# A menu action is fired by its item or its shortcut.
Shortcut = tuple[int, int]
NEW: Shortcut = (cui.MOD_PRIMARY, cui.KEY_N)
OPEN: Shortcut = (cui.MOD_PRIMARY, cui.KEY_O)
SAVE: Shortcut = (cui.MOD_PRIMARY, cui.KEY_S)
SAVE_AS: Shortcut = (cui.MOD_PRIMARY | cui.MOD_SHIFT, cui.KEY_S)
QUIT: Shortcut = (cui.MOD_PRIMARY, cui.KEY_Q)
FIND: Shortcut = (cui.MOD_PRIMARY, cui.KEY_F)
SELECT_ALL: Shortcut = (cui.MOD_PRIMARY, cui.KEY_A)
ZOOM_IN: Shortcut = (cui.MOD_PRIMARY, cui.KEY_EQUAL)
ZOOM_OUT: Shortcut = (cui.MOD_PRIMARY, cui.KEY_MINUS)
ZOOM_RESET: Shortcut = (cui.MOD_PRIMARY, cui.KEY_0)


def buffer_for(text: str) -> cui.TextBuffer:
    """A buffer with room to type: twice the text, at least 64 KiB."""
    n = len(text.encode("utf-8"))
    return cui.TextBuffer(max(MIN_CAPACITY, 2 * n + 1), text)


@dataclass
class Notepad:
    app: cui.App | None = None  # None when headless: no dialogs, no quit
    path: Path | None = None
    buf: cui.TextBuffer = field(default_factory=lambda: buffer_for(""))
    saved: str = ""
    line_numbers: bool = True
    status_bar: bool = True
    dark: bool = False
    size: int = DEFAULT_SIZE
    about_open: bool = False
    pending: Callable[[], None] | None = None  # runs once unsaved changes are discarded
    cursor: tuple[int, int, int] = (1, 1, 1)  # line, column, line count
    message: str = ""
    shown_title: str = ""

    # -- document --------------------------------------------------------

    @property
    def dirty(self) -> bool:
        return self.buf.value != self.saved

    @property
    def title(self) -> str:
        name = self.path.name if self.path else "Untitled"
        return f"{'* ' if self.dirty else ''}{name} - Notepad"

    def new(self) -> None:
        self.path, self.buf, self.saved = None, buffer_for(""), ""

    def open(self, path: Path) -> None:
        text = path.read_text(encoding="utf-8")
        self.path, self.buf, self.saved = path, buffer_for(text), text
        self.message = f"Opened {path.name}"

    def save_as(self, path: Path) -> None:
        text = self.buf.value
        path.write_text(text, encoding="utf-8")
        self.path, self.saved = path, text
        self.message = f"Saved {path.name}"

    def save(self) -> None:
        if self.path:
            self.save_as(self.path)
        else:
            self.ask_save_as()

    # -- actions that need the window ------------------------------------

    def ask_open(self) -> None:
        if self.app and (p := self.app.file_dialog(cui.FILE_OPEN, "Open")):
            try:
                self.open(Path(p))
            except (OSError, UnicodeDecodeError) as e:
                self.message = f"Cannot open {Path(p).name}: {e}"

    def ask_save_as(self) -> None:
        name = self.path.name if self.path else "untitled.txt"
        if self.app and (
            p := self.app.file_dialog(cui.FILE_SAVE, "Save as", default_name=name)
        ):
            try:
                self.save_as(Path(p))
            except OSError as e:
                self.message = f"Cannot save {Path(p).name}: {e}"

    def quit(self) -> None:
        if self.app:
            self.app.quit()

    def guard(self, action: Callable[[], None]) -> None:
        """Run `action` now, or after the user agrees to discard changes."""
        if self.dirty:
            self.pending = action
        else:
            action()

    # -- frame -----------------------------------------------------------

    def item(
        self,
        ui: cui.Context,
        label: str,
        sc: Shortcut | None = None,
        *,
        icon: str | None = None,
        checked: bool = False,
        danger: bool = False,
    ) -> bool:
        return ui.menu_item(
            label,
            shortcut=ui.shortcut_label(sc) if sc else None,
            icon=icon,
            checked=checked,
            danger=danger,
        )

    def menus(self, ui: cui.Context) -> None:
        # Each menu's items exist only while it is open, so shortcuts are
        # checked separately below.
        with ui.menu_bar("menubar"):
            with ui.menu_bar_menu("File") as m:
                if m:
                    if self.item(ui, "New", NEW, icon=cui.ICON_FILE_TEXT):
                        self.guard(self.new)
                    if self.item(ui, "Open...", OPEN, icon=cui.ICON_FOLDER_OPEN):
                        self.guard(self.ask_open)
                    ui.menu_separator()
                    if self.item(ui, "Save", SAVE, icon=cui.ICON_SAVE):
                        self.save()
                    if self.item(ui, "Save as...", SAVE_AS):
                        self.ask_save_as()
                    ui.menu_separator()
                    if self.item(ui, "Quit", QUIT, danger=True):
                        self.guard(self.quit)
            with ui.menu_bar_menu("Edit") as m:
                if m:
                    if self.item(ui, "Find...", FIND, icon=cui.ICON_SEARCH):
                        ui.code_editor_find(EDITOR, "")
                    if self.item(ui, "Select all", SELECT_ALL):
                        n = len(self.buf.value.encode("utf-8"))
                        ui.code_editor_select(EDITOR, 0, n)
                    ui.menu_separator()
                    if self.item(ui, "Go to start"):
                        ui.code_editor_goto(EDITOR, 1, 1)
                    if self.item(ui, "Go to end"):
                        ui.code_editor_goto(EDITOR, self.cursor[2], 1 << 30)
            with ui.menu_bar_menu("View") as m:
                if m:
                    if self.item(ui, "Line numbers", checked=self.line_numbers):
                        self.line_numbers = not self.line_numbers
                    if self.item(ui, "Status bar", checked=self.status_bar):
                        self.status_bar = not self.status_bar
                    if self.item(ui, "Dark theme", checked=self.dark):
                        self.dark = not self.dark
                    ui.menu_separator()
                    ui.menu_label(f"Text size {SIZES[self.size]:g} pt")
                    if self.item(ui, "Zoom in", ZOOM_IN, icon=cui.ICON_PLUS):
                        self.zoom(1)
                    if self.item(ui, "Zoom out", ZOOM_OUT, icon=cui.ICON_MINUS):
                        self.zoom(-1)
                    if self.item(ui, "Actual size", ZOOM_RESET):
                        self.size = DEFAULT_SIZE
            with ui.menu_bar_menu("Help") as m:
                if m and self.item(ui, "About Notepad", icon=cui.ICON_INFO):
                    self.about_open = True

    def shortcuts(self, ui: cui.Context) -> None:
        # Find and Select all are left to the editor, which owns those keys.
        if ui.shortcut(*NEW):
            self.guard(self.new)
        elif ui.shortcut(*OPEN):
            self.guard(self.ask_open)
        elif ui.shortcut(*SAVE_AS):
            self.ask_save_as()
        elif ui.shortcut(*SAVE):
            self.save()
        elif ui.shortcut(*QUIT):
            self.guard(self.quit)
        elif ui.shortcut(*ZOOM_IN):
            self.zoom(1)
        elif ui.shortcut(*ZOOM_OUT):
            self.zoom(-1)
        elif ui.shortcut(*ZOOM_RESET):
            self.size = DEFAULT_SIZE

    def zoom(self, step: int) -> None:
        self.size = min(max(self.size + step, 0), len(SIZES) - 1)

    def dialogs(self, ui: cui.Context) -> None:
        close = False
        with ui.dialog(
            "Discard unsaved changes?",
            self.pending is not None,
            description="The changes since the last save will be lost.",
            width=380,
        ) as d:
            if d:
                with ui.dialog_footer():
                    close = ui.button("Cancel")
                    if ui.button("Discard", variant=cui.BUTTON_DANGER):
                        assert self.pending
                        action, self.pending = self.pending, None
                        action()
        if close or not d.open:
            self.pending = None

        with ui.dialog("About Notepad", self.about_open, width=360) as d:
            if d:
                ui.text("A cui-py example: menus, shortcuts and a status bar.")
                with ui.dialog_footer():
                    if ui.button("OK", variant=cui.BUTTON_PRIMARY):
                        self.about_open = False
        self.about_open = self.about_open and d.open

    def build(self, ui: cui.Context) -> None:
        ui.set_theme(cui.THEME_DARK if self.dark else cui.THEME_LIGHT)
        self.shortcuts(ui)
        if self.app and self.app.close_requested():
            self.guard(self.quit)
        with ui.column(width=cui.FILL, height=cui.FILL, bg=cui.COLOR_BACKGROUND):
            self.menus(ui)
            r = ui.code_editor(
                EDITOR,
                self.buf,
                width=cui.FILL,
                height=-1,
                size=SIZES[self.size],
                no_line_numbers=not self.line_numbers,
                placeholder="Start typing, or open a file from the File menu.",
            )
            self.cursor = (r.line, r.column, r.line_count)
            if r.changed:
                self.message = ""
            if r.refused:
                self.message = "The buffer is full: save, then reopen the file."
            if self.status_bar:
                with ui.status_bar("status"):
                    ui.status_bar_text(
                        str(self.path) if self.path else "Untitled",
                        icon=cui.ICON_FILE_TEXT,
                    )
                    if self.dirty:
                        ui.status_bar_text("Modified", tone=cui.TONE_WARNING)
                    if self.message:
                        ui.status_bar_text(self.message)
                    ui.status_bar_spacer()
                    line, col, lines = self.cursor
                    ui.status_bar_text(f"Ln {line}, Col {col}")
                    ui.status_bar_text(f"{lines} lines")
                    ui.status_bar_text("UTF-8")
        self.dialogs(ui)
        if self.app and self.title != self.shown_title:
            self.shown_title = self.title
            self.app.set_title(self.title)


def main() -> None:
    app = cui.App("Notepad", 900, 640, min_width=420, min_height=300)
    app.intercept_close()  # so closing the window asks about unsaved text
    pad = Notepad(app)
    if len(sys.argv) > 1:
        pad.open(Path(sys.argv[1]))
    app.run(pad.build)


if __name__ == "__main__":
    main()
