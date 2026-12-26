import cui

tasks = ["Write", "Review", "Release"]
order = [0, 1, 2]


def build(ui: cui.Context) -> None:
    global order
    with ui.column(pad=20, gap=12):
        with ui.reorder("tasks", order) as r:
            for position in range(len(order)):
                with ui.reorder_item(position):
                    ui.list_item(tasks[order[position]])
        order = r.order


cui.App("Reorderable list", 420, 230).run(build)
