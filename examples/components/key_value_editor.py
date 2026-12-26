import cui

headers = [
    cui.KvPair("Accept", "application/json", True),
    cui.KvPair("Authorization", "Bearer 123", True, secret=True),
]


def build(ui: cui.Context) -> None:
    global headers
    with ui.column(pad=20, gap=12):
        _, headers = ui.kv_editor(
            "headers", headers, 16, key_placeholder="Header", value_placeholder="Value"
        )


cui.App("Key-value editor", 600, 160).run(build)
