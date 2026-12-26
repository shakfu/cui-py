import datetime

import cui

monday = datetime.date(2026, 3, 9)
events = [
    cui.CalEvent("Stand-up", "Room 2", 0, 9, 9.5),
    cui.CalEvent("Review", None, 2, 10, 12, cui.TONE_SUCCESS),
]


def build(ui: cui.Context) -> None:
    global events
    with ui.column(pad=20, gap=12):
        _, events = ui.week_calendar(
            "week", monday, events, start_hour=8, end_hour=16, height=400
        )


cui.App("Week calendar", 760, 460).run(build)
