import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            ui.status_tag("Pending", cui.TAG_PENDING)
            ui.status_tag("In review", cui.TAG_IN_REVIEW)
            ui.status_tag("Passed", cui.TAG_SUCCESS)
            ui.status_tag("Failed", cui.TAG_FAILED)


cui.App("Status tag", 520, 100).run(build)
