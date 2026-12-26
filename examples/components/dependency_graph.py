import cui

nodes = [
    cui.GraphNode("app", "main.py", cui.TONE_ACCENT),
    cui.GraphNode("core"),
    cui.GraphNode("text"),
    cui.GraphNode("fonts"),
]
edges = [
    cui.GraphEdge(0, 1),
    cui.GraphEdge(0, 2),
    cui.GraphEdge(1, 3),
    cui.GraphEdge(2, 3, style=cui.GRAPH_EDGE_DASHED),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.graph_view("modules", nodes, edges, height=230)


cui.App("Dependency graph", 640, 280).run(build)
