# click: 60, 38
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.button("Remove"):
            ui.popover_open("sure")
        if ui.confirm_popover("sure", title="Remove this item?", danger=True):
            ui.toast("Removed")


cui.App("Confirm popover", 420, 230).run(build)
