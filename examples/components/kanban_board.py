import cui

columns = {"To do": ["Write docs", "Fix bug"], "Doing": ["Review"], "Done": ["Plan"]}
names = list(columns)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.kanban("work"):
            for name in names:
                cards = columns[name]
                with ui.kanban_column(name, len(cards)):
                    for card in cards:
                        with ui.kanban_card(hash(card) & 0xFFFF):
                            ui.text(card)


cui.App("Kanban board", 940, 200).run(build)
