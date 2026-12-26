import cui

nodes = ["Salary", "Budget", "Rent", "Food", "Savings"]
links = [
    cui.SankeyLink(0, 1, 100),
    cui.SankeyLink(1, 2, 45),
    cui.SankeyLink(1, 3, 25),
    cui.SankeyLink(1, 4, 30),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.sankey("money", nodes, links, height=260)


cui.App("Sankey", 640, 320).run(build)
