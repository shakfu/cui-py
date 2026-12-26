import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.signature_pad("name", height=140, placeholder="Sign here")
        if ui.button("Clear", variant=cui.BUTTON_GHOST):
            ui.signature_clear("name")


cui.App("Signature pad", 420, 230).run(build)
