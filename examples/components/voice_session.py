import math

import cui

levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(120)]
owners = [cui.VOICE_YOU if i < 60 else cui.VOICE_REPLY for i in range(120)]
muted = cui.Ref(False)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.voice_orb("orb", cui.VOICE_SPEAKING, 0.6, size=100)
        ui.voice_session(
            "call",
            cui.VOICE_SPEAKING,
            levels,
            owners=owners,
            transcript="The build finished ",
            upcoming="two minutes ago.",
            speaker=cui.VOICE_REPLY,
            muted=muted,
        )


cui.App("Voice session", 560, 380).run(build)
