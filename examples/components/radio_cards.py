import cui

plans = [
    cui.Choice("Free", "One project", cui.ICON_USER),
    cui.Choice("Team", "Ten projects", cui.ICON_USERS, "Popular"),
]
plan = 1


def build(ui: cui.Context) -> None:
    global plan
    with ui.column(pad=20, gap=12):
        _, plan = ui.radio_cards("plan", plans, plan, columns=2)


cui.App("Radio cards", 520, 190).run(build)
