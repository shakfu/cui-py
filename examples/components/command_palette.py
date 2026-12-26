import cui

commands = [
    cui.Command("New file", cui.ICON_FILE, "File", "Ctrl N"),
    cui.Command("Save", cui.ICON_SAVE, "File", "Ctrl S"),
    cui.Command("Dark theme", cui.ICON_MOON, "View"),
]
showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        if ui.button("Commands") or ui.shortcut(cui.MOD_PRIMARY, cui.KEY_K):
            showing = True
        chosen, showing = ui.command_palette(showing, commands)
        if chosen >= 0:
            ui.toast(f"Ran {commands[chosen].title}")


cui.App("Command palette", 640, 420).run(build)
