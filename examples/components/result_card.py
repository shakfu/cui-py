import cui

pixels = bytes(
    v for y in range(64) for x in range(96) for v in (x * 2, 120, y * 3, 255)
)
image = 0
scale = 0


def build(ui: cui.Context) -> None:
    global image, scale
    with ui.column(pad=20, gap=12):
        if not image:
            image = ui.image_create(96, 64, pixels)
        if ui.result_card(
            "sky",
            image,
            "Sky",
            caption="96 x 64",
            badge="New",
            image_w=96,
            image_h=64,
            width=300,
            aspect=0.75,
        ):
            ui.toast("Open")
        with ui.toolbar("result", style=cui.TOOLBAR_FLOATING):
            _, scale = ui.toolbar_cycle(
                "scale", ["1x", "2x", "4x"], scale, tooltip="Scale"
            )
            ui.toolbar_button(cui.ICON_DOWNLOAD, tooltip="Save")


cui.App("Result card", 340, 330).run(build)
