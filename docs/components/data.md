# Data display

## <a id="accordion"></a>Accordion

Sections that fold open and closed under their headers.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/accordion-dark.png"><img src="img/accordion-light.png" alt="Accordion" width="460"></picture>

```python
import cui

shipping, returns = True, False


def build(ui: cui.Context) -> None:
    global shipping, returns
    with ui.column(pad=20, gap=12):
        with ui.accordion("Shipping", shipping) as a:
            if a:
                ui.text("Orders leave the warehouse within a day.")
        shipping = a.open
        with ui.accordion("Returns", returns) as a:
            if a:
                ui.text("Send it back within 30 days.")
        returns = a.open


cui.App("Accordion", 460, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/accordion)

### <a id="accordion"></a>`accordion`

```python
ui.accordion(title: str, open: bool) -> AccordionScope
```

Accordion / disclosure. Content animates its height.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `open: bool`.

## <a id="code-block"></a>Code block

Read-only source code with syntax highlighting, optional line numbers and a copy button.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/code-block-dark.png"><img src="img/code-block-light.png" alt="Code block" width="520"></picture>

```python
import cui

source = """def greet(name: str) -> str:
    # say hello
    return f"Hello, {name}"
"""


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.code_block(
            "greet", source, lang="python", title="greet.py", line_numbers=True
        )


cui.App("Code block", 520, 210).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/code-block)

### <a id="code_block"></a>`code_block`

```python
ui.code_block(id: str, code: str, *, ...) -> None
```

Code block with syntax highlighting (lang: "c", "cpp", "js", "ts", "python", "rust", "go", "json", "shell", "sql", or "text" for none), line numbers, a title bar and a copy button. Long lines scroll sideways.

| Option | Type | Description |
|---|---|---|
| `lang` | `str` | "c", "cpp", "js", "ts", "python", "rust", "go", "json", "shell", "sql" or "text" (no colors); shown in the title bar |
| `title` | `str` | E.g. a file name |
| `line_numbers` | `bool` | A column of line numbers on the left |
| `highlight_from` | `int` | 1 based line range to emphasize |
| `highlight_to` | `int` | 1 based line range to emphasize |
| `max_height` | `float` | Scrolls beyond this, default none |
| `size` | `float` | Font size, default 13 |
| `no_header` | `bool` | No title bar, even with a lang |

## <a id="code-editor"></a>Code editor

An editable code field with syntax highlighting, for shader editors, script consoles and config files.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/code-editor-dark.png"><img src="img/code-editor-light.png" alt="Code editor" width="560"></picture>

```python
import cui

source = cui.TextBuffer(
    10_000, "import math\n\n\ndef area(r: float) -> float:\n    return math.pi * r**2\n"
)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.code_editor("source", source, lang="python", height=160)
        ui.muted(f"Line {result.line}, column {result.column}")


cui.App("Code editor", 560, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/code-editor)

### <a id="code_editor"></a>`code_editor`

```python
ui.code_editor(id: str, buf: TextBuffer, *, ...) -> CodeEditorResult
```

Edits source code, with line numbers and syntax colors.

Records: [`CodeEditorResult`](../reference/records.md#codeeditorresult), [`TextMark`](../reference/records.md#textmark)

| Option | Type | Description |
|---|---|---|
| `lang` | `str` | As `ui.code_block`: "c", "cpp", "js", "ts", "python", "rust", "go", "json", "shell", "sql"; "text" for none |
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default 320; negative fills the space |
| `size` | `float` | Font size, default 13 |
| `tab_size` | `int` | Columns per indentation level, default 4 |
| `use_tabs` | `bool` | Indent with tab characters instead of spaces |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `no_line_numbers` | `bool` | Hides the gutter of line numbers |
| `autofocus` | `bool` | Takes the keyboard focus when it first appears. |
| `placeholder` | `str` | Shown while the text is empty |
| `marks` | `Sequence[TextMark]` | Ranges to highlight (search results, regex matches), sorted by start |

### <a id="code_editor_goto"></a>`code_editor_goto`

```python
ui.code_editor_goto(id: str, line: int, column: int) -> None
```

On the editor's next frame: put the caret at a line and column (1 based), focus the editor and scroll there. Call from the same id scope.

### <a id="code_editor_select"></a>`code_editor_select`

```python
ui.code_editor_select(id: str, anchor: int, cursor: int) -> None
```

On the next frame: select bytes anchor..cursor, focus and scroll there.

### <a id="code_editor_find"></a>`code_editor_find`

```python
ui.code_editor_find(id: str, query: str) -> None
```

Opens the find bar with query and selects the next match (None closes).

## <a id="curve-editor"></a>Curve editor

Keyframes on a plot, for easing, animation timing and response curves.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/curve-editor-dark.png"><img src="img/curve-editor-light.png" alt="Curve editor" width="560"></picture>

```python
import cui

keys = [
    cui.CurveKey(0, 0, mode=cui.CURVE_SMOOTH),
    cui.CurveKey(0.4, 0.8, mode=cui.CURVE_SMOOTH),
    cui.CurveKey(1, 0.3, mode=cui.CURVE_SMOOTH),
]


def build(ui: cui.Context) -> None:
    global keys
    with ui.column(pad=20, gap=12):
        _, keys = ui.curve_editor("fade", keys, 16, x_max=1, y_max=1, height=260)


cui.App("Curve editor", 560, 350).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/curve-editor)

### <a id="curve_editor"></a>`curve_editor`

