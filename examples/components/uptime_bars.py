import datetime

import cui

services = [
    cui.UptimeService("Website", [1.0] * 60 + [0.97] + [1.0] * 29),
    cui.UptimeService("Database", [1.0] * 80 + [0.62] + [1.0] * 9),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.uptime("status", services, last_day=datetime.date(2026, 3, 31))


cui.App("Uptime bars", 640, 210).run(build)
