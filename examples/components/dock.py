import cui

apps = [("Files", cui.ICON_FOLDER), ("Mail", cui.ICON_MAIL), ("Music", cui.ICON_MUSIC)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.dock("apps"):
            for name, icon in apps:
                if ui.dock_item(icon, name, running=name == "Mail"):
                    ui.toast(f"Open {name}")
            ui.dock_separator()
            ui.dock_item(cui.ICON_SETTINGS, "Settings", badge=2)


cui.App("Dock", 480, 140).run(build)
