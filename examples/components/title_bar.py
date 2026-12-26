import cui

query = cui.TextBuffer(64)


def build(ui: cui.Context) -> None:
    # with App(custom_title_bar=True) this replaces the window's own bar, on Windows
    with ui.title_bar("title", icon=cui.ICON_NOTEBOOK_PEN, title="Notes"):
        ui.search("find", query, size=cui.SIZE_SM, width=200)
        ui.spacer()
        ui.icon_button(cui.ICON_SETTINGS, size=cui.SIZE_SM, tooltip="Settings")


cui.App("Title bar", 560, 110).run(build)
