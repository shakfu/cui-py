import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.dot_display("12:45", pitch=6, accent=True)


cui.App("Dot-matrix display", 260, 90).run(build)
