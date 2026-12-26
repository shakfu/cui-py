import cui

load = cui.Series("Load", [12, 18, 31, 64, 42, 38, 25])
notes = [
    cui.ChartAnnotation(cui.ANNOTATION_POINT, 3, 64, "Peak 64", "13:06", accent=True),
    cui.ChartAnnotation(cui.ANNOTATION_Y, y=50, label="Limit"),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.line_chart("load", [load], annotations=notes, area=True, height=250)


cui.App("Chart annotations", 640, 300).run(build)