```python
ui.curve_editor(
    id: str,
    keys: Sequence[CurveKey],
    capacity: int,
    *,
    ...,
) -> tuple[CurveResult, list[CurveKey]]
```

Edits a curve by its keys and tangents.

Records: [`CurveKey`](../reference/records.md#curvekey), [`CurveResult`](../reference/records.md#curveresult)

| Option | Type | Description |
|---|---|---|
| `x_min` | `float` | Plotted range; both 0 = 0..1. Keys stay inside it |
| `x_max` | `float` | Plotted range; both 0 = 0..1. Keys stay inside it |
| `y_min` | `float` | Both 0 = 0..1; leave room above and below for overshoot |
| `y_max` | `float` | Both 0 = 0..1; leave room above and below for overshoot |
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Plot height, default 220 |
| `x_format` | `str` | Printf formats for labels and readouts, default from the grid step |
| `y_format` | `str` | Printf formats for labels and readouts, default from the grid step |
| `x_label` | `str` | Readout names, default "X" and "Y" (e.g. "Time", "Value") |
| `y_label` | `str` | Readout names, default "X" and "Y" (e.g. "Time", "Value") |
| `selected` | `Ref[int]` | The selected key or -1, kept by you; None keeps it in the editor |
| `snap` | `bool` | Drags always snap to the grid (otherwise hold Shift) |
| `show_playhead` | `bool` | A marker at x = playhead |
| `playhead` | `float` | X of the playhead marker, drawn when `show_playhead` is set |

## <a id="data-grid-and-filter-bar"></a>Data grid and filter bar

A grid for very large data with sticky headers, resizable and sortable columns and editable cells, and a bar of filters to go with it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/data-grid-and-filter-bar-dark.png"><img src="img/data-grid-and-filter-bar-light.png" alt="Data grid and filter bar" width="620"></picture>

```python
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
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/data-grid-and-filter-bar)

### <a id="data_grid"></a>`data_grid`

```python
ui.data_grid(
    id: str,
    columns: Sequence[GridColumn],
    row_count: int,
    *,
    ...,
) -> DataGridScope
```

Returns a visible range for the current row count, even after the grid shrinks.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `first: int`, `last: int`.

Records: [`GridColumn`](../reference/records.md#gridcolumn), [`TableSort`](../reference/records.md#tablesort)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `SizeLike` | Default fill |
| `row_height` | `float` | Default 40 |
| `selected` | `Ref[list[bool]]` | One bool per row; adds a checkbox column |
| `sort` | `Ref[TableSort]` | Optional; a click on a sortable header updates it and the header shows its arrow. Sort the rows yourself |
| `striped` | `bool` | Shades every other row. |
| `cursor` | `Ref[int]` | The keyboard row, optional; setting it scrolls that row into view |
| `hide_checkboxes` | `bool` | With selected: rows still select (click, Shift, Ctrl) but no checkbox column |
| `anchor` | `Ref[int]` | The row Shift ranges start from, optional (in and out like cursor) |

### <a id="data_grid_row"></a>`data_grid_row`

```python
ui.data_grid_row(row: int) -> bool
```

Starts row `index`. Call it for `first` up to `last` of the scope.

### <a id="data_grid_cell"></a>`data_grid_cell`

```python
ui.data_grid_cell() -> None
```

Starts the next cell of the row; build any component in it.

### <a id="data_grid_cell_text"></a>`data_grid_cell_text`

```python
ui.data_grid_cell_text(text: str) -> None
```

The next cell of the row, as text.

### <a id="data_grid_cell_edit"></a>`data_grid_cell_edit`

```python
ui.data_grid_cell_edit(buf: TextBuffer) -> bool
```

Editable text cell: double click (or Enter on the cursor row) to edit, Enter or clicking away commits, Esc reverts. True when committed.

### <a id="data_grid_edit"></a>`data_grid_edit`

```python
ui.data_grid_edit(buf: TextBuffer) -> bool
```

The same editable text, inside the current cell (after an avatar, say).

### <a id="tree_cell"></a>`tree_cell`

```python
ui.tree_cell(
    label: str,
    depth: int,
    has_children: bool,
    open: bool,
    icon: str,
) -> tuple[bool, bool]
```

Tree cell: indentation, a disclosure chevron and a label, for tree tables (use it in a table or grid cell). Returns true when open toggled.

Returns `(changed, open)`.

### <a id="filter_bar"></a>`filter_bar`

```python
ui.filter_bar(
    id: str,
    fields: Sequence[FilterField],
    selected: Sequence[int],
    search: TextBuffer,
) -> tuple[bool, list[int]]
```

A search field with one menu per field. `selected` holds a bit mask of the choices of each.

Records: [`FilterField`](../reference/records.md#filterfield)

## <a id="diff-viewer"></a>Diff viewer

Compares two versions of a text line by line.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/diff-viewer-dark.png"><img src="img/diff-viewer-light.png" alt="Diff viewer" width="640"></picture>

```python
import cui

before = "def area(r):\n    return 3.14 * r * r\n\nprint(area(2))\n"
after = "import math\n\ndef area(r):\n    return math.pi * r * r\n\nprint(area(2))\n"


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.diff_view(
            "change",
            before,
            after,
            language="python",
            old_title="a.py",
            new_title="b.py",
            height=210,
        )


cui.App("Diff viewer", 640, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/diff-viewer)

### <a id="diff_view"></a>`diff_view`

```python
ui.diff_view(id: str, old_text: str, new_text: str, *, ...) -> DiffResult
```

Shows what changed between two texts.

Records: [`DiffResult`](../reference/records.md#diffresult)

| Option | Type | Description |
|---|---|---|
| `mode` | `int` | One of `cui.DIFF_SPLIT` or `cui.DIFF_INLINE`. |
| `language` | `str` | Syntax colors, as `ui.code_block`: "c", "js", "python", ... |
| `old_title` | `str` | A header above the sides, e.g. file names, with the +/- summary |
| `new_title` | `str` | A header above the sides, e.g. file names, with the +/- summary |
| `current` | `Ref[int]` | The selected change, read and written (may be None); set it to scroll to a change |
| `context` | `int` | Unchanged lines kept beside each change, default 3 |
| `no_fold` | `bool` | Show every unchanged line |
| `ignore_eol` | `bool` | "\r\n" equals "\n", and a missing final newline does not count |
| `split_min_width` | `float` | Below this width split shows inline, default 560 |
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default: the rows, up to 420; negative fills the space |
| `size` | `float` | Font size, default 12 |

### <a id="diff_view_rows"></a>`diff_view_rows`

```python
ui.diff_view_rows(id: str, first: int, cap: int) -> tuple[int, list[DiffRow]]
```

Rows `first` onward of the diff the view last showed. The count is that of all rows.

Returns `(result, rows)`.

Records: [`DiffRow`](../reference/records.md#diffrow)

## <a id="file-browser-and-picker"></a>File browser and picker

A folder view with sorting and navigation, and the open and save dialogs built from it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/file-browser-and-picker-dark.png"><img src="img/file-browser-and-picker-light.png" alt="File browser and picker" width="640"></picture>

```python
from pathlib import Path

import cui

folder = cui.TextBuffer(1024, str(Path(__file__).resolve().parent))


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.file_browser(
            "files", folder, filter="*.py", no_places=True, height=330
        )
        if result.picked:
            ui.toast(result.picked)


cui.App("File browser and picker", 640, 380).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/file-browser-and-picker)

### <a id="file_browser"></a>`file_browser`

```python
ui.file_browser(id: str, path: TextBuffer, *, ...) -> FileBrowserResult
```

path: the folder shown, yours; the browser writes it as you move around.

Records: [`FileBrowserResult`](../reference/records.md#filebrowserresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill and 380 |
| `height` | `SizeLike` | Default fill and 380 |
| `filter` | `str` | Patterns that files must match, e.g. "\*.png;\*.jpg"; folders always show |
| `folders_only` | `bool` | Lists folders and leaves the files out |
| `hidden` | `bool` | Show hidden files |
| `no_places` | `bool` | The sidebar of places |
| `places` | `Sequence[str]` | Full paths for the scrollable sidebar, each shown by its last part |
| `max_entries` | `int` | Default 20,000 |

### <a id="file_picker"></a>`file_picker`

```python
ui.file_picker(id: str, open: bool, out: TextBuffer, *, ...) -> tuple[bool, bool]
```

True once, with the chosen path in out, when the dialog is confirmed; open turns false then, or on Cancel and Esc.

| Option | Type | Description |
|---|---|---|
| `title` | `str` | Default "Open", "Save" or "Choose a folder" |
| `save` | `bool` | A name field and Save |
| `folders` | `bool` | Choose a folder |
| `start` | `str` | The folder to start in, default the current directory |
| `name` | `str` | Save: the name to start with |
| `filter` | `str` | E.g. "\*.png;\*.jpg" |
| `filter_label` | `str` | E.g. "Images" |

## <a id="flame-graph"></a>Flame graph

A profiler timeline: time runs left to right and call depth top to bottom, so each span sits in the row of its depth, under its parent.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/flame-graph-dark.png"><img src="img/flame-graph-light.png" alt="Flame graph" width="640"></picture>

```python
import cui

spans = cui.flame_sort(
    [
        cui.FlameSpan("main", 0, 100),
        cui.FlameSpan("load", 2, 38, 1),
        cui.FlameSpan("parse", 10, 34, 2),
        cui.FlameSpan("draw", 40, 96, 1),
        cui.FlameSpan("text", 44, 70, 2),
        cui.FlameSpan("shadow", 72, 90, 2),
    ]
)
view = cui.FlameView(0, 100, 0)
selected = -1


def build(ui: cui.Context) -> None:
    global view, selected
    with ui.column(pad=20, gap=12):
        _, view, selected = ui.flame_graph("profile", spans, view, selected, height=200)


cui.App("Flame graph", 640, 250).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/flame-graph)

### <a id="flame_graph"></a>`flame_graph`

```python
ui.flame_graph(
    id: str,
    spans: Sequence[FlameSpan],
    view: FlameView,
    selected: int,
    *,
    ...,
) -> tuple[FlameResult, FlameView, int]
```

selected: index into spans, -1 for none (may be None).

Returns `(changed, view, selected)`.

Records: [`FlameResult`](../reference/records.md#flameresult), [`FlameSpan`](../reference/records.md#flamespan), [`FlameView`](../reference/records.md#flameview)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default: fits the rows (up to 360) |
| `row_height` | `float` | Default 20 |
| `min_range` | `float` | Deepest zoom in seconds, default 1e-8 |
| `colors` | `Sequence[ColorLike]` | Span colors, theme tokens or RGBA, read during the call; `None`: the six series colors |
| `clock_epoch` | `float` | Nonzero: span time 0 is this Unix time and the ruler reads the local clock, as the trace viewer's |
| `utc` | `bool` | With `clock_epoch`: the ruler reads UTC instead of local time |

### <a id="flame_span_rect"></a>`flame_span_rect`

```python
ui.flame_span_rect(flame: int, span: FlameSpan) -> Rect
```

Where a span was drawn in the latest frame, in points, or zero size out of view. `flame` is `last_id()` right after `flame_graph`.

Records: [`FlameSpan`](../reference/records.md#flamespan), [`Rect`](../reference/records.md#rect)

## <a id="gradient-editor"></a>Gradient editor

A color ramp with its stops underneath, over a checkerboard so transparent stops read as transparent.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/gradient-editor-dark.png"><img src="img/gradient-editor-light.png" alt="Gradient editor" width="460"></picture>

```python
import cui

stops = [
    cui.GradientStop(0, cui.rgb(0x264653)),
    cui.GradientStop(0.5, cui.rgb(0xE9C46A)),
    cui.GradientStop(1, cui.rgb(0xE76F51)),
]


def build(ui: cui.Context) -> None:
    global stops
    with ui.column(pad=20, gap=12):
        _, stops = ui.gradient_editor("sky", stops, 8)


cui.App("Gradient editor", 460, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/gradient-editor)

### <a id="gradient_editor"></a>`gradient_editor`

```python
ui.gradient_editor(
    id: str,
    stops: Sequence[GradientStop],
    capacity: int,
    *,
    ...,
) -> tuple[GradientResult, list[GradientStop]]
```

Edits the color stops of a gradient.

Records: [`GradientResult`](../reference/records.md#gradientresult), [`GradientStop`](../reference/records.md#gradientstop)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Ramp height, default 28 |
| `selected` | `Ref[int]` | The selected stop, kept by you; None keeps it in the editor |

## <a id="hex-viewer"></a>Hex viewer

The bytes of a file or of memory in hex and ASCII, for binary tools, emulators and debuggers.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/hex-viewer-dark.png"><img src="img/hex-viewer-light.png" alt="Hex viewer" width="640"></picture>

```python
import cui

data = bytes(range(48, 176))
selection = cui.HexSelection(4, 6, 9)


def build(ui: cui.Context) -> None:
    global selection
    with ui.column(pad=20, gap=12):
        _, selection = ui.hex_view("file", data, selection, height=200)


cui.App("Hex viewer", 640, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/hex-viewer)

### <a id="hex_view"></a>`hex_view`

```python
ui.hex_view(
    id: str,
    data: bytes,
    sel: HexSelection,
    *,
    ...,
) -> tuple[HexResult, HexSelection]
```

sel may be None: the view then keeps the selection itself.

Returns `(changed, sel)`.

Records: [`HexResult`](../reference/records.md#hexresult), [`HexSelection`](../reference/records.md#hexselection)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default: the rows, up to 320; negative fills the space |
| `base` | `int` | Address shown for byte 0 in the offset column |
| `bytes_per_row` | `int` | 8, 16 (default) or 32 |
| `no_ascii` | `bool` | Hide the ASCII column |
| `no_header` | `bool` | Hide the column header (00 01 .. 0F) |
| `size_` | `float` | Font size, default 12 |

### <a id="hex_view_goto"></a>`hex_view_goto`

```python
ui.hex_view_goto(id: str, offset: int) -> None
```

Go to offset: on the view's next frame its cursor moves to offset, that byte becomes the selection and it scrolls into view (to the middle when it was out of sight). Wire a "Go to" field to it; it is safe to call every frame.

## <a id="json-viewer"></a>JSON viewer

JSON shown as a tree that folds, with a color for each type of value.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/json-viewer-dark.png"><img src="img/json-viewer-light.png" alt="JSON viewer" width="480"></picture>

```python
import json

import cui

data = {
    "name": "cui-py",
    "version": [0, 4, 0],
    "tags": ["ui", "cython"],
    "stable": False,
}
text = json.dumps(data)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.json_view("package", text, expand_depth=2)
        if path := ui.json_view_selected_path("package"):
            ui.muted(path)


cui.App("JSON viewer", 480, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/json-viewer)

### <a id="json_view"></a>`json_view`

```python
ui.json_view(id: str, json: str, *, ...) -> bool
```

JSON viewer: a collapsible tree with typed colors and item counts. Returns false when the text is not valid JSON (and shows the error).

| Option | Type | Description |
|---|---|---|
| `expand_depth` | `int` | Levels of the tree that start open, default 2 |
| `max_height` | `float` | Points; taller content scrolls. 0 shows everything |
| `max_nodes` | `int` | The most values a document may hold before it shows as too large, default 4096 |
| `plain` | `bool` | No background, border or rounded corners: the tree sits on what you draw behind it |

### <a id="json_view_selected_path"></a>`json_view_selected_path`

```python
ui.json_view_selected_path(id: str) -> str | None
```

The node a click selected in the JSON viewer, None until one is. Its path is dotted keys with \[i\] for array items, \["..."\] for a key that isn't a plain name, and "" for the root: "items\[2\].name". Its value is a string's text without the quotes and with its escapes decoded, a number, true, false or null as written, or the JSON text of an object or array. Call them in the same id scope as `ui.json_view`. Before that call in a frame they answer the selection as of the last frame. The strings are the viewer's own and change with its next call.

### <a id="json_view_selected_value"></a>`json_view_selected_value`

```python
ui.json_view_selected_value(id: str) -> str | None
```

The value of the selected node as text, or None.

## <a id="list-and-tree"></a>List and tree

List rows with an avatar or an icon, a title and a detail line, and a tree of items that fold.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/list-and-tree-dark.png"><img src="img/list-and-tree-light.png" alt="List and tree" width="420"></picture>

```python
import cui

opened = True
current = 0


def build(ui: cui.Context) -> None:
    global opened, current
    with ui.column(pad=20, gap=12):
        for i, name in enumerate(["Ada", "Grace"]):
            if ui.list_item(
                name, avatar=name, subtitle="Online", selected=i == current
            ):
                current = i
        with ui.tree("src", opened, icon=cui.ICON_FOLDER) as folder:
            if folder:
                with ui.tree("main.py", False, icon=cui.ICON_FILE, leaf=True):
                    pass
                with ui.tree("util.py", False, icon=cui.ICON_FILE, leaf=True):
                    pass
        opened = folder.open


cui.App("List and tree", 420, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/list-and-tree)

### <a id="tree"></a>`tree`

```python
ui.tree(label: str, open: bool, *, ...) -> TreeScope
```

Tree view node.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `open: bool`.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `leaf` | `bool` | A node without children: no chevron, a file icon, and `*open` is left alone |
| `selected` | `bool` | Drawn with the active background and medium weight text |

### <a id="tree_clicked"></a>`tree_clicked`

```python
ui.tree_clicked() -> bool
```

True when the row of the tree node just begun was clicked.

### <a id="list_item"></a>`list_item`

```python
ui.list_item(title: str, *, ...) -> bool
```

List item: a selectable row with optional icon, subtitle and trailing text.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `subtitle` | `str` | Second line under the title, smaller; makes the row taller |
| `trailing` | `str` | Muted text at the right edge, e.g. a time or a count |
| `selected` | `bool` | Drawn with the active background |
| `avatar` | `str` | A name: shows that person's avatar (initials) in place of the icon |

## <a id="log-console"></a>Log console

A log view for many thousands of lines, with level filters, search, follow and copy.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/log-console-dark.png"><img src="img/log-console-light.png" alt="Log console" width="600"></picture>

```python
import cui

log = cui.LogBuffer()
log.append("Server started", cui.LOG_INFO, 0.0)
log.append("Cache is cold", cui.LOG_DEBUG, 0.4)
log.append("Disk almost full", cui.LOG_WARN, 2.1)
log.append("Connection lost", cui.LOG_ERROR, 3.7)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.log_view("log", log, timestamps=True, height=210)


cui.App("Log console", 600, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/log-console)

### <a id="log_view"></a>`log_view`

```python
ui.log_view(id: str, buf: LogBuffer, *, ...) -> None
```

Toolbar: level filters, a search field that filters and highlights, Follow (keeps the newest line in view; scrolling up turns it off, reaching the bottom turns it back on), Copy (selected lines, or all shown) and Clear. Click a line to select it, Shift+click for a range; with the list focused, arrows move, Shift+arrows extend, Ctrl+A selects all, Ctrl+C copies, Esc clears the selection, End follows again.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default 320; negative fills the space |
| `timestamps` | `bool` | Show each line's time as HH:MM:SS.mmm |
| `no_toolbar` | `bool` | Just the lines |
| `size` | `float` | Font size, default 12 |

## <a id="markdown-view"></a>Markdown view

Renders markdown text as native content: headings, lists, tables, code, task lists and links.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/markdown-view-dark.png"><img src="img/markdown-view-light.png" alt="Markdown view" width="520"></picture>

```python
import cui

text = """## Release notes

- **Faster** start
- A [website](https://github.com/shakfu/cui-py)
- [x] Tests
- [ ] Docs

| File | Size |
|---|---:|
| a.py | 12 |
"""


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.markdown("notes", text)
        if result.link:
            cui.open_url(result.link)


cui.App("Markdown view", 520, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/markdown-view)

### <a id="markdown"></a>`markdown`

```python
ui.markdown(id: str, text: str, *, ...) -> MarkdownResult
```

Markdown view: renders your markdown text (UTF-8) as native content, every frame, without keeping a copy.

Supported: ATX headings (# to ######) and setext headings (=== and --- under a line), paragraphs (single newlines are soft breaks; two trailing spaces, a trailing backslash or &lt;br&gt; break the line), \*\*bold\*\*, \*italic\* (and \_ forms), ~~strikethrough~~, `inline code`, \[links\](url) and !\[images\](url) (shown as links to the image), &lt;https://autolinks&gt;, bare https:// and www. links, backslash escapes, &amp;amp; &amp;lt; &amp;gt; &amp;quot; &amp;#39; &amp;nbsp;, bullet (- \* +) and ordered (1. or 1)) lists nested by indentation, task items (- \[ \] and - \[x\]), block quotes, fenced code blocks (``` or ~~~ with a language, drawn by `ui.code_block` with its highlighter), indented code, horizontal rules (--- \*\*\* \_\_\_) and pipe tables with an alignment row (drawn with `ui.table`, scrolling sideways when narrower than their columns). Everything else (HTML, reference links, footnotes, math) shows as plain text. Containers nest at most 12 deep; deeper content shows as text.

With .streaming set (text still arriving, as in an AI reply), an unclosed \*\*, \*, ~~, `, \[link\] or (url) at the very end renders as if it were closed, markers that may still grow are held back, and an unfinished table row or heading underline waits for its line, so appending text never flickers between styles. An unclosed code fence always runs to the end.

Links use the accent color with an underline that firms up on hover, show their URL as a tooltip, take Tab focus and activate with Enter. Text is not selectable (CUI text has no selection yet); code blocks have a copy button. Parsing allocates only from the frame arena (about 16 bytes a line and a few dozen per inline marker), so a long reply re-parses every frame.

Records: [`MarkdownResult`](../reference/records.md#markdownresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `fit_content` | `bool` | As wide as the content needs, up to the space there is (chat bubbles) |
| `length` | `int` | Bytes of text to show, default strlen (text then need not end in a NUL) |
| `size` | `float` | Body text size, default theme text\_body |
| `color` | `ColorLike` | Body text color, default foreground; links then take it too, underlined |
| `streaming` | `bool` | Text is still arriving |
| `compact` | `bool` | Smaller headings and tighter spacing, for chat bubbles |

## <a id="property-inspector"></a>Property inspector

A panel of named properties in folding groups, each edited with the control that fits its type.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/property-inspector-dark.png"><img src="img/property-inspector-light.png" alt="Property inspector" width="420"></picture>

```python
import cui

position = [0.0, 1.5, 0.0]
scale, visible, blend, opened = 1.0, True, 0, True
tint = cui.rgb(0x2A9D8F)


def build(ui: cui.Context) -> None:
    global position, scale, visible, blend, opened, tint
    with ui.column(pad=20, gap=12):
        with ui.inspector("object") as panel:
            if panel:
                _, opened = ui.inspector_group("Transform", opened)
                if opened:
                    _, position = ui.prop_vec("Position", position, step=0.1)
                    _, scale = ui.prop_float(
                        "Scale", scale, min=0.01, max=100, step=0.01
                    )
                _, visible = ui.prop_bool("Visible", visible)
                _, blend = ui.prop_enum("Blend", ["Normal", "Add", "Multiply"], blend)
                _, tint = ui.prop_color("Tint", tint)


cui.App("Property inspector", 420, 380).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/property-inspector)

### <a id="inspector"></a>`inspector`

```python
ui.inspector(id: str, *, ...) -> InspectorScope
```

Property inspector: labelled rows in folding groups, a label column on the left (drag the line between the columns to resize it) and an editor on the right. Every row returns true when its value changed. Groups end at the next group or at cui\_inspector\_end.

Number rows are scrub fields: drag the field or its label sideways (Shift for fine steps), click to type, arrows step. Rows can also be used outside an inspector.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `label_width` | `float` | Initial label column in points, default 38% of the width |

### <a id="inspector_group"></a>`inspector_group`

```python
ui.inspector_group(title: str, open: bool) -> tuple[bool, bool]
```

A folding group header. Build its rows only when this returns true (it stays true while the group animates closed). open may be None for a plain section that does not fold.

Returns `(changed, open)`.

### <a id="prop_float"></a>`prop_float`

```python
ui.prop_float(label: str, value: float, *, ...) -> tuple[bool, float]
```

An inspector row with a number to drag or type.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

### <a id="prop_int"></a>`prop_int`

```python
ui.prop_int(label: str, value: int, *, ...) -> tuple[bool, int]
```

An inspector row with a whole number to drag or type.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

### <a id="prop_text"></a>`prop_text`

```python
ui.prop_text(label: str, buf: TextBuffer, *, ...) -> bool
```

An inspector row with a text field. True when the text changed.

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

### <a id="prop_bool"></a>`prop_bool`

```python
ui.prop_bool(label: str, value: bool, *, ...) -> tuple[bool, bool]
```

An inspector row with a checkbox.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

### <a id="prop_enum"></a>`prop_enum`

```python
ui.prop_enum(label: str, items: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

An inspector row with a list of choices.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

### <a id="prop_color"></a>`prop_color`

```python
ui.prop_color(label: str, value: ColorLike, *, ...) -> tuple[bool, Color]
```

A swatch and hex value that opens the color picker.

Returns `(changed, value)`.

Records: [`Color`](../reference/records.md#color)

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

### <a id="prop_vec"></a>`prop_vec`

```python
ui.prop_vec(label: str, value: Sequence[float], *, ...) -> tuple[bool, list[float]]
```

Compact X, Y (Z, W) scrub fields side by side; value holds 2, 3 or 4 floats.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `min` | `float` | Number and vector rows; both 0 = unbounded |
| `max` | `float` | Number and vector rows; both 0 = unbounded |
| `step` | `float` | Drag and arrow step, default 1/100 of the range (0.1 unbounded) |
| `format` | `str` | Printf format, default from the step ("%.2f" for 0.01) |
| `suffix` | `str` | Unit after the value, e.g. "px" or "deg" |
| `placeholder` | `str` | Text rows |
| `tooltip` | `str` | Shown on the label |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checkbox` | `bool` | Bool rows: a checkbox instead of a switch |

## <a id="reorderable-list"></a>Reorderable list

A list whose rows the user drags into a new order.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/reorderable-list-dark.png"><img src="img/reorderable-list-light.png" alt="Reorderable list" width="420"></picture>

```python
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
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/reorderable-list)

### <a id="reorder"></a>`reorder`

```python
ui.reorder(id: str, order: Sequence[int]) -> ReorderScope
```

A list whose rows the user drags. `order` holds item indices in display order. Build each row in a `reorder_item`.

Use it in a `with` statement. Its attributes: `order: list[int]`, `result: bool | None`.

### <a id="reorder_item"></a>`reorder_item`

```python
ui.reorder_item(position: int) -> ReorderItemScope
```

One row of a `reorder` list.

Use it in a `with` statement.

## <a id="table"></a>Table

Rows and columns of your data, with sortable headers, selectable rows and any component in a cell.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/table-dark.png"><img src="img/table-light.png" alt="Table" width="520"></picture>

```python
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
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/table)

### <a id="table"></a>`table`

```python
ui.table(id: str, columns: Sequence[TableColumn], *, ...) -> TableScope
```

Rows and columns. Call `table_row` for each row, then one `table_cell_text` or `table_cell` per column.

Use it in a `with` statement. The scope is false when there is nothing to build.

Records: [`TableColumn`](../reference/records.md#tablecolumn), [`TableSort`](../reference/records.md#tablesort)

| Option | Type | Description |
|---|---|---|
| `sort` | `Ref[TableSort]` | Optional, updated when a sortable header is clicked |
| `height` | `SizeLike` | Scrolls when set |
| `striped` | `bool` | Shades every other row. |
| `compact` | `bool` | Rows at least 36 points tall instead of 44 |
| `selectable` | `bool` | Rows take keyboard focus and show the hand cursor (pass the chosen row's state to `ui.table_row`) |
| `plain` | `bool` | No surface, border or rounded corners: the table sits on what you draw behind it |

### <a id="table_row"></a>`table_row`

```python
ui.table_row(selected: bool) -> bool
```

Begin a row. Returns true when the row is clicked.

### <a id="table_reveal_row"></a>`table_reveal_row`

```python
ui.table_reveal_row(row: int) -> None
```

Inside a `ui.table` block: keeps row `row` (0 for the first `ui.table_row` call) in view with the least movement, as `ui.scroll_reveal` does, from the latest layout. Only a table with `height` scrolls; others, and a row not laid out yet, are left alone.

### <a id="table_group_row"></a>`table_group_row`

```python
ui.table_group_row(open: bool, *, ...) -> tuple[bool, bool]
```

Inside a `ui.table` block: a group header row whose cells follow, as after `ui.table_row`. It draws a chevron at the start of its first cell, before the cells you add (the group's name, its totals). A click, Enter or Space toggles open; Right opens and Left closes (the other way round right to left). It always takes keyboard focus, whatever `selectable` says, and is never drawn selected. It takes no row number, so `ui.table_reveal_row` counts only `ui.table_row` calls, and the stripes start again after it. Add the group's rows only while open is true, sorted as you like. Returns true on the frame open changes. The keys it acts on are taken: `ui.key_pressed` reports Left, Right, Enter and Space as not pressed after it, also when open was already as asked. Ctrl, Alt and Super chords neither fold it nor are taken.

Returns `(changed, open)`.

| Option | Type | Description |
|---|---|---|
| `disabled` | `bool` | Cannot be toggled or focused; the chevron is dimmed |

### <a id="table_cell"></a>`table_cell`

```python
ui.table_cell() -> None
```

Next cell; put any components inside, or use `ui.table_cell_text`.

### <a id="table_cell_text"></a>`table_cell_text`

```python
ui.table_cell_text(text: str) -> None
```

The next cell of the row, as text.

## <a id="terminal"></a>Terminal

Output over an input line, for build logs, a game console or a REPL.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/terminal-dark.png"><img src="img/terminal-light.png" alt="Terminal" width="560"></picture>

```python
import cui

output = cui.TerminalBuffer()
output.write("\x1b[32m164 passed\x1b[0m in 1.31s\n")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.terminal("console", output, height=210)
        if result.command is not None:
            output.write(f"ran {result.command}\n")


cui.App("Terminal", 560, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/terminal)

### <a id="terminal"></a>`terminal`

```python
ui.terminal(id: str, t: TerminalBuffer, *, ...) -> TerminalResult
```

Shows a `TerminalBuffer`, with an input line below it when asked.

Records: [`TerminalResult`](../reference/records.md#terminalresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default 320; negative fills the space |
| `size` | `float` | Font size, default 13 |
| `prompt` | `str` | Default "$ " |
| `no_input` | `bool` | Output only |

### <a id="pty"></a>`pty`

```python
ui.pty(id: str, p: Pty) -> None
```

Fills the space given with `p`'s terminal; sends it keys, text, pastes and mouse.

Takes keyboard focus on its first frame and when clicked. A paste that could run commands asks first.

## <a id="timeline-and-progress-ring"></a>Timeline and progress ring

A vertical list of events in order, and a ring that fills with a percentage.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/timeline-and-progress-ring-dark.png"><img src="img/timeline-and-progress-ring-light.png" alt="Timeline and progress ring" width="460"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.timeline_item("Order placed", time="09:12", icon=cui.ICON_CHECK)
        ui.timeline_item("Packed", time="11:40", description="In Berlin")
        ui.timeline_item("On its way", time="14:05", tone=cui.TONE_ACCENT, last=True)
        ui.progress_ring("Done", 0.66, 90)


cui.App("Timeline and progress ring", 460, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/timeline-and-progress-ring)

### <a id="timeline_item"></a>`timeline_item`

```python
ui.timeline_item(title: str, *, ...) -> None
```

Activity timeline item.

| Option | Type | Description |
|---|---|---|
| `time` | `str` | Muted text at the right of the title, e.g. "2h ago" |
| `description` | `str` | A second line of smaller text. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `last` | `bool` | The final item: no connector line below its dot and no space after it |

### <a id="progress_ring"></a>`progress_ring`

```python
ui.progress_ring(label: str, value: float, size: float) -> None
```

Circular progress with the value in the middle.

## <a id="timeline-editor"></a>Timeline editor

A dope sheet for animation, video and audio tools: tracks, a time ruler and keys you can move.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/timeline-editor-dark.png"><img src="img/timeline-editor-light.png" alt="Timeline editor" width="720"></picture>

```python
import cui

tracks = [
    cui.TimelineTrack(
        "Video",
        cui.ICON_VIDEO,
        clips=[
            cui.TimelineClip(0, 4, name="Intro"),
            cui.TimelineClip(4.5, 9, name="Talk"),
        ],
    ),
    cui.TimelineTrack(
        "Music", cui.ICON_MUSIC, clips=[cui.TimelineClip(1, 8, name="Theme")]
    ),
]
time = 2.5


def build(ui: cui.Context) -> None:
    global tracks, time
    with ui.column(pad=20, gap=12):
        _, tracks, time = ui.timeline_editor("edit", tracks, time, end=10, height=240)


cui.App("Timeline editor", 720, 300).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/timeline-editor)

### <a id="timeline_editor"></a>`timeline_editor`

```python
ui.timeline_editor(
    id: str,
    tracks: Sequence[TimelineTrack],
    time: float,
    *,
    ...,
) -> tuple[TimelineEditorResult, list[TimelineTrack], float]
```

time: the playhead in seconds (may be None).

Returns `(changed, tracks, time)`.

Records: [`TimelineEditorResult`](../reference/records.md#timelineeditorresult), [`TimelineTrack`](../reference/records.md#timelinetrack)

| Option | Type | Description |
|---|---|---|
| `start` | `float` | The sequence in seconds; both 0 = 0..10 |
| `end` | `float` | The sequence in seconds; both 0 = 0..10 |
| `fps` | `float` | Frames per second, default 30: snapping, stepping and frame labels |
| `ruler` | `int` | Cui\_timeline\_ruler |
| `width` | `SizeLike` | Default fill |
| `height` | `float` | Default: fits every track (up to 360) |
| `row_height` | `float` | Default 26 |
| `track_width` | `float` | Track list, default 184; narrower (then icons only) on a narrow editor |
| `toggles` | `bool` | Hide and lock buttons on every track |
| `free_drag` | `bool` | Drags and scrubbing do not snap to frames |

## <a id="tree-table-and-path-bar"></a>Tree table and path bar

A tree with columns, as in a file explorer or a debugger's variables, and a path bar for moving up through folders.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/tree-table-and-path-bar-dark.png"><img src="img/tree-table-and-path-bar-light.png" alt="Tree table and path bar" width="560"></picture>

```python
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
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/tree-table-and-path-bar)

### <a id="path_bar_menu"></a>`path_bar_menu`

```python
ui.path_bar_menu(id: str, segment: int) -> PathBarMenuScope
```

True while the menu of separator segment is showing: build menu items for the children of that segment, then call cui\_path\_bar\_menu\_end.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `segment: int`.

### <a id="tree_table"></a>`tree_table`

```python
ui.tree_table(
    id: str,
    columns: Sequence[GridColumn],
    nodes: Sequence[TreeNode],
    *,
    ...,
) -> TreeTableScope
```

A tree with columns. Call `tree_table_row` until it returns a negative index.

Use it in a `with` statement. Its attributes: `nodes: list[TreeNode]`, `result: TreeTableEvents | None`.

Records: [`GridColumn`](../reference/records.md#gridcolumn), [`TableSort`](../reference/records.md#tablesort), [`TreeNode`](../reference/records.md#treenode)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default fill |
| `height` | `SizeLike` | Default fill |
| `row_height` | `float` | Default 32 |
| `root` | `int` | The first top level node, default 0 |
| `sort` | `Ref[TableSort]` | Sortable headers set it; sort each level yourself (`cui.tree_sort`) |
| `cursor` | `Ref[int]` | The keyboard node, optional (in and out) |
| `guides` | `bool` | Quiet vertical lines for each indentation level |
| `draggable` | `bool` | Rows drag to move nodes; the drop arrives in TreeTableEvents |

### <a id="tree_table_menu"></a>`tree_table_menu`

```python
ui.tree_table_menu(id: str, node: int) -> TreeTableMenuScope
```

The context menu of table `id` (after cui\_tree\_table\_end): true while it is open, with the node it was opened for in node; fill it with `ui.menu_item` and friends, then call cui\_tree\_table\_menu\_end.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `node: int`.

### <a id="tree_table_row"></a>`tree_table_row`

```python
ui.tree_table_row() -> int
```

The next row in view: returns its node, or -1 when done. Then build its cells: `ui.tree_table_name` first, then `ui.data_grid_cell`(\_text).

### <a id="tree_table_name"></a>`tree_table_name`

```python
ui.tree_table_name(label: str, icon: str) -> None
```

The first cell: indentation, guides, the chevron, an icon and the name (cut short with a tooltip of the whole name when it does not fit).

### <a id="tree_table_depth"></a>`tree_table_depth`

```python
ui.tree_table_depth() -> int
```

The depth of the row just begun; 0 is the top level.

### <a id="path_bar"></a>`path_bar`

```python
ui.path_bar(id: str, segments: Sequence[str], *, ...) -> PathBarResult
```

Path bar: a breadcrumb for file and scene paths. Segments are clickable, the last one is the current place. Middle segments that do not fit collapse into a "..." menu. With .menus, the chevron after segment k opens a menu you fill with the children of segment k (`ui.path_bar_menu`). Click the empty part (or the current segment), or press Ctrl+L, to type a path: Enter submits it, Esc or clicking away cancels.

Records: [`PathBarResult`](../reference/records.md#pathbarresult)

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | Before the first segment |
| `text` | `str` | What editing starts with, default the segments joined by "/" |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `width` | `SizeLike` | Default fill |
| `menus` | `bool` | Separators open a menu of the next segment's siblings |
| `no_edit` | `bool` | No text mode |
