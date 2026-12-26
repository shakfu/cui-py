import cui

password = cui.TextBuffer(64, "correct-horse-7")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.input("password", password, label="Password", password=True)
        ui.password_strength(password.value)


cui.App("Password strength", 380, 170).run(build)
