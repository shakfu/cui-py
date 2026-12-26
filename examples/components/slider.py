import cui

volume, low, high = 40.0, 20.0, 70.0


def build(ui: cui.Context) -> None:
    global volume, low, high
    with ui.column(pad=20, gap=12):
        _, volume = ui.slider("Volume", volume, 0, 100, show_value=True)
        _, low, high = ui.range_slider("Price", low, high, 0, 100)


cui.App("Slider", 420, 170).run(build)
