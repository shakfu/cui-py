# click: 60, 38
import cui

gap = 8.0


def build(ui: cui.Context) -> None:
    global gap
    with ui.column(pad=20, gap=12):
        if ui.button("Spacing"):
            ui.popover_toggle("spacing")
        with ui.popover("spacing", width=260) as p:
            if p:
                _, gap = ui.slider("Gap", gap, 0, 32, show_value=True)


cui.App("Popover", 420, 230).run(build)
