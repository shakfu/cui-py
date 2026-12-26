import cui

seats = 5.0


def build(ui: cui.Context) -> None:
    global seats
    with ui.column(pad=20, gap=12):
        _, seats = ui.number("seats", seats, 1, 100, label="Seats", step=1)


cui.App("Number field", 360, 130).run(build)
