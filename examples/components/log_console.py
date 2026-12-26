import cui

log = cui.LogBuffer()
log.append("Server started", cui.LOG_INFO, 0.0)
log.append("Cache is cold", cui.LOG_DEBUG, 0.4)
log.append("Disk almost full", cui.LOG_WARN, 2.1)
log.append("Connection lost", cui.LOG_ERROR, 3.7)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.log_view("log", log, timestamps=True, height=210)


cui.App("Log console", 600, 260).run(build)
