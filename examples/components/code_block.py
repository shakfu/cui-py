import cui

source = """def greet(name: str) -> str:
    # say hello
    return f"Hello, {name}"
"""


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.code_block(
            "greet", source, lang="python", title="greet.py", line_numbers=True
        )


cui.App("Code block", 520, 210).run(build)
