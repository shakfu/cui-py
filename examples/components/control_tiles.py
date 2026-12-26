import cui

wifi, focus = True, False


def build(ui: cui.Context) -> None:
    global wifi, focus
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12):
            _, wifi = ui.control_tile(
                "Wi-Fi", wifi, icon=cui.ICON_WIFI, detail="Home", wide=True
            )
            _, focus = ui.control_tile("Focus", focus, icon=cui.ICON_MOON)


cui.App("Control tiles", 460, 150).run(build)
