import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.skeleton_group():
            with ui.row(gap=12):
                ui.skeleton(40, 40)
                with ui.column(gap=8, width=cui.FILL):
                    ui.skeleton(cui.pct(60), 12)
                    ui.skeleton(cui.FILL, 12)


cui.App("Skeleton group", 420, 150).run(build)
