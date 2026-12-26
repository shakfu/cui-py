import cui

slide = 0


def build(ui: cui.Context) -> None:
    global slide
    with ui.column(pad=20, gap=12):
        with ui.carousel("tips", 3, slide, height=180) as c:
            for i in range(3):
                with ui.carousel_slide(), ui.card(pad=24, height=cui.FILL):
                    ui.heading(f"Tip {i + 1}", 3)
                    ui.text("Drag, or use the arrows.")
        slide = c.index


cui.App("Carousel", 520, 260).run(build)
