# hover: 60, 38
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.button("Hover me")
        ui.tooltip("Shown when the pointer rests on the button")


cui.App("Tooltip", 420, 130).run(build)
