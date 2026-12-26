# Forms, tables and lists

## A form

```python
import cui

name = cui.TextBuffer(64)
email = cui.TextBuffer(128)
plan, seats, agree = 0, 1.0, False

def build(ui: cui.Context) -> None:
    global plan, seats, agree
    bad = bool(email.value) and "@" not in email.value
    with ui.column(pad=24, gap=16, max_width=420):
        ui.input("name", name, label="Name")
        ui.input("email", email, label="Email", error="Needs an @" if bad else None)
        _, plan = ui.radio_group("plan", ["Free", "Team"], plan)
        _, seats = ui.number("seats", seats, 1, 100, label="Seats", step=1)
        _, agree = ui.checkbox("I accept the terms", agree)
        ready = bool(name.value and email.value) and agree and not bad
        if ui.button("Sign up", variant=cui.BUTTON_PRIMARY, disabled=not ready):
            ui.toast("Welcome")

cui.App("Sign up", 460, 460).run(build)
```

- `label`, `hint` and `error` are options of the field.

- Check the values in the same frame. There is no form object.

- `with ui.disabled_scope(busy):` turns off everything inside it.

[Inputs](../components/inputs.md), [Selection](../components/selection.md) and [Pickers](../components/pickers.md) list the fields.

## A table

Call `table_row` for each row, then one cell per column. A click on a sortable header updates `sort`; you sort the rows:

```python
files = [("notes.txt", 12), ("photo.jpg", 2048), ("song.mp3", 5120)]
columns = [
    cui.TableColumn("Name", cui.FILL, sortable=True),
    cui.TableColumn("Size", cui.px(100), cui.TEXT_END, sortable=True),
]
order = cui.Ref(cui.TableSort(0, False))
selected = 0

def build(ui: cui.Context) -> None:
    global selected
    by = order.value
    files.sort(key=lambda f: f[by.column], reverse=by.descending)
    with ui.table("files", columns, sort=order, selectable=True) as t:
        if t:
            for i, (name, size) in enumerate(files):
                if ui.table_row(i == selected):
                    selected = i
                ui.table_cell_text(name)
                ui.table_cell_text(f"{size} KB")

cui.App("Files", 480, 260).run(build)
```

`ui.table_cell()` starts a cell for any component, such as a button or a badge.

## Many rows

`ui.data_grid` builds only the rows in view. Its scope has their range:

```python
grid = [cui.GridColumn("Id", 80), cui.GridColumn("Name", 200)]

def build(ui: cui.Context) -> None:
    with ui.data_grid("people", grid, 100_000, height=cui.FILL) as g:
        if g:
            for i in range(g.first, g.last):
                ui.data_grid_row(i)
                ui.data_grid_cell_text(str(i))
                ui.data_grid_cell_text(f"Person {i}")
```

## Lists

```python
people = ["Ada", "Grace", "Edsger"]
current = 0

def build(ui: cui.Context) -> None:
    global current
    with ui.scroll(id="people"):
        for i, person in enumerate(people):
            if ui.list_item(person, avatar=person, selected=i == current):
                current = i
```

For rows that hold fields or buttons, wrap each in [`ui.id_scope`](api.md#ids). [Data display](../components/data.md) has trees, tree tables and lists the user can reorder.
