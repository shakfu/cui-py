import cui

style = [True, False, False]


def build(ui: cui.Context) -> None:
    global style
    with ui.column(pad=20, gap=12):
        _, style = ui.toggle_group(
            "style",
            ["Bold", "Italic", "Underline"],
            style,
            icons=[cui.ICON_BOLD, cui.ICON_ITALIC, cui.ICON_UNDERLINE],
            icon_only=True,
        )


cui.App("Toggle group", 360, 90).run(build)
