import cui

showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        if ui.button("Filters"):
            showing = True
        with ui.sheet("Filters", showing, side=cui.SIDE_RIGHT, size=280) as s:
            if s:
                ui.checkbox("In stock", True)
                ui.checkbox("On sale", False)
        showing = s.open


cui.App("Sheet", 640, 340).run(build)
