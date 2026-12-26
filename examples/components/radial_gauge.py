import cui

bands = [
    cui.GaugeBand(60, cui.TONE_SUCCESS, "Good"),
    cui.GaugeBand(85, cui.TONE_WARNING, "Warm"),
    cui.GaugeBand(100, cui.TONE_DANGER, "Hot"),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.radial_gauge("cpu", 72, 0, 100, label="CPU", unit="C", bands=bands, size=200)


cui.App("Radial gauge", 360, 230).run(build)
