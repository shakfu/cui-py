# click: 128, 38
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        chosen = ui.split_button(
            "Save", ["Save as...", "Save a copy"], icon=cui.ICON_SAVE
        )
        if chosen == 0:
            ui.toast("Saved")
        elif chosen > 0:
            ui.toast("Saved under another name")


cui.App("Split button", 360, 210).run(build)
