import cui

remember, wifi, size = True, True, 1


def build(ui: cui.Context) -> None:
    global remember, wifi, size
    with ui.column(pad=20, gap=12):
        _, remember = ui.checkbox(
            "Remember me", remember, description="On this computer"
        )
        _, wifi = ui.switch("Wi-Fi", wifi)
        _, size = ui.radio_group("size", ["Small", "Medium", "Large"], size)


cui.App("Checkbox, switch and radio", 420, 230).run(build)
