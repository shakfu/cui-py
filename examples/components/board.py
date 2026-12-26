import cui

view = cui.NodeView(0, 0, 1)
notes = {1: cui.Rect(40, 60, 170, 90), 2: cui.Rect(320, 150, 170, 90)}


def build(ui: cui.Context) -> None:
    global view
    with ui.board("notes", view, height=cui.FILL) as board:
        if board:
            for key, rect in notes.items():
                with ui.board_item(key, rect, tone=cui.TONE_WARNING) as item:
                    ui.text(f"Note {key}. Drag me.")
                notes[key] = item.rect
            ui.board_link(1, 1, 2, label="leads to")
    view = board.view


cui.App("Board", 640, 380).run(build)
