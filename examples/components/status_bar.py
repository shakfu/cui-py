import cui


def build(ui: cui.Context) -> None:
    ui.spacer()
    with ui.status_bar("status"):
        ui.status_bar_text("Ready", icon=cui.ICON_CHECK, tone=cui.TONE_SUCCESS)
        ui.status_bar_progress(0.6, label="Indexing")
        ui.status_bar_spacer()
        if ui.status_bar_item("Python 3.14"):
            ui.toast("Choose an interpreter")


cui.App("Status bar", 560, 90).run(build)
