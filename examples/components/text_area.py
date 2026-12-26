import cui

notes = cui.TextBuffer(1000, "Several lines of text.\nEnter starts a new one.")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.textarea("notes", notes, label="Notes", height=100)


cui.App("Text area", 420, 190).run(build)
