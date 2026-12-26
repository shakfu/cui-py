# hover: 40, 30
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.link("@ada")
        with ui.hover_card("ada", width=260, delay=0.01) as card:
            if card:
                with ui.row(gap=12):
                    ui.avatar("Ada Lovelace")
                    with ui.column():
                        ui.label("Ada Lovelace")
                        ui.secondary("Wrote the first program")


cui.App("Hover card", 420, 170).run(build)
