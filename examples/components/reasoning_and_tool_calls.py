# click: 60, 38
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.reasoning("why", seconds=4) as thoughts:
            if thoughts:
                ui.secondary("The test fails only on Linux.")
        ui.tool_call(
            "read",
            "Read file",
            status=cui.TASK_DONE,
            detail="src/main.py",
            input='{"path": "src/main.py"}',
            output="print('hello')",
            seconds=0.2,
        )


cui.App("Reasoning and tool calls", 520, 160).run(build)
