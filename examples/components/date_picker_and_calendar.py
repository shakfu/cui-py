import datetime

import cui

day: datetime.date | None = datetime.date(2026, 3, 14)


def build(ui: cui.Context) -> None:
    global day
    with ui.column(pad=20, gap=12):
        _, day = ui.date_picker("due", day, label="Due date", width=220)
        _, day = ui.calendar("month", day)


cui.App("Date picker and calendar", 420, 460).run(build)
