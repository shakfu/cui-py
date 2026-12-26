import cui

failed = True


def build(ui: cui.Context) -> None:
    global failed
    with ui.column(pad=20, gap=12):
        ui.alert(
            "Saved", description="Your changes are on disk.", tone=cui.TONE_SUCCESS
        )
        ui.alert("Low disk space", description="2 GB left.", tone=cui.TONE_WARNING)
        if failed:
            failed = ui.alert("Upload failed", tone=cui.TONE_DANGER, dismissible=True)


cui.App("Alert", 520, 270).run(build)
