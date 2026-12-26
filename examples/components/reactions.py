import cui

items = [
    cui.Reaction(cui.ICON_THUMBS_UP, 4, True),
    cui.Reaction(cui.ICON_HEART, 2, False),
]


def build(ui: cui.Context) -> None:
    global items
    with ui.column(pad=20, gap=12):
        _, items = ui.reactions("post", items)


cui.App("Reactions", 360, 90).run(build)
