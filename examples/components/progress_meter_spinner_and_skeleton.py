import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.progress(0.6, label="Uploading", show_value=True)
        ui.progress(0, indeterminate=True)
        ui.meter("Storage", 82, 128, "GB")
        ui.gauge("CPU", 0.42, 120)
        ui.skeleton(cui.pct(70), 14)


cui.App("Progress, meter, spinner and skeleton", 460, 330).run(build)
