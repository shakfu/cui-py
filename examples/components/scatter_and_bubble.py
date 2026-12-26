import cui

cities = cui.ScatterSeries("Cities", [(1, 3), (2, 5), (4, 4), (6, 8)], [3, 8, 4, 12])
towns = cui.ScatterSeries("Towns", [(1, 1), (3, 2), (5, 3)])


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.scatter_chart(
            "places", [cities, towns], x_label="Area", y_label="People", height=280
        )


cui.App("Scatter and bubble", 600, 340).run(build)
