import cui

view = cui.NodeView(0, 0, 1)


def build(ui: cui.Context) -> None:
    global view
    with ui.node_editor("graph", view, height=cui.FILL) as editor:
        if editor:
            with ui.node(1, 60, 80, "Image"):
                ui.node_output(11, "Color")
    view = editor.view
    _, view = ui.canvas_controls("zoom", view, content=cui.Rect(0, 0, 800, 600))


cui.App("Canvas controls", 480, 280).run(build)
