import cui

pixels = bytes(v for y in range(64) for x in range(64) for v in (x * 4, 90, y * 4, 255))
picture = 0


def build(ui: cui.Context) -> None:
    global picture
    with ui.column(pad=20, gap=12):
        if not picture:
            picture = ui.image_create(64, 64, pixels)
        with ui.row(gap=16):
            ui.image(picture, width=140, height=140, radius=12)
            ui.image(picture, width=64, height=64, radius=32)


cui.App("Image", 360, 200).run(build)
