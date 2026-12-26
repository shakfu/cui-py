import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12, align=cui.ALIGN_STRETCH):
            ui.metric(
                "Revenue",
                "$48.2k",
                delta=12.5,
                spark=[3, 5, 4, 7, 6, 9],
                width=cui.FILL,
            )
            with ui.card(width=cui.FILL, pad=16, gap=8):
                ui.label("Any content")
                ui.secondary("A card is a column with a surface and a border.")


cui.App("Card and metric", 520, 210).run(build)
