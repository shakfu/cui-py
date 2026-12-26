import cui

before = "def area(r):\n    return 3.14 * r * r\n\nprint(area(2))\n"
after = "import math\n\ndef area(r):\n    return math.pi * r * r\n\nprint(area(2))\n"


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.diff_view(
            "change",
            before,
            after,
            language="python",
            old_title="a.py",
            new_title="b.py",
            height=210,
        )


cui.App("Diff viewer", 640, 260).run(build)
