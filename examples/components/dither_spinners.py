import cui

styles = [cui.SPINNER_ARC, cui.SPINNER_ORBIT, cui.SPINNER_RADAR, cui.SPINNER_PLASMA]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=24):
            for style in styles:
                ui.spinner(48, style=style)


cui.App("Dither spinners", 460, 130).run(build)
