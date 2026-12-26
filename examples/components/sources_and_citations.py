import cui

sources = [
    cui.Source(
        "Python 3.14", "https://docs.python.org/3/", "What is new in this release."
    ),
    cui.Source("Cython", "https://cython.org/", "C extensions for Python."),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=4):
            ui.text("Cython compiles to C")
            ui.citation(2, sources[1])
        opened = ui.source_list("sources", sources)
        if opened >= 0:
            cui.open_url(sources[opened].url or "")


cui.App("Sources and citations", 560, 140).run(build)
