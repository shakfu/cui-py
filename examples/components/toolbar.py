import cui

bold = cui.Ref(True)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.toolbar("tools"):
            ui.toolbar_button(cui.ICON_UNDO_2, tooltip="Undo", shortcut="Ctrl Z")
            ui.toolbar_button(cui.ICON_REDO_2, tooltip="Redo", disabled=True)
            ui.toolbar_separator()
            ui.toolbar_button(cui.ICON_BOLD, tooltip="Bold", toggle=bold)
            ui.toolbar_spacer()
            ui.toolbar_button(cui.ICON_SHARE_2, label="Share")


cui.App("Toolbar", 460, 90).run(build)
