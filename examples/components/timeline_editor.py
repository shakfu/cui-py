import cui

tracks = [
    cui.TimelineTrack(
        "Video",
        cui.ICON_VIDEO,
        clips=[
            cui.TimelineClip(0, 4, name="Intro"),
            cui.TimelineClip(4.5, 9, name="Talk"),
        ],
    ),
    cui.TimelineTrack(
        "Music", cui.ICON_MUSIC, clips=[cui.TimelineClip(1, 8, name="Theme")]
    ),
]
time = 2.5


def build(ui: cui.Context) -> None:
    global tracks, time
    with ui.column(pad=20, gap=12):
        _, tracks, time = ui.timeline_editor("edit", tracks, time, end=10, height=240)


cui.App("Timeline editor", 720, 300).run(build)
