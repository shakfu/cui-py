import datetime

import cui

week = cui.DateRange(datetime.date(2026, 3, 9), datetime.date(2026, 3, 20))


def build(ui: cui.Context) -> None:
    global week
    with ui.column(pad=20, gap=12):
        _, week = ui.date_range_picker("range", week, label="Period", width=280)
        _, week = ui.range_calendar("calendar", week, 2)


cui.App("Date range picker", 640, 400).run(build)
