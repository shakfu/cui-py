"""The board: rectangles the caller owns, events, and labels edited in place."""

import cui

from .conftest import click, key, run

VIEW = cui.NodeView(zoom=1.0)


class Board:
    """Two items and a line, with the board's reports applied as an app would."""

    def __init__(self) -> None:
        self.view = VIEW
        self.rects: dict[int, cui.Rect] = {
            1: cui.Rect(50, 50, 120, 60),
            2: cui.Rect(400, 50, 120, 60),
        }
        self.label = cui.TextBuffer(32, "old")
        self.deleted: list[int] = []
        self.relabeled: list[int] = []
        self.origin = cui.Rect(0, 0, 0, 0)

    def __call__(self, ui: cui.Context) -> None:
        with ui.board("b", self.view, height=400) as b:
            assert b
            while (d := ui.board_item_deleted())[0]:
                self.deleted.append(d[1])
                del self.rects[d[1]]
            while (c := ui.board_label_changed())[0]:
                self.relabeled.append(c[1])
            for i in list(self.rects):
                with ui.board_item(i, self.rects[i]) as item:
                    if item:
                        ui.text(f"item {i}")
                self.rects[i] = item.rect
            if len(self.rects) == 2:
                ui.board_link(7, 1, 2, label_edit=self.label, end_cap=cui.BOARD_CAP_DOT)
        self.view = b.view
        self.origin = ui.last_rect()


def test_drag_moves_the_item_and_delete_reports_it(ctx: cui.Context) -> None:
    board = Board()
    run(ctx, board, 3)
    x, y = board.origin.x + 60, board.origin.y + 100  # inside item 1, off its text
    ctx.input_mouse_move(x, y)
    run(ctx, board)
    ctx.input_mouse_button(cui.MOUSE_LEFT, True)
    run(ctx, board)
    for step in (10, 20, 40):
        ctx.input_mouse_move(x + step, y + step)
        run(ctx, board)
    ctx.input_mouse_button(cui.MOUSE_LEFT, False)
    run(ctx, board, 2)
    assert board.rects[1] == cui.Rect(90, 90, 120, 60)
    assert board.rects[2] == cui.Rect(400, 50, 120, 60)
    key(ctx, board, cui.KEY_DELETE)
    run(ctx, board)
    assert board.deleted == [1]


def test_label_edits_its_text_buffer(ctx: cui.Context) -> None:
    board = Board()
    run(ctx, board, 4)
    # the label is halfway between the items' facing edges
    click(ctx, board, board.origin.x + 285, board.origin.y + 80)
    run(ctx, board, 2)
    ctx.input_text("new")  # replaces the text, which starts out selected
    run(ctx, board)
    key(ctx, board, cui.KEY_ENTER)
    run(ctx, board, 2)
    assert board.label.value == "new"
    assert board.relabeled == [7]


def test_menu_target_is_what_was_clicked(ctx: cui.Context) -> None:
    board = Board()
    targets: list[cui.BoardTarget] = []

    def build(ui: cui.Context) -> None:
        board(ui)
        with ui.board_menu("b") as m:
            if m:
                targets.append(m.target)
                ui.menu_item("Remove")

    run(ctx, build, 3)
    ctx.input_mouse_move(board.origin.x + 60, board.origin.y + 100)
    run(ctx, build)
    ctx.input_mouse_button(cui.MOUSE_RIGHT, True)
    run(ctx, build)
    ctx.input_mouse_button(cui.MOUSE_RIGHT, False)
    run(ctx, build, 2)
    assert targets and (targets[-1].item, targets[-1].link) == (1, -1)
