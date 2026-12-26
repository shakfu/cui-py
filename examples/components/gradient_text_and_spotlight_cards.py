import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.gradient_text("Built with cui-py", size=32)
        with ui.spotlight("card", width=cui.FILL, pad=20, gap=8):
            ui.heading("Move the pointer here", 4)
            ui.secondary("A light follows it.")


cui.App("Gradient text and spotlight cards", 480, 230).run(build)
