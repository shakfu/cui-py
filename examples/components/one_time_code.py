import cui

code = cui.TextBuffer(7, "482")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.otp_input("code", code, 6):
            ui.toast(f"Entered {code.value}")


cui.App("One time code", 360, 100).run(build)
