# click: 60, 38
import cui

color = cui.rgb(0x2A9D8F)


def build(ui: cui.Context) -> None:
    global color
    with ui.column(pad=20, gap=12):
        _, color = ui.color_picker("color", color)


cui.App("Color picker", 420, 380).run(build)
