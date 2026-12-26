import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=24):
            ui.status_spinner("sync", cui.STATUS_BUSY)
            ui.text("Syncing")


cui.App("Status spinner", 360, 90).run(build)
