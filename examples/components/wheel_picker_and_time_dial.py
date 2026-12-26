import cui

sizes = ["XS", "S", "M", "L", "XL"]
size, hour, minute = 2, 10, 10


def build(ui: cui.Context) -> None:
    global size, hour, minute
    with ui.column(pad=20, gap=12):
        with ui.row(gap=32):
            _, size = ui.wheel_picker("size", sizes, size, width=100)
            _, hour, minute = ui.time_dial("time", hour, minute, 240)


cui.App("Wheel picker and time dial", 460, 350).run(build)
