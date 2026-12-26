import cui

frames = [
    cui.StackFrame(
        "area",
        "src/shapes.py",
        4,
        12,
        source=[
            "def area(r):",
            "    if r is None:",
            "        print(r)",
            "    return math.pi * r**2",
        ],
        source_first=1,
    ),
    cui.StackFrame("main", "src/main.py", 9, 5),
    cui.StackFrame("run", "lib/runner.py", 88, 9, external=True),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.stack_trace(
            "crash",
            frames,
            title="TypeError",
            message="unsupported operand type(s) for **",
            lang="python",
        )


cui.App("Stack trace", 640, 330).run(build)
