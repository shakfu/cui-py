import cui

actions = [
    cui.SelectionAction(cui.ICON_ARCHIVE, "Archive"),
    cui.SelectionAction(cui.ICON_TRASH_2, "Delete", cui.TONE_DANGER),
]
selected = cui.Ref([True, True, False])


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        count = sum(selected.value)
        action = ui.selection_bar("bulk", count, actions, selected=selected)
        if action >= 0:
            ui.toast(actions[action].label or "")


cui.App("Selection bar", 560, 130).run(build)
