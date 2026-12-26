import cui

mode = 0
bold = cui.Ref(True)


def build(ui: cui.Context) -> None:
    global mode
    with ui.column(pad=20, gap=12):
        with ui.toolbar("edit", style=cui.TOOLBAR_GROUPED):
            with ui.toolbar_group():
                ui.toolbar_button(cui.ICON_UNDO_2, tooltip="Undo")
                ui.toolbar_button(cui.ICON_BOLD, tooltip="Bold", toggle=bold)
                ui.toolbar_button(cui.ICON_PALETTE, tooltip="Color")
                ui.flyout_mark()
            with ui.toolbar_group():
                icons = [cui.ICON_TARGET, cui.ICON_MOVE, cui.ICON_PENCIL]
                _, mode = ui.toolbar_radio(
                    "mode", icons, mode, labels=["Select", "Pan", "Draw"]
                )
            if ui.toolbar_primary(cui.ICON_PLAY, tooltip="Run"):
                ui.toast("Running")


cui.App("Grouped toolbar", 640, 130).run(build)
