import cui

opened = True
story = "A long text is cut after a few lines. " * 8


def build(ui: cui.Context) -> None:
    global opened
    with ui.column(pad=20, gap=12):
        ui.expandable_text("story", story, lines=2)
        with ui.expandable_card("Details", opened, icon=cui.ICON_INFO) as card:
            if card:
                ui.text("More about this item.")
        opened = card.open


cui.App("Expandable text and card", 460, 260).run(build)
