# click: 22, 18
import cui


def build(ui: cui.Context) -> None:
    with ui.menu_bar("menus"):
        with ui.menu_bar_menu("File") as file:
            if file:
                if ui.menu_item("Open...", shortcut="Ctrl O"):
                    ui.toast("Open")
                ui.menu_separator()
                ui.menu_item("Quit")
        with ui.menu_bar_menu("Edit") as edit:
            if edit:
                ui.menu_item("Undo", shortcut="Ctrl Z")


cui.App("Menu bar", 420, 230).run(build)
