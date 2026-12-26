import json

import cui

data = {
    "name": "cui-py",
    "version": [0, 4, 0],
    "tags": ["ui", "cython"],
    "stable": False,
}
text = json.dumps(data)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.json_view("package", text, expand_depth=2)
        if path := ui.json_view_selected_path("package"):
            ui.muted(path)


cui.App("JSON viewer", 480, 260).run(build)
