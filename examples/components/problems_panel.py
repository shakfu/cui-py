import cui

diagnostics = [
    cui.Diagnostic(
        cui.SEVERITY_ERROR, "Undefined name 'x'", "src/main.py", 12, 5, "ruff", "F821"
    ),
    cui.Diagnostic(
        cui.SEVERITY_WARNING, "Line too long", "src/main.py", 40, 121, "ruff", "E501"
    ),
    cui.Diagnostic(cui.SEVERITY_INFO, "Consider a tuple", "src/util.py", 3, 1),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.problems("problems", diagnostics, height=210)
        if result.activated >= 0:
            ui.toast(f"Open {diagnostics[result.activated].file}")


cui.App("Problems panel", 640, 260).run(build)
