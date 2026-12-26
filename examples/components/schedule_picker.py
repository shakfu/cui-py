import cui

cron = cui.TextBuffer(64, "30 9 * * 1-5")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.schedule_picker("schedule", cron, utc=True, now=1_767_225_600, next_count=3)
        ui.muted(ui.cron_describe(cron.value) or "Not valid")


cui.App("Schedule picker", 520, 260).run(build)
