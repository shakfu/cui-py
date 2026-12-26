import cui

columns = [cui.GridColumn("Name", 280), cui.GridColumn("Size", 100, cui.TEXT_END)]
names = [("src", ""), ("main.py", "4 KB"), ("util.py", "2 KB"), ("README.md", "1 KB")]
nodes = [
    cui.TreeNode(-1, 1, 3, cui.TREE_OPEN),
    cui.TreeNode(0, -1, 2, 0),
    cui.TreeNode(0, -1, -1, 0),
    cui.TreeNode(-1, -1, -1, 0),
]


def build(ui: cui.Context) -> None:
    global nodes
    with ui.column(pad=20, gap=12):
        ui.path_bar("path", ["home", "ada", "project"])
        with ui.tree_table("files", columns, nodes, height=190) as t:
            while (node := ui.tree_table_row()) >= 0:
                name, size = names[node]
                ui.tree_table_name(name, cui.ICON_FILE if size else cui.ICON_FOLDER)
                ui.data_grid_cell_text(size)
        nodes = t.nodes


cui.App("Tree table and path bar", 560, 280).run(build)
