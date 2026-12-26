import math

import cui

levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(120)]
progress = cui.Ref(0.4)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.voice_wave("wave", levels, clip=True, progress=progress)


cui.App("Voice waveform", 480, 110).run(build)
