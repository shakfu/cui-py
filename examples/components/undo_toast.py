import cui

handle = 0
mails = ["Invoice", "Newsletter"]


def build(ui: cui.Context) -> None:
    global handle
    with ui.column(pad=20, gap=12):
        if not handle:
            handle = ui.toast(
                "Mail deleted", action="Undo", duration=8, show_timer=True
            )
        if ui.toast_action_clicked(handle):
            mails.append("Restored")
        for mail in mails:
            ui.list_item(mail, icon=cui.ICON_MAIL)


cui.App("Undo toast", 460, 230).run(build)
