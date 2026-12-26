import cui


def build(ui: cui.Context) -> None:
    with ui.dockspace("main", layout="dock1 h0.3([Files],[Editor])"):
        with ui.dock_panel("Files", True, icon=cui.ICON_FOLDER) as files:
            if files:
                ui.list_item("main.py", icon=cui.ICON_FILE)
        with ui.dock_panel("Editor", True, dirty=True) as editor:
            if editor:
                ui.text("Drag a tab to move its panel.")


cui.App("Docking", 720, 420).run(build)
