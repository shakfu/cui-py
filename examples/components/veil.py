import cui

shown = False


def build(ui: cui.Context) -> None:
    global shown
    with ui.column(pad=20, gap=12):
        with ui.veil(
            "secret", shown, label="Sensitive", hint="Click to show", toggle=True
        ) as v:
            with ui.card(pad=24, height=140):
                ui.heading("The password is 1234", 4)
        shown = v.revealed


cui.App("Veil", 420, 220).run(build)
