import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.confirm_button(
            "Delete", confirm_label="Click again", icon=cui.ICON_TRASH_2
        ):
            ui.toast("Deleted")


cui.App("Confirm button", 360, 90).run(build)
