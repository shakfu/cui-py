import cui

sections = [
    cui.TocItem("Install", "install"),
    cui.TocItem("Use", "use"),
    cui.TocItem("Test", "test"),
]


def build(ui: cui.Context) -> None:
    with ui.row(width=cui.FILL, height=cui.FILL, pad=20, gap=24, align=cui.ALIGN_START):
        with ui.column(width=140):
            ui.toc("page", sections)
        with ui.scroll(id="page", gap=12):
            for title, anchor, _ in sections:
                ui.toc_anchor(anchor or "")
                ui.heading(title or "", 3)
                for _ in range(8):
                    ui.text("A paragraph of this section.")


cui.App("Table of contents", 560, 300).run(build)
