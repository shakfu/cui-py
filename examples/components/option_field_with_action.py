import cui

formats = ["PNG", "JPEG", "WebP"]
chosen = 0


def build(ui: cui.Context) -> None:
    global chosen
    with ui.column(pad=20, gap=12):
        flags, chosen = ui.option_action("Save as", formats, chosen, cui.ICON_DOWNLOAD)
        if flags & cui.WELL_ACTION:
            ui.toast(f"Saved as {formats[chosen]}")


cui.App("Option field with action", 420, 120).run(build)
