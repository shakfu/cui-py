from pathlib import Path

import cui

folder = cui.TextBuffer(1024, str(Path(__file__).resolve().parent))


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.file_browser(
            "files", folder, filter="*.py", no_places=True, height=330
        )
        if result.picked:
            ui.toast(result.picked)


cui.App("File browser and picker", 640, 380).run(build)
