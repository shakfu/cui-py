import cui

starred = False


def build(ui: cui.Context) -> None:
    global starred
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            if ui.icon_button(cui.ICON_STAR, tooltip="Star", selected=starred):
                starred = not starred
            ui.icon_button(
                cui.ICON_PENCIL, tooltip="Edit", variant=cui.BUTTON_SECONDARY
            )
            ui.icon_button(cui.ICON_PLUS, tooltip="Add", variant=cui.BUTTON_PRIMARY)


cui.App("Icon button", 360, 90).run(build)
