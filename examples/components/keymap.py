import cui

bindings = [
    cui.KeymapBinding(cui.KeyCombo(cui.MOD_PRIMARY, cui.KEY_S), "Save", 0),
    cui.KeymapBinding(cui.KeyCombo(cui.MOD_PRIMARY, cui.KEY_Z), "Undo", 1),
    cui.KeymapBinding(cui.KeyCombo(cui.MOD_PRIMARY, cui.KEY_C), "Copy", 1),
]
mods = cui.Ref(cui.MOD_PRIMARY)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.keymap("keys", bindings, categories=["File", "Edit"], mods=mods)


cui.App("Keymap", 860, 370).run(build)
