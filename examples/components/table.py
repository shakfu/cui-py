import cui

files = [("notes.txt", 12), ("photo.jpg", 2048), ("song.mp3", 5120)]
columns = [
    cui.TableColumn("Name", cui.FILL, sortable=True),
    cui.TableColumn("Size", cui.px(100), cui.TEXT_END, sortable=True),
]
sort = cui.Ref(cui.TableSort(0, False))
selected = 0


def build(ui: cui.Context) -> None:
    global selected
    with ui.column(pad=20, gap=12):
        files.sort(key=lambda f: f[sort.value.column], reverse=sort.value.descending)
        with ui.table("files", columns, sort=sort, selectable=True) as t:
            if t:
                for i, (name, size) in enumerate(files):
                    if ui.table_row(i == selected):
                        selected = i
                    ui.table_cell_text(name)
                    ui.table_cell_text(f"{size} KB")


cui.App("Table", 520, 250).run(build)
