import cui

showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        _, showing = ui.banner(
            "Version 2 is out", showing, action="Read more", dismissible=True
        )
        ui.countdown("sale", 93784)


cui.App("Banner and countdown", 620, 200).run(build)
