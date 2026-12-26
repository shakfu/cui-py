import cui

page = 3


def build(ui: cui.Context) -> None:
    global page
    with ui.column(pad=20, gap=12):
        ui.breadcrumb(["Home", "Projects", "cui-py"])
        _, page = ui.pagination("pages", page, 12)
        ui.stepper(["Cart", "Address", "Payment"], 1)


cui.App("Breadcrumb, pagination and stepper", 520, 190).run(build)
