import cui

likes, liked = cui.Ref(3), cui.Ref(False)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        action = ui.comment(
            "c1", "Ada", "This is much faster.", time="2 h", likes=likes, liked=liked
        )
        ui.comment("c2", "Grace", "Agreed.", time="1 h", depth=1)
        if action & cui.COMMENT_REPLY:
            ui.toast("Reply to Ada")


cui.App("Comments", 520, 260).run(build)
