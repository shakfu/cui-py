import cui

data = bytes(range(48, 176))
selection = cui.HexSelection(4, 6, 9)


def build(ui: cui.Context) -> None:
    global selection
    with ui.column(pad=20, gap=12):
        _, selection = ui.hex_view("file", data, selection, height=200)


cui.App("Hex viewer", 640, 260).run(build)
