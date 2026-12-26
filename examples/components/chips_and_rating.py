import cui

fresh, sale, stars = True, False, 4


def build(ui: cui.Context) -> None:
    global fresh, sale, stars
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            _, fresh = ui.chip("New", fresh)
            _, sale = ui.chip("On sale", sale, icon=cui.ICON_TAG)
        _, stars = ui.rating("stars", stars, 5)


cui.App("Chips and rating", 420, 130).run(build)
