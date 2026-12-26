import cui


def picture(red: int) -> bytes:
    return bytes(
        v for y in range(64) for x in range(96) for v in (red, x * 2, y * 3, 255)
    )


images: list[int] = []
position = 0.5


def build(ui: cui.Context) -> None:
    global position
    with ui.column(pad=20, gap=12):
        if not images:
            images.extend(ui.image_create(96, 64, picture(red)) for red in (40, 220))
        with ui.row(gap=32):
            _, position = ui.image_compare(
                "edit", images[0], images[1], position, width=300, height=200
            )
            with ui.card_stack("cards", 3, width=220, height=170):
                for depth in reversed(range(3)):
                    with ui.card_stack_item(depth), ui.column(pad=16):
                        ui.heading(f"Card {depth + 1}", 4)


cui.App("Image compare and card stack", 640, 260).run(build)
