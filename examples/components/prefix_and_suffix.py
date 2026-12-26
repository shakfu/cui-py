import cui

site = cui.TextBuffer(64, "example.com")
weight = cui.TextBuffer(16, "72")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.input("site", site, prefix="https://")
        ui.input("weight", weight, suffix="kg", width=140)


cui.App("Prefix and suffix", 380, 150).run(build)
