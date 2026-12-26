import cui

tabs = [
    cui.DocTab("main.py", cui.ICON_FILE),
    cui.DocTab("notes.md", cui.ICON_FILE, dirty=True),
]
current = 0


def build(ui: cui.Context) -> None:
    global current
    with ui.column(pad=20, gap=12):
        result, current = ui.doc_tabs("tabs", tabs, current)
        if result.close >= 0:
            del tabs[result.close]


cui.App("Document tabs", 520, 100).run(build)
