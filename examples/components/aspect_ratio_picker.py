import cui

ratios = [cui.Aspect(1, 1), cui.Aspect(4, 3), cui.Aspect(16, 9), cui.Aspect(9, 16)]
picked = 2


def build(ui: cui.Context) -> None:
    global picked
    with ui.column(pad=20, gap=12):
        _, picked = ui.aspect_picker("Aspect ratio", picked, ratios=ratios)


cui.App("Aspect ratio picker", 460, 150).run(build)
