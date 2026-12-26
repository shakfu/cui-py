import cui

amount = 1249.5


def build(ui: cui.Context) -> None:
    global amount
    with ui.column(pad=20, gap=12):
        _, amount = ui.money_input(
            "price", amount, label="Price", symbol="$", code="USD"
        )


cui.App("Money field", 360, 130).run(build)
