import cui

coffee = 0.6


def build(ui: cui.Context) -> None:
    global coffee
    with ui.column(pad=20, gap=12):
        _, coffee = ui.ratio_slider("Coffee", "Milk", coffee)


cui.App("Ratio slider", 420, 120).run(build)
