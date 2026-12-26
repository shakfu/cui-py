import math

import cui

levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(80)]
note = cui.VoiceNote(levels, position=4, duration=18)


def build(ui: cui.Context) -> None:
    global note
    with ui.column(pad=20, gap=12):
        action, note = ui.voice_note("note", note)
        if action & cui.PLAYER_TOGGLE:
            ui.toast("Playing" if note.playing else "Paused")


cui.App("Voice note", 460, 120).run(build)
