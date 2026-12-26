import cui

quality = 2


def build(ui: cui.Context) -> None:
    global quality
    with ui.column(pad=20, gap=12):
        _, quality = ui.step_slider(
            "Quality", quality, 0, 3, labels=["Low", "Medium", "High", "Best"]
        )


cui.App("Step slider", 420, 120).run(build)
