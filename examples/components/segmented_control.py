import cui

view = 1


def build(ui: cui.Context) -> None:
    global view
    with ui.column(pad=20, gap=12):
        _, view = ui.segmented("view", ["Day", "Week", "Month"], view)


cui.App("Segmented control", 420, 90).run(build)
