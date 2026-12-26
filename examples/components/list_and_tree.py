import cui

opened = True
current = 0


def build(ui: cui.Context) -> None:
    global opened, current
    with ui.column(pad=20, gap=12):
        for i, name in enumerate(["Ada", "Grace"]):
            if ui.list_item(
                name, avatar=name, subtitle="Online", selected=i == current
            ):
                current = i
        with ui.tree("src", opened, icon=cui.ICON_FOLDER) as folder:
            if folder:
                with ui.tree("main.py", False, icon=cui.ICON_FILE, leaf=True):
                    pass
                with ui.tree("util.py", False, icon=cui.ICON_FILE, leaf=True):
                    pass
        opened = folder.open


cui.App("List and tree", 420, 330).run(build)
