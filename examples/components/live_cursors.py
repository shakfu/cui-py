import cui

people = [
    cui.LiveUser("Ada", tone=cui.TONE_ACCENT, x=60, y=130, says="Look here"),
    cui.LiveUser("Grace", tone=cui.TONE_SUCCESS, x=330, y=110, speaking=True),
]
view = cui.NodeView(0, 0, 1)


def build(ui: cui.Context) -> None:
    global view
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12):
            ui.presence_pill("here", people)
            ui.button("Shared button")
            ui.selection_ring(cui.COLOR_SUCCESS, name="Grace")
        with ui.node_editor("canvas", view, height=220) as editor:
            if editor:
                with ui.node(1, 60, 40, "Image"):
                    ui.node_output(11, "Color")
        view = editor.view
        ui.live_cursors("cursors", people, view=view)


cui.App("Live cursors", 560, 320).run(build)
