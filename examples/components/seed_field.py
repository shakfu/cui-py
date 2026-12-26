import cui

seed, locked = 48213, False


def build(ui: cui.Context) -> None:
    global seed, locked
    with ui.column(pad=20, gap=12):
        _, seed, locked = ui.seed_field("Seed", seed, locked)


cui.App("Seed field", 420, 120).run(build)
