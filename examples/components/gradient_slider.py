import cui

hue, warmth = 200.0, 5200.0


def build(ui: cui.Context) -> None:
    global hue, warmth
    with ui.column(pad=20, gap=12):
        _, hue = ui.gradient_slider("Hue", hue, 0, 360, track=cui.GRADIENT_HUE)
        _, warmth = ui.gradient_slider(
            "Warmth",
            warmth,
            2000,
            9000,
            track=cui.GRADIENT_TEMPERATURE,
            format="%.0f K",
        )


cui.App("Gradient slider", 420, 230).run(build)
