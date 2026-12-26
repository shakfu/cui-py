import cui

cutoff, gain = 1200.0, -6.0


def build(ui: cui.Context) -> None:
    global cutoff, gain
    with ui.column(pad=20, gap=12):
        with ui.row(gap=32):
            _, cutoff = ui.knob(
                "cutoff",
                cutoff,
                20,
                20000,
                label="Cutoff",
                unit="Hz",
                format="%.0f",
                log_scale=True,
            )
            _, gain = ui.fader("gain", gain, -60, 6, label="Gain", unit="dB")
            ui.level_meter("level", [0.5, 0.4], scale=True)


cui.App("Knob, fader and level meter", 460, 260).run(build)
