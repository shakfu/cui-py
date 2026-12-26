import cui

x, angle = 12.0, 45.0


def build(ui: cui.Context) -> None:
    global x, angle
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12):
            _, x = ui.scrub("X", x, 0, 100, step=0.5, width=120)
            _, angle = ui.scrub("Angle", angle, 0, 360, suffix="deg", width=150)
        ui.muted("Drag a label, or click a number to type.")


cui.App("Scrub field", 360, 130).run(build)
