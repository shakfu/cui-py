import cui

weight, low, high = 72.0, 20.0, 60.0
prices = [2, 5, 9, 14, 18, 15, 11, 7, 6, 4, 2, 1]


def build(ui: cui.Context) -> None:
    global weight, low, high
    with ui.column(pad=20, gap=12):
        _, weight = ui.ruler_slider("Weight", weight, 40, 120, unit="kg")
        _, low, high = ui.histogram_slider(
            "Price", prices, low, high, 0, 100, format="$%.0f"
        )


cui.App("Ruler and histogram sliders", 460, 280).run(build)
