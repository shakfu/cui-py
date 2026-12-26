import cui

source = cui.TextBuffer(
    10_000, "import math\n\n\ndef area(r: float) -> float:\n    return math.pi * r**2\n"
)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.code_editor("source", source, lang="python", height=160)
        ui.muted(f"Line {result.line}, column {result.column}")


cui.App("Code editor", 560, 230).run(build)
