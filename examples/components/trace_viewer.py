import cui

tracks = [cui.TraceTrack("Main thread"), cui.TraceTrack("Worker")]
spans = [
    cui.TraceSpan("frame", 0.000, 0.016, 0, 0, 0),
    cui.TraceSpan("layout", 0.001, 0.006, 0, 1, 1),
    cui.TraceSpan("draw", 0.007, 0.015, 0, 1, 2),
    cui.TraceSpan("decode image", 0.003, 0.012, 1, 0, 3),
]
view = cui.TraceView()
selected = -1


def build(ui: cui.Context) -> None:
    global tracks, view, selected
    with ui.column(pad=20, gap=12):
        _, tracks, view, selected = ui.trace_view(
            "trace", tracks, spans, view, selected, height=230
        )


cui.App("Trace viewer", 720, 280).run(build)
