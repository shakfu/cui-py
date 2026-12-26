import cui

flags = [
    cui.FeatureFlag(
        "new-search", "The new search page", [True, True, False], [100, 25, 0]
    ),
    cui.FeatureFlag("dark-mode", "A dark theme", [True, True, True], [100, 100, 100]),
]


def build(ui: cui.Context) -> None:
    global flags
    with ui.column(pad=20, gap=12):
        _, flags = ui.feature_flags("flags", flags, ["Dev", "Staging", "Production"])


cui.App("Feature flags", 720, 220).run(build)
