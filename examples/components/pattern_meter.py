import cui

parts = [
    cui.MeterPart("Photos", 64),
    cui.MeterPart("Apps", 31),
    cui.MeterPart("System", 18),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.pattern_meter("disk", parts, total=256, label="Storage", unit="GB")


cui.App("Pattern meter", 520, 170).run(build)
