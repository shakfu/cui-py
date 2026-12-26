import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=32):
            ui.loader(style=cui.LOADER_DOTS)
            ui.loader(style=cui.LOADER_BARS)
            ui.loader(style=cui.LOADER_GRID)
            ui.loader(style=cui.LOADER_ORBIT)


cui.App("Loaders", 460, 100).run(build)
