import cui

pixels = bytes(
    v for y in range(64) for x in range(96) for v in (x * 2, 120, y * 3, 255)
)
image = 0
view = cui.ImageView()
crop = cui.Rect(16, 8, 48, 40)


def build(ui: cui.Context) -> None:
    global image, view, crop
    with ui.column(pad=20, gap=12):
        if not image:
            image = ui.image_create(96, 64, pixels)
        with ui.row(gap=24):
            _, view = ui.image_viewer(
                "photo", image, 96, 64, view, width=320, height=280
            )
            _, crop = ui.cropper("crop", image, 96, 64, crop, width=320, height=280)


cui.App("Image viewer and cropper", 720, 340).run(build)
