import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.empty_state(
            "No projects",
            icon=cui.ICON_FOLDER,
            description="Projects you create appear here.",
            action="New project",
        ):
            ui.toast("Created")


cui.App("Empty state", 420, 260).run(build)
