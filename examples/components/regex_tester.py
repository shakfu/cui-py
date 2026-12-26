import cui

pattern = cui.TextBuffer(256, r"(\w+)@(\w+)\.com")
text = cui.TextBuffer(4000, "Write to ada@example.com\nor to grace@example.com.")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.regex_tester("regex", pattern, text)


cui.App("Regex tester", 600, 370).run(build)
