import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.shimmer_text("Thinking about it", size=18)
        ui.typewriter("type", "Typed one letter at a time.", speed=1000)
        ui.text_reveal("reveal", "Words appear one after another.")
        with ui.row(gap=6):
            ui.text("Made for")
            ui.word_rotate("words", ["tools", "games", "editors"], 2)


cui.App("Text effects", 480, 220).run(build)
