import math

import cui

steps = cui.DotSeries(
    [50 + 40 * math.sin(i / 9) for i in range(72)], "Steps", accent=True
)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.dot_chart("steps", [steps], 72, min=0, max=100, height=230)


cui.App("Dot-matrix chart", 640, 280).run(build)
