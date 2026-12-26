import cui

columns = [
    cui.GridColumn("Id", 80),
    cui.GridColumn("Name", 200, sortable=True),
    cui.GridColumn("Orders", 120, cui.TEXT_END),
]
fields = [cui.FilterField("Status", cui.ICON_FILTER, ["Active", "Closed"])]
chosen = [0]
query = cui.TextBuffer(64)
picked = cui.Ref([False] * 10_000)


def build(ui: cui.Context) -> None:
    global chosen
    with ui.column(pad=20, gap=12):
        _, chosen = ui.filter_bar("filters", fields, chosen, query)
        with ui.data_grid(
            "people", columns, 10_000, height=230, selected=picked
        ) as grid:
            if grid:
                for i in range(grid.first, grid.last):
                    ui.data_grid_row(i)
                    ui.data_grid_cell_text(str(i))
                    ui.data_grid_cell_text(f"Person {i}")
                    ui.data_grid_cell_text(str(i * 7 % 90))


cui.App("Data grid and filter bar", 620, 340).run(build)
