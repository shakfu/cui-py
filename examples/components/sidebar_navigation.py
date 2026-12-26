import cui

pages = [
    ("Inbox", cui.ICON_INBOX),
    ("Sent", cui.ICON_SEND),
    ("Archive", cui.ICON_ARCHIVE),
]
page = "Inbox"


def build(ui: cui.Context) -> None:
    global page
    with ui.column(pad=20, gap=12):
        ui.nav_section("Mail")
        for name, icon in pages:
            if ui.nav_item(name, icon=icon, selected=name == page):
                page = name


cui.App("Sidebar navigation", 260, 230).run(build)
