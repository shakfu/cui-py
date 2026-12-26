import cui

load = [float((r * 5 + c * 3) % 17) for r in range(5) for c in range(14)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.heatmap("load", load, 5, 14)


cui.App("Heatmap", 520, 230).run(build)
