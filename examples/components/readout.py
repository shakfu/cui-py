import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=40):
            ui.readout("Speed", "88", unit="km/h", detail="Limit 100")
            ui.readout("Battery", "64", unit="%", accent=True)


cui.App("Readout", 480, 140).run(build)
