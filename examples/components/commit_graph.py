import cui

commits = [
    cui.Commit("a1b2c3d4", "Merge branch 'fix'", "Ada", "2 hours ago", "main", (1, 2)),
    cui.Commit("b2c3d4e5", "Update the docs", "Ada", "5 hours ago", None, (3, -1)),
    cui.Commit("c3d4e5f6", "Fix the crash", "Grace", "1 day ago", "fix", (3, -1)),
    cui.Commit("d4e5f6a7", "First commit", "Ada", "Mar 3", "tag: v0.1", (-1, -1)),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.commit_graph("history", commits, height=180)


cui.App("Commit graph", 720, 230).run(build)
