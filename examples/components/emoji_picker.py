# hover: 5, 5
import cui

picked = ""


def build(ui: cui.Context) -> None:
    global picked
    with ui.column(pad=20, gap=12):
        choice = ui.emoji_picker("emoji", height=330)
        if choice:
            picked = choice


cui.App("Emoji picker", 420, 400).run(build)
