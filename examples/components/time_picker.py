import cui

hour, minute = 9, 30


def build(ui: cui.Context) -> None:
    global hour, minute
    with ui.column(pad=20, gap=12):
        _, hour, minute = ui.time_picker(
            "start", hour, minute, label="Start", width=160
        )


cui.App("Time picker", 420, 130).run(build)
