import cui

tab, mode = 0, 1


def build(ui: cui.Context) -> None:
    global tab, mode
    with ui.column(pad=20, gap=12):
        _, tab = ui.tabs(
            "tabs", ["Overview", "Orders", "Settings"], tab, badges=["", "3", ""]
        )
        _, mode = ui.tabs("mode", ["Read", "Write"], mode, variant=cui.TABS_PILL)


cui.App("Tabs", 460, 150).run(build)
