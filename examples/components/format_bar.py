import cui

style = cui.TextFormat(bold=True, style=3, size=16)


def build(ui: cui.Context) -> None:
    global style
    with ui.column(pad=20, gap=12):
        action, style = ui.format_bar("format", style)
        if action & cui.FORMAT_DELETE:
            ui.toast("Deleted")


cui.App("Format bar", 640, 120).run(build)
