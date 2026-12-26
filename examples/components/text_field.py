import cui

name = cui.TextBuffer(64, "Ada")
email = cui.TextBuffer(128, "ada.example.com")
query = cui.TextBuffer(64)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.input("name", name, label="Name", clearable=True)
        ui.input("email", email, label="Email", error="An address needs an @")
        if ui.search("query", query, placeholder="Search") & cui.SUBMITTED:
            ui.toast(f"Searching for {query.value}")


cui.App("Text field", 420, 240).run(build)
