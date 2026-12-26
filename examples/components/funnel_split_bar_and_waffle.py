import cui

stages = [
    cui.VizItem("Visits", 1200),
    cui.VizItem("Trials", 420),
    cui.VizItem("Sales", 130),
]
share = [cui.VizItem("Rent", 48), cui.VizItem("Food", 32), cui.VizItem("Fun", 20)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.funnel("sales", stages, height=160)
        ui.split_bar("budget", share)
        ui.waffle("budget-grid", share)


cui.App("Funnel, split bar and waffle", 640, 470).run(build)
