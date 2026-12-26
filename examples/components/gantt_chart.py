import datetime

import cui

start = datetime.date(2026, 3, 2)
tasks = [
    cui.GanttTask("Design", "Ada", 0, 5, 1.0, depends_on=-1),
    cui.GanttTask("Build", "Grace", 5, 14, 0.4, depends_on=0),
    cui.GanttTask("Release", None, 15, 15, milestone=True, depends_on=1),
]


def build(ui: cui.Context) -> None:
    global tasks
    with ui.column(pad=20, gap=12):
        _, tasks = ui.gantt("plan", tasks, start, 21, height=210)


cui.App("Gantt chart", 760, 270).run(build)
