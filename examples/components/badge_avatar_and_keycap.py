import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            ui.badge("Draft")
            ui.badge("Live", tone=cui.TONE_SUCCESS, dot=True)
            ui.badge("Failed", tone=cui.TONE_DANGER, icon=cui.ICON_X)
        with ui.row(gap=8):
            ui.avatar("Ada Lovelace")
            ui.avatar("Grace Hopper", status="online")
            ui.avatar_group(["Ada", "Grace", "Edsger", "Barbara"], 3, 32)
        with ui.row(gap=8):
            ui.text("Press")
            ui.kbd("Ctrl K")


cui.App("Badge, avatar and keycap", 440, 170).run(build)
