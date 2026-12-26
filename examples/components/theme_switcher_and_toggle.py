import cui

mode = 0


def build(ui: cui.Context) -> None:
    global mode
    with ui.column(pad=20, gap=12):
        with ui.row(gap=16):
            changed, mode = ui.theme_switcher(mode, False)
            if changed:
                ui.set_theme(cui.THEME_DARK if mode else cui.THEME_LIGHT)
            ui.theme_toggle()


cui.App("Theme switcher and toggle", 360, 110).run(build)
