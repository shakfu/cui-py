import cui

steps = [
    cui.PlanStep("Read the code", status=cui.TASK_DONE),
    cui.PlanStep("Fix the bug", "src/main.py", cui.TASK_RUNNING),
    cui.PlanStep("Run the tests", status=cui.TASK_PENDING),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.agent_plan("plan", steps, title="Plan")
        ui.agent_status("Editing src/main.py", status=cui.TASK_RUNNING, seconds=12)


cui.App("Agent plan and status", 480, 260).run(build)
