import cui

files = [
    cui.CoverageFile("src/core/layout.py", 220, 209, 40, 31, 18, 18),
    cui.CoverageFile("src/core/text.py", 180, 121, 22, 10, 12, 9),
    cui.CoverageFile("src/main.py", 60, 21, 8, 2, 5, 2),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.coverage("coverage", files, height=210)
        if result.activated >= 0:
            ui.toast(files[result.activated].path or "")


cui.App("Coverage", 680, 260).run(build)
