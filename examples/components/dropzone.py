import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        dropped = ui.dropzone("files", title="Drop images here", accept="png;jpg")
        for i in range(dropped):
            ui.toast(ui.dropped_file(i) or "")


cui.App("Dropzone", 460, 220).run(build)
