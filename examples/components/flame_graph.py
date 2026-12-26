import cui

spans = cui.flame_sort(
    [
        cui.FlameSpan("main", 0, 100),
        cui.FlameSpan("load", 2, 38, 1),
        cui.FlameSpan("parse", 10, 34, 2),
        cui.FlameSpan("draw", 40, 96, 1),
        cui.FlameSpan("text", 44, 70, 2),
        cui.FlameSpan("shadow", 72, 90, 2),
    ]
)
view = cui.FlameView(0, 100, 0)
selected = -1


def build(ui: cui.Context) -> None:
    global view, selected
    with ui.column(pad=20, gap=12):
        _, view, selected = ui.flame_graph("profile", spans, view, selected, height=200)


cui.App("Flame graph", 640, 250).run(build)
