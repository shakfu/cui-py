import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.heading("Heading", 2)
        ui.text("Body text wraps to the width it gets.")
        ui.secondary("Supporting text")
        ui.muted("Small, muted text")
        ui.text("A color and a size", size=18, color=cui.COLOR_INFO)
        with ui.row(gap=8):
            ui.text("Run")
            ui.code("pip install cui-py")
        if ui.link("Open the website"):
            cui.open_url("https://github.com/shakfu/cui-py")


cui.App("Text", 460, 270).run(build)
