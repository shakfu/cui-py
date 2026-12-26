import cui

status = cui.STATUS_IDLE


def build(ui: cui.Context) -> None:
    global status
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            if ui.status_button("Deploy", status, busy_label="Deploying"):
                status = cui.STATUS_BUSY  # set STATUS_SUCCESS or STATUS_ERROR when done
            ui.status_button("Sync", cui.STATUS_BUSY, busy_label="Syncing")
            ui.status_button("Send", cui.STATUS_SUCCESS, success_label="Sent")


cui.App("Status button", 420, 90).run(build)
