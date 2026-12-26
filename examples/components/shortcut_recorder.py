import cui

combo = cui.KeyCombo(cui.MOD_CTRL | cui.MOD_SHIFT, cui.KEY_K)


def build(ui: cui.Context) -> None:
    global combo
    with ui.column(pad=20, gap=12):
        _, combo = ui.shortcut_recorder("palette", combo)
        ui.muted(f"Recorded: {ui.shortcut_label(combo)}")


cui.App("Shortcut recorder", 360, 120).run(build)
