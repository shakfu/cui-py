import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.button_group():
            ui.button("Day")
            ui.button("Week")
            ui.button("Month")
        with ui.row(gap=8):
            ui.code("pip install cui-py")
            ui.copy_button("copy", "pip install cui-py")
        if ui.hold_button("Hold to delete", icon=cui.ICON_TRASH_2):
            ui.toast("Deleted")


cui.App("Button group, copy and hold to confirm", 420, 180).run(build)
