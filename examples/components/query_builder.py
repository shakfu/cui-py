import cui

fields = [
    cui.QueryField("Name", cui.QUERY_TEXT),
    cui.QueryField("Age", cui.QUERY_NUMBER),
    cui.QueryField("Plan", cui.QUERY_CHOICE, ["Free", "Pro"]),
]
rules = [
    cui.QueryNode(0, True),
    cui.QueryNode(1, field=1, op=0, value="30"),
    cui.QueryNode(1, field=2, op=0, value="Pro"),
]


def build(ui: cui.Context) -> None:
    global rules
    with ui.column(pad=20, gap=12):
        _, rules = ui.query_builder("query", fields, rules, 32)


cui.App("Query builder", 640, 200).run(build)
