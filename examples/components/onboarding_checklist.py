import cui

steps = [
    cui.CheckStep("Create an account", done=True),
    cui.CheckStep("Invite your team", "They get an email.", "Invite"),
    cui.CheckStep("Connect a calendar", action="Connect"),
]


def build(ui: cui.Context) -> None:
    global steps
    with ui.column(pad=20, gap=12):
        _, steps = ui.checklist("start", steps, title="Get started")


cui.App("Onboarding checklist", 460, 340).run(build)
