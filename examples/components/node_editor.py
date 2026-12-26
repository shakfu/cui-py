import cui

view = cui.NodeView(0, 0, 1)
links = {1: (11, 21)}


def build(ui: cui.Context) -> None:
    global view
    with ui.node_editor("graph", view, height=cui.FILL) as editor:
        if editor:
            with ui.node(1, 60, 80, "Image", icon=cui.ICON_IMAGE):
                ui.node_output(11, "Color")
            with ui.node(2, 360, 120, "Blur"):
                ui.node_input(21, "Input")
                ui.node_output(22, "Output")
            for key, (start, end) in links.items():
                ui.node_link(key, start, end)
            created, start, end = ui.node_link_created()
            if created:
                links[max(links, default=0) + 1] = (start, end)
    view = editor.view


cui.App("Node editor", 680, 340).run(build)
