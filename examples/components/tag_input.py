import cui

tags = cui.TextBuffer(200, "python,cython,ui")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.tag_input("tags", tags, label="Tags", placeholder="Add a tag"):
            ui.toast(tags.value)


cui.App("Tag input", 420, 130).run(build)
