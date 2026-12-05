"""Tic-tac-toe: menus and shortcuts built from one action table.

Each row of `ACTIONS` names its menu, label, shortcut, and how to run, check
and enable it. One loop builds the menu bar from the table, another checks
its shortcuts, so a menu item and its key cannot drift apart. Rows with no
menu are shortcut only: keys 1 to 9 play a square.

    python examples/tictactoe.py
"""

from __future__ import annotations

import functools
import math
from collections.abc import Callable
from dataclasses import dataclass, field

import cui

EMPTY = "." * 9
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]  # fmt: skip


def winning_line(board: str) -> tuple[int, int, int] | None:
    for line in LINES:
        a, b, c = (board[i] for i in line)
        if a != "." and a == b == c:
            return line
    return None


@functools.cache
def best_move(board: str, me: str) -> tuple[int, int]:
    """(score, square) for `me` to move, by full minimax. Sooner wins score higher."""
    other = "O" if me == "X" else "X"
    free = [i for i, c in enumerate(board) if c == "."]
    best = (-99, -1)
    for i in free:
        after = board[:i] + me + board[i + 1 :]
        if winning_line(after):
            score = len(free)
        elif len(free) == 1:
            score = 0
        else:
            score = -best_move(after, other)[0]
        if score > best[0]:
            best = (score, i)
    return best


