import cui

keys = [
    cui.CurveKey(0, 0, mode=cui.CURVE_SMOOTH),
    cui.CurveKey(0.4, 0.8, mode=cui.CURVE_SMOOTH),
    cui.CurveKey(1, 0.3, mode=cui.CURVE_SMOOTH),
]


def build(ui: cui.Context) -> None:
    global keys
    with ui.column(pad=20, gap=12):
        _, keys = ui.curve_editor("fade", keys, 16, x_max=1, y_max=1, height=260)


cui.App("Curve editor", 560, 350).run(build)
