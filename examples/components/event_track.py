import cui

cups = [8.0, 11.0, 12.25]
selected = cui.Ref(-1)


def build(ui: cui.Context) -> None:
    global cups
    with ui.column(pad=20, gap=12):
        _, cups = ui.event_track(
            "cups", cups, 8, 6, 24, step=0.25, units=cui.AXIS_HOURS, selected=selected
        )


cui.App("Event track", 600, 130).run(build)
