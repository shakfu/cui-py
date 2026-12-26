# Layout

Containers place their children in a direction, and children size themselves from their content. A child can also take free space.

## Rows, columns and grids

```python
import cui

def build(ui: cui.Context) -> None:
    with ui.column(pad=24, gap=16):
        with ui.row(gap=8):
            ui.button("One")
            ui.button("Two")
        with ui.box(dir=cui.GRID, columns=3, gap=12):
            for label in ("A", "B", "C", "D"):
                with ui.card(pad=12):
                    ui.text(label)
```

| Container | Places its children |
|---|---|
| `ui.column` | From top to bottom, each stretched to the full width |
| `ui.row` | From left to right, centered vertically |
| `ui.box(dir=cui.GRID)` | In `columns` equal columns, or as many of `min_column_width` as fit |
| `ui.box(dir=cui.STACK)` | On top of each other |

Containers nest to any depth. `pad` is the space inside, and `gap` the space between children. [`box`](../reference/context.md#box) lists the other options.

`ui.card` is a column with a surface and a border.

## Sizes

`width` and `height` take:

| Size | Meaning |
|---|---|
| `cui.FIT` | As large as the content. The default |
| `240` | 240 points |
| `cui.FILL` | The space that is left |
| `cui.grow(2)` | Two shares of the space that is left |
| `cui.pct(50)` | Half of the container |

A sidebar with a fixed width beside content that fills the rest:

```python
def build(ui: cui.Context) -> None:
    with ui.row(width=cui.FILL, height=cui.FILL, align=cui.ALIGN_STRETCH):
        with ui.column(width=200, pad=12, bg=cui.COLOR_SURFACE_MUTED):
            ui.nav_item("Inbox", icon=cui.ICON_INBOX, selected=True)
        with ui.column(width=cui.FILL, pad=24):
            ui.heading("Inbox", 3)
```

## Alignment

- `align` places children across the direction: `cui.ALIGN_START`, `ALIGN_CENTER`, `ALIGN_END` or `ALIGN_STRETCH`.

- `justify` places them along it: `cui.JUSTIFY_START`, `JUSTIFY_CENTER`, `JUSTIFY_END`, `JUSTIFY_BETWEEN` or `JUSTIFY_AROUND`.

- `ui.spacer()` pushes what follows to the end.

```python
def build(ui: cui.Context) -> None:
    with ui.row(width=cui.FILL, pad=12):
        ui.label("Title at the left")
        ui.spacer()
        ui.button("Button at the right")
```

To center one thing in a window, use a column with `width=cui.FILL, height=cui.FILL, align=cui.ALIGN_CENTER, justify=cui.JUSTIFY_CENTER`.

## Scrolling

`ui.scroll` takes the height that is left and scrolls its content. Give it an `id`:

```python
def build(ui: cui.Context) -> None:
    with ui.column(height=cui.FILL, pad=16):
        ui.label("Messages")
        with ui.scroll(id="messages", gap=8):
            for i in range(50):
                ui.text(f"Message {i}")
```

Set `horizontal=True` to scroll both ways. `ui.scroll_to("messages", 0)` jumps to the top.

A long list costs time for each row. With rows of one height, `ui.virtual_list` builds only those in view:

```python
def build(ui: cui.Context) -> None:
    with ui.virtual_list("rows", 100_000, 28, cui.FILL) as rows:
        for i in range(rows.first, rows.last):
            with ui.row(height=28):
                ui.text(f"Row {i}")
```

## Split panes

```python
ratio = 0.3

def build(ui: cui.Context) -> None:
    global ratio
    with ui.split("main", ratio, min_first=120, min_second=200) as s:
        ui.text("Left")
        ui.split_next()
        ui.text("Right")
    ratio = s.ratio
```

`vertical=True` puts one above the other. For panels the user can move, see [Docking](../components/navigation.md#docking).

## Narrow windows

- `wrap=True` on a row moves children that do not fit to a new line.

- `min_column_width` on a grid drops columns as the window shrinks.

- `ui.viewport_size()` gives the window's size, to choose another layout.