@dataclass
class Game:
    app: cui.App | None = None  # None when headless: Quit does nothing
    board: str = EMPTY
    history: list[int] = field(default_factory=list)
    vs_computer: bool = True
    computer_first: bool = False
    dark: bool = False
    help_open: bool = False
    score: dict[str, int] = field(default_factory=lambda: {"X": 0, "O": 0, "draw": 0})

    @property
    def turn(self) -> str:
        return "X" if len(self.history) % 2 == 0 else "O"

    @property
    def computer(self) -> str | None:
        if not self.vs_computer:
            return None
        return "X" if self.computer_first else "O"

    @property
    def over(self) -> bool:
        return winning_line(self.board) is not None or "." not in self.board

    @property
    def status(self) -> str:
        if line := winning_line(self.board):
            return f"{self.board[line[0]]} wins"
        if self.over:
            return "Draw"
        who = " (computer)" if self.turn == self.computer else ""
        return f"{self.turn} to move{who}"

    def can_play(self, i: int) -> bool:
        return not self.over and self.board[i] == "." and self.turn != self.computer

    def play(self, i: int) -> None:
        """Place the mover's mark on square `i`, then let the computer reply."""
        if not self.can_play(i):
            return
        self.place(i)
        self.computer_reply()

    def place(self, i: int) -> None:
        self.board = self.board[:i] + self.turn + self.board[i + 1 :]
        self.history.append(i)
        if self.over:
            line = winning_line(self.board)
            self.score[self.board[line[0]] if line else "draw"] += 1

    def computer_reply(self) -> None:
        if not self.over and self.turn == self.computer:
            self.place(best_move(self.board, self.turn)[1])

    def new_game(self) -> None:
        self.board, self.history = EMPTY, []
        self.computer_reply()

    @property
    def can_undo(self) -> bool:
        # Against the computer, undo takes back its reply as well.
        return not self.over and len(self.history) >= (2 if self.vs_computer else 1)

    def undo(self) -> None:
        for _ in range(2 if self.vs_computer else 1):
            i = self.history.pop()
            self.board = self.board[:i] + "." + self.board[i + 1 :]

    def set_mode(self, vs_computer: bool, computer_first: bool) -> None:
        self.vs_computer, self.computer_first = vs_computer, computer_first
        self.new_game()

    def reset_score(self) -> None:
        self.score = dict.fromkeys(self.score, 0)

    def quit(self) -> None:
        if self.app:
            self.app.quit()

    # -- frame -----------------------------------------------------------

    def build(self, ui: cui.Context) -> None:
        ui.set_theme(cui.THEME_DARK if self.dark else cui.THEME_LIGHT)
        run_shortcuts(ui, self)
        with ui.column(width=cui.FILL, height=cui.FILL, bg=cui.COLOR_BACKGROUND):
            build_menus(ui, self)
            with ui.column(
                width=cui.FILL, height=cui.FILL, pad=24, gap=12, align=cui.ALIGN_CENTER
            ):
                ui.heading(self.status, 3)
                r = ui.canvas(
                    "board", cui.FILL, cui.FILL, lambda rect: self.paint(ui, rect)
                )
                if r.clicked and (i := square_at(r.rect, r.mouse.x, r.mouse.y)) >= 0:
                    self.play(i)
            with ui.status_bar("status"):
                s = self.score
                ui.status_bar_text(f"X {s['X']}   O {s['O']}   Draws {s['draw']}")
                ui.status_bar_spacer()
                ui.status_bar_text(
                    "Against the computer" if self.vs_computer else "Two players"
                )
        with ui.dialog("How to play", self.help_open, width=400) as d:
            if d:
                ui.text(
                    "Get three in a row. Click a square, or press 1 to 9: "
                    "1 is the top left square, 9 the bottom right."
                )
                with ui.dialog_footer():
                    if ui.button("OK", variant=cui.BUTTON_PRIMARY):
                        self.help_open = False
        self.help_open = self.help_open and d.open

    def paint(self, ui: cui.Context, r: cui.Rect) -> None:
        x0, y0, cell = board_geometry(r.w, r.h)
        x0, y0 = r.x + x0, r.y + y0
        side = 3 * cell
        for k in (1, 2):
            ui.draw_line((x0 + k * cell, y0), (x0 + k * cell, y0 + side), 3, cui.COLOR_BORDER_STRONG)  # fmt: skip
            ui.draw_line((x0, y0 + k * cell), (x0 + side, y0 + k * cell), 3, cui.COLOR_BORDER_STRONG)  # fmt: skip
        pad = cell * 0.25
        for i, mark in enumerate(self.board):
            cx, cy = x0 + (i % 3 + 0.5) * cell, y0 + (i // 3 + 0.5) * cell
            h = cell / 2 - pad
            if mark == "X":
                ui.draw_line((cx - h, cy - h), (cx + h, cy + h), 8, cui.COLOR_ACCENT)
                ui.draw_line((cx - h, cy + h), (cx + h, cy - h), 8, cui.COLOR_ACCENT)
            elif mark == "O":
                ui.draw_arc((cx, cy), h, 0, math.tau, 8, cui.COLOR_WARNING)
        if line := winning_line(self.board):
            a, c = line[0], line[2]
            centre = [(x0 + (i % 3 + 0.5) * cell, y0 + (i // 3 + 0.5) * cell) for i in (a, c)]  # fmt: skip
            ui.draw_line(centre[0], centre[1], 6, cui.COLOR_DANGER)


def board_geometry(w: float, h: float) -> tuple[float, float, float]:
    """Offset and cell size of the largest centred square board in w x h."""
    side = max(min(w, h), 0)
    return (w - side) / 2, (h - side) / 2, side / 3


def square_at(r: cui.Rect, mx: float, my: float) -> int:
    """The square under a point relative to the canvas, or -1."""
    x0, y0, cell = board_geometry(r.w, r.h)
    if cell <= 0:
        return -1
    col, row = int((mx - x0) // cell), int((my - y0) // cell)
    return row * 3 + col if 0 <= col < 3 and 0 <= row < 3 else -1


# -- the action table ----------------------------------------------------

Shortcut = tuple[int, int]


@dataclass(frozen=True)
class Action:
    menu: str | None  # None: shortcut only, no menu item
    label: str
    run: Callable[[Game], None]
    shortcut: Shortcut | None = None
    checked: Callable[[Game], bool] | None = None
    enabled: Callable[[Game], bool] = lambda g: True
    icon: str | None = None
    separator: bool = False  # a separator above this item


def _square(i: int) -> Action:
    key = getattr(cui, f"KEY_{i + 1}")
    return Action(
        None,
        f"Play square {i + 1}",
        lambda g: g.play(i),
        shortcut=(0, key),
        enabled=lambda g: g.can_play(i),
    )


# fmt: off
ACTIONS: list[Action] = [
    Action("Game", "New game", Game.new_game, (cui.MOD_PRIMARY, cui.KEY_N), icon=cui.ICON_PLUS),
    Action("Game", "Undo move", Game.undo, (cui.MOD_PRIMARY, cui.KEY_Z), enabled=lambda g: g.can_undo, icon=cui.ICON_UNDO_2),
    Action("Game", "Quit", Game.quit, (cui.MOD_PRIMARY, cui.KEY_Q), enabled=lambda g: g.app is not None, separator=True),
    Action("Players", "Two players", lambda g: g.set_mode(False, False), checked=lambda g: not g.vs_computer),
    Action("Players", "Against the computer", lambda g: g.set_mode(True, g.computer_first), checked=lambda g: g.vs_computer),
    Action("Players", "Computer plays first", lambda g: g.set_mode(True, not g.computer_first), checked=lambda g: g.vs_computer and g.computer_first, enabled=lambda g: g.vs_computer, separator=True),
    Action("View", "Dark theme", lambda g: setattr(g, "dark", not g.dark), (cui.MOD_PRIMARY, cui.KEY_D), checked=lambda g: g.dark),
    Action("View", "Reset score", Game.reset_score),
    Action("Help", "How to play", lambda g: setattr(g, "help_open", True), icon=cui.ICON_INFO),
    *(_square(i) for i in range(9)),
]
# fmt: on
MENUS = list(dict.fromkeys(a.menu for a in ACTIONS if a.menu))


def build_menus(ui: cui.Context, game: Game) -> None:
    with ui.menu_bar("menubar"):
        for menu in MENUS:
            with ui.menu_bar_menu(menu) as m:
                if not m:
                    continue
                for a in ACTIONS:
                    if a.menu != menu:
                        continue
                    if a.separator:
                        ui.menu_separator()
                    if ui.menu_item(
                        a.label,
                        icon=a.icon,
                        shortcut=ui.shortcut_label(a.shortcut) if a.shortcut else None,
                        checked=bool(a.checked and a.checked(game)),
                        disabled=not a.enabled(game),
                    ):
                        a.run(game)


def run_shortcuts(ui: cui.Context, game: Game) -> None:
    for a in ACTIONS:
        if a.shortcut and ui.shortcut(*a.shortcut) and a.enabled(game):
            a.run(game)
            return  # one action a frame


def main() -> None:
    app = cui.App("Tic-tac-toe", 480, 560, min_width=320, min_height=400)
    app.run(Game(app).build)


if __name__ == "__main__":
    main()
