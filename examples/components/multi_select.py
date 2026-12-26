import cui

toppings = ["Cheese", "Olives", "Onion", "Basil"]
chosen = [True, False, False, True]


def build(ui: cui.Context) -> None:
    global chosen
    with ui.column(pad=20, gap=12):
        _, chosen = ui.multi_select("toppings", toppings, chosen, label="Toppings")


cui.App("Multi-select", 420, 130).run(build)
