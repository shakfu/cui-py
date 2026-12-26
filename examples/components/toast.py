import cui

shown = False


def build(ui: cui.Context) -> None:
    global shown
    with ui.column(pad=20, gap=12):
        if ui.button("Save") or not shown:
            shown = True
            ui.toast("Saved", description="notes.txt", tone=cui.TONE_SUCCESS)


cui.App("Toast", 460, 230).run(build)
