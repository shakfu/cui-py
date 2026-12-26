import math

import cui

draft = cui.TextBuffer(4000)
levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(120)]
recording = True


def build(ui: cui.Context) -> None:
    global recording
    with ui.column(pad=20, gap=12):
        action = ui.chat_composer(
            "chat",
            draft,
            mic=True,
            recording=recording,
            levels=levels,
            record_seconds=6,
        )
        if action == cui.COMPOSER_RECORD:
            recording = True
        elif action in (cui.COMPOSER_VOICE, cui.COMPOSER_CANCEL):
            recording = False


cui.App("Voice recorder", 560, 160).run(build)
