import cui

requests = [
    cui.NetRequest(
        "/", "GET", 200, "document", 14_200, 0.0, [0, 0.02, 0.03, 0.04, 0.11, 0.02]
    ),
    cui.NetRequest(
        "/app.js", "GET", 200, "script", 182_000, 0.23, [0.01, 0, 0, 0, 0.08, 0.14]
    ),
    cui.NetRequest(
        "/logo.png", "GET", 404, "image", 900, 0.25, [0.04, 0, 0, 0, 0.06, 0.01]
    ),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.waterfall("network", requests, dom_loaded=0.4, loaded=0.52, height=190)


cui.App("Network waterfall", 760, 240).run(build)
