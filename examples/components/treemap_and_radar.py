import cui

disk = [
    cui.VizItem("Photos", 64),
    cui.VizItem("Apps", 31),
    cui.VizItem("Music", 21),
    cui.VizItem("Mail", 8),
]
skills = [cui.Series("Ada", [9, 7, 6, 8, 5]), cui.Series("Grace", [6, 9, 8, 5, 7])]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=24):
            ui.treemap("disk", disk, width=340, height=280)
            ui.radar_chart(
                "skills", skills, ["Math", "Code", "Design", "Write", "Speak"], size=260
            )


cui.App("Treemap and radar", 720, 340).run(build)
