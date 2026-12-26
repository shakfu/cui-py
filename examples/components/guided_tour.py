import cui

step = 0


def build(ui: cui.Context) -> None:
    global step
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            ui.button("New")
            new = ui.last_id()
            ui.button("Share")
            share = ui.last_id()
        steps = [
            cui.TourStep(new, "Create", "Start a document here."),
            cui.TourStep(share, "Share", "Send it to someone."),
        ]
        _, step = ui.tour("intro", steps, step)


cui.App("Guided tour", 560, 290).run(build)
