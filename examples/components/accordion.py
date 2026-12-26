import cui

shipping, returns = True, False


def build(ui: cui.Context) -> None:
    global shipping, returns
    with ui.column(pad=20, gap=12):
        with ui.accordion("Shipping", shipping) as a:
            if a:
                ui.text("Orders leave the warehouse within a day.")
        shipping = a.open
        with ui.accordion("Returns", returns) as a:
            if a:
                ui.text("Send it back within 30 days.")
        returns = a.open


cui.App("Accordion", 460, 200).run(build)
