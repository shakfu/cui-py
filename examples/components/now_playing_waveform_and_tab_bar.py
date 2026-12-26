import math

import cui

peaks = [abs(math.sin(i / 5) * math.cos(i / 13)) for i in range(120)]
song = cui.NowPlaying("Analog", "The Knobs", position=42, duration=187, playing=True)
tabs = [
    cui.TabBarItem(cui.ICON_HOUSE, "Home"),
    cui.TabBarItem(cui.ICON_SEARCH, "Search", 3),
]
progress, tab = 0.3, 0


def build(ui: cui.Context) -> None:
    global song, progress, tab
    with ui.column(pad=20, gap=12):
        action, song = ui.now_playing("song", song)
        if action & cui.PLAYER_NEXT:
            ui.toast("Next song")
        _, progress = ui.waveform("wave", peaks, progress)
        _, tab = ui.tab_bar("tabs", tabs, tab)


cui.App("Now playing, waveform and tab bar", 480, 330).run(build)
