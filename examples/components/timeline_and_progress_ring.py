import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.timeline_item("Order placed", time="09:12", icon=cui.ICON_CHECK)
        ui.timeline_item("Packed", time="11:40", description="In Berlin")
        ui.timeline_item("On its way", time="14:05", tone=cui.TONE_ACCENT, last=True)
        ui.progress_ring("Done", 0.66, 90)


cui.App("Timeline and progress ring", 460, 330).run(build)
