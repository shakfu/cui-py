# click: 120, 56
import cui

fruits = ["Apple", "Banana", "Cherry", "Pear"]
fruit = 1


def build(ui: cui.Context) -> None:
    global fruit
    with ui.column(pad=20, gap=12):
        _, fruit = ui.select("fruit", fruits, fruit, label="Fruit", width=220)


cui.App("Select and combobox", 420, 260).run(build)
