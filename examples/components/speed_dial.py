# click: 180, 214
import cui

actions = [
    cui.SpeedAction(cui.ICON_FILE_TEXT, "Note"),
    cui.SpeedAction(cui.ICON_IMAGE, "Picture"),
    cui.SpeedAction(cui.ICON_MIC, "Recording"),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.gap(170)
        with ui.row(justify=cui.JUSTIFY_CENTER):
            chosen = ui.speed_dial("add", actions, tooltip="Add")
        if chosen >= 0:
            ui.toast(f"New {actions[chosen].label}")


cui.App("Speed dial", 360, 260).run(build)
