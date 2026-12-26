import cui

clicks = 0


def build(ui: cui.Context) -> None:
    global clicks
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            if ui.button("Save", variant=cui.BUTTON_PRIMARY, icon=cui.ICON_CHECK):
                clicks += 1
            ui.button("Cancel")
            ui.button("Outline", variant=cui.BUTTON_OUTLINE)
            ui.button("Ghost", variant=cui.BUTTON_GHOST)
            ui.button("Delete", variant=cui.BUTTON_DANGER)
        with ui.row(gap=8):
            ui.button("Small", size=cui.SIZE_SM)
            ui.button("Saving", loading=True)
            ui.button("Disabled", disabled=True)
        ui.text(f"Saved {clicks} times")


cui.App("Button", 560, 160).run(build)
