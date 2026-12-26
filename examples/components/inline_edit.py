import cui

title = cui.TextBuffer(80, "Click to rename me")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.inline_edit("title", title, size=18) & cui.SUBMITTED:
            ui.toast(f"Renamed to {title.value}")


cui.App("Inline edit", 360, 90).run(build)
