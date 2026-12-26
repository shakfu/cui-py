import cui

total = 1280


def build(ui: cui.Context) -> None:
    global total
    with ui.column(pad=20, gap=12):
        ui.number_roll("total", f"${total:,}", size=36)
        if ui.button("Add 250"):
            total += 250


cui.App("Rolling numbers", 420, 130).run(build)
