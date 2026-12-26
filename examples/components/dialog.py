import cui

showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        if ui.button("Rename"):
            showing = True
        close = False
        with ui.dialog(
            "Rename the file", showing, description="Choose a new name."
        ) as d:
            if d:
                with ui.dialog_footer():
                    close = ui.button("Cancel")
                    if ui.button("Rename", variant=cui.BUTTON_PRIMARY):
                        close = True
        showing = d.open and not close


cui.App("Dialog", 560, 330).run(build)
