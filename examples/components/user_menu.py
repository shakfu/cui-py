# click: 100, 44
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.user_menu("Ada Lovelace", detail="ada@example.com") as menu:
            if menu:
                ui.menu_item("Profile", icon=cui.ICON_USER)
                ui.menu_item("Settings", icon=cui.ICON_SETTINGS)
                ui.menu_separator()
                if ui.menu_item("Sign out", icon=cui.ICON_LOG_OUT):
                    ui.toast("Signed out")


cui.App("User menu", 360, 230).run(build)
