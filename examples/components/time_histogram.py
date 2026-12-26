import random

import cui

rng = random.Random(2)
info = cui.HistogramSeries("Info", [rng.randint(20, 60) for _ in range(60)])
errors = cui.HistogramSeries(
    "Error", [rng.randint(0, 12) for _ in range(60)], cui.TONE_DANGER
)
start = 1_767_225_600.0
first, last = start + 900, start + 1800


def build(ui: cui.Context) -> None:
    global first, last
    with ui.column(pad=20, gap=12):
        _, first, last = ui.time_histogram(
            "logs", start, 60, 60, [info, errors], first, last, height=180, utc=True
        )


cui.App("Time histogram", 680, 230).run(build)
