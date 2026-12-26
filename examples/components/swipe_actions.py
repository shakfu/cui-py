import cui

left = [cui.SwipeAction(cui.ICON_CHECK, "Done", cui.TONE_SUCCESS)]
right = [cui.SwipeAction(cui.ICON_TRASH_2, "Delete", cui.TONE_DANGER)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.swipe_item("mail", left, right) as item:
            ui.list_item(
                "Drag this row sideways", subtitle="Or scroll it", icon=cui.ICON_MAIL
            )
        if item.result is not None and item.result >= 0:
            ui.toast(f"Action {item.result}")


cui.App("Swipe actions", 420, 110).run(build)
