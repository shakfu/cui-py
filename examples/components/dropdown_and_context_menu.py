# click: 60, 38
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.menu("Actions") as menu:
            if menu:
                if ui.menu_item("Duplicate", icon=cui.ICON_COPY, shortcut="Ctrl D"):
                    ui.toast("Duplicated")
                ui.menu_item("Show grid", checked=True)
                ui.menu_separator()
                ui.menu_item("Delete", icon=cui.ICON_TRASH_2, danger=True)
        ui.list_item("Right-click this row")
        with ui.context_menu("row") as context:
            if context:
                ui.menu_item("Rename")


cui.App("Dropdown and context menu", 420, 260).run(build)
