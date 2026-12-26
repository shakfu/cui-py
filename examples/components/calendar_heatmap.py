import datetime

import cui

start = datetime.date(2026, 1, 1)
commits = [float(i * 7 % 11 if i % 7 < 5 else 0) for i in range(300)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.calendar_heatmap("commits", start, commits, unit="commits")


cui.App("Calendar heatmap", 760, 210).run(build)
