import cui

channels = [
    cui.VizItem("Search", 52),
    cui.VizItem("Direct", 31),
    cui.VizItem("Social", 17),
]
rings = [
    cui.VizItem("Move", 0.8),
    cui.VizItem("Exercise", 0.6),
    cui.VizItem("Stand", 0.9),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.bar_list("channels", channels)
        ui.activity_rings("today", rings, size=110, legend=True)


cui.App("Bar list and activity rings", 560, 280).run(build)
