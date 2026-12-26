import cui

names = [cui.ICON_HOUSE, cui.ICON_SEARCH, cui.ICON_BELL, cui.ICON_STAR, cui.ICON_MUSIC]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=16):
            for name in names:
                ui.icon(name, 24, cui.COLOR_FOREGROUND)
            ui.icon(cui.ICON_HEART, 32, cui.COLOR_DANGER)
            ui.icon(cui.ICON_ZAP, 32, cui.COLOR_WARNING)


cui.App("Icons", 460, 110).run(build)
