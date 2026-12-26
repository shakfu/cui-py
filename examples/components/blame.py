import cui

lines = ["import math", "", "def area(r):", "    return math.pi * r * r"]
commits = [
    cui.BlameCommit("4f1c2ab9", "Ada", "First version", 1_760_000_000),
    cui.BlameCommit("9d03e7c1", "Grace", "Use math.pi", 1_767_000_000),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.blame(
            "area.py",
            lines,
            [1, 1, 0, 1],
            commits,
            lang="python",
            now=1_770_000_000,
            height=150,
        )


cui.App("Blame", 640, 200).run(build)
