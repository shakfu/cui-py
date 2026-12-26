import cui

image = 0


def build(ui: cui.Context) -> None:
    global image
    with ui.column(pad=20, gap=12):
        _, image = ui.avatar_upload("photo", "Ada Lovelace", image, 80)


cui.App("Avatar upload", 360, 140).run(build)
