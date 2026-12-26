import cui

stops = [
    cui.GradientStop(0, cui.rgb(0x264653)),
    cui.GradientStop(0.5, cui.rgb(0xE9C46A)),
    cui.GradientStop(1, cui.rgb(0xE76F51)),
]


def build(ui: cui.Context) -> None:
    global stops
    with ui.column(pad=20, gap=12):
        _, stops = ui.gradient_editor("sky", stops, 8)


cui.App("Gradient editor", 460, 200).run(build)
