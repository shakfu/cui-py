import cui

people = [cui.PresenceUser("Ada"), cui.PresenceUser("Grace", idle=True)]
stocks = [
    cui.TickerItem("ACME", "104.20", 1.8),
    cui.TickerItem("GLOBEX", "88.10", -0.6),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.presence("here", people, 4, 32)
        ui.counter("visits", 12874, size=32, group_thousands=True)
        ui.ticker("stocks", stocks)


cui.App("Presence, counter and ticker", 520, 200).run(build)
