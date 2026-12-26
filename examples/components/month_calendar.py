import datetime

import cui

month: datetime.date | None = datetime.date(2026, 3, 1)
events = [
    cui.MonthEvent(
        "Trip", datetime.date(2026, 3, 10), datetime.date(2026, 3, 13), all_day=True
    ),
    cui.MonthEvent(
        "Dentist",
        datetime.date(2026, 3, 18),
        datetime.date(2026, 3, 18),
        9.5,
        tone=cui.TONE_DANGER,
    ),
]


def build(ui: cui.Context) -> None:
    global month
    with ui.column(pad=20, gap=12):
        _, month = ui.month_calendar("calendar", month, events)


cui.App("Month calendar", 760, 680).run(build)
