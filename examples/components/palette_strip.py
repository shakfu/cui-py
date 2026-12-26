import cui

colors = [cui.rgb(c) for c in (0x264653, 0x2A9D8F, 0xE9C46A, 0xF4A261, 0xE76F51)]
locked = [False, True, False, False, False]


def build(ui: cui.Context) -> None:
    global colors, locked
    with ui.column(pad=20, gap=12):
        _, colors, locked = ui.palette_strip("Palette", colors, locked)


cui.App("Palette strip", 420, 170).run(build)
