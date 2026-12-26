import cui

orders = cui.Series("Orders", [32, 41, 38, 55, 61, 58])
returns = cui.Series("Returns", [4, 6, 3, 8, 7, 5])
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.bar_chart("orders", [orders, returns], labels=months, height=200)
        with ui.row(gap=24):
            ui.donut_chart(
                "share", [52, 31, 17], ["Search", "Direct", "Social"], height=180
            )
            ui.sparkline([3, 5, 4, 7, 6, 9], 140, 40, cui.COLOR_ACCENT)


cui.App("Charts", 640, 470).run(build)
