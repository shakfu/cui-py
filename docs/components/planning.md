# Planning

## <a id="board"></a>Board

Boxes placed freely on a canvas, holding anything, joined by lines from box to box: mind maps, concept maps and whiteboards. examples/mindmap.c is a whole mind map built on it: ideas with notes, lists, pictures and video links, a panel that edits what is selected, and a context menu.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/board-dark.png"><img src="img/board-light.png" alt="Board" width="640"></picture>

```python
import cui

view = cui.NodeView(0, 0, 1)
notes = {1: cui.Rect(40, 60, 170, 90), 2: cui.Rect(320, 150, 170, 90)}


def build(ui: cui.Context) -> None:
    global view
    with ui.board("notes", view, height=cui.FILL) as board:
        if board:
            for key, rect in notes.items():
                with ui.board_item(key, rect, tone=cui.TONE_WARNING) as item:
                    ui.text(f"Note {key}. Drag me.")
                notes[key] = item.rect
            ui.board_link(1, 1, 2, label="leads to")
    view = board.view


cui.App("Board", 640, 380).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/board)

### <a id="board"></a>`board`

```python
ui.board(id: str, view: NodeView, *, ...) -> BoardScope
```

A canvas of items the user moves and connects.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `view: NodeView`.

Records: [`NodeView`](../reference/records.md#nodeview)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default: fill the width, 480 tall |
| `height` | `SizeLike` | Default: fill the width, 480 tall |
| `min_zoom` | `float` | Default 0.1 .. 4 |
| `max_zoom` | `float` | Default 0.1 .. 4 |
| `snap` | `float` | Moved and resized items land on this grid step, in canvas points, when dropped; 0 off |
| `no_grid` | `bool` | Hides the grid lines. |
| `minimap` | `bool` | An overview in the bottom right corner; click or drag it to move there |
| `drag_selects` | `bool` | Dragging the empty canvas draws a marquee and Shift and drag pans |
| `read_only` | `bool` | Pan, zoom and select only: nothing moves, resizes, is deleted or joined |
| `no_connect` | `bool` | No handles on the items: lines are not made from the board |

### <a id="board_item"></a>`board_item`

```python
ui.board_item(item_id: int, rect: RectLike, *, ...) -> BoardItemScope
```

An item at rect in canvas points, moved and resized in place. A width of 0 is 160; a height of 0 follows the content. Returns true when the item is in view: build its content then and call cui\_board\_item\_end (the macro does both); otherwise it is only drawn as a box in the minimap and its lines still meet it.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `rect: Rect`.

| Option | Type | Description |
|---|---|---|
| `fill` | `ColorLike` | Background; unset: `tone`. Content keeps the theme's text colors, so pick a light fill in a light theme |
| `tone` | `int` | Background as a light tint of a tone of the theme when `fill` is unset; NEUTRAL: the surface |
| `border` | `ColorLike` | Unset: from the fill's tone |
| `border_width` | `float` | Default 1; negative for none |
| `radius` | `float` | Corner radius, default the theme's control radius; negative: a pill |
| `pad` | `float` | Space around the content, default 12 |
| `min_width` | `float` | Resizing stops here, default 64 x 32 |
| `min_height` | `float` | Resizing stops here, default 64 x 32 |
| `fixed_size` | `bool` | The edges do not resize it |
| `locked` | `bool` | Cannot be moved, resized or deleted; it can still be selected |

### <a id="board_menu"></a>`board_menu`

```python
ui.board_menu(id: str) -> BoardMenuScope
```

The context menu of board `id` (after cui\_board\_end): true while it is open, with what it is for in target; fill it with `ui.menu_item` and friends, then call cui\_board\_menu\_end. A board whose caller builds no menu opens none.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `target: BoardTarget`.

### <a id="board_selected"></a>`board_selected`

```python
ui.board_selected(item_id: int) -> bool
```

Inside a board: the item is selected.

### <a id="board_link"></a>`board_link`

```python
ui.board_link(link_id: int, from_item: int, to_item: int, *, ...) -> bool
```

A line between two items, drawn under them. Returns true while it is selected.

| Option | Type | Description |
|---|---|---|
| `path` | `int` | One of `cui.BOARD_CURVE`, `cui.BOARD_STRAIGHT` or `cui.BOARD_ELBOW`. |
| `dash` | `int` | One of `cui.BOARD_SOLID`, `cui.BOARD_DASHED` or `cui.BOARD_DOTTED`. |
| `start_cap` | `int` | At the `from` item; default none |
| `end_cap` | `int` | At the `to` item; default none |
| `label` | `str` | Text in a pill halfway along the line; `None` for none |
| `label_edit` | `TextBuffer` | An editable label instead: a click edits it in place, Enter or a click elsewhere keeps it, Esc puts it back; empty, it shows only while the line is selected |
| `width` | `float` | Points at 100%, default 1.5 |
| `color` | `ColorLike` | Unset: `tone` |
| `tone` | `int` | NEUTRAL: the strong border color |

### <a id="board_item_deleted"></a>`board_item_deleted`

```python
ui.board_item_deleted() -> tuple[bool, int]
```

What the user deleted, one id per call; call them right after `ui.board`. Delete is weighed against the frame it was pressed in (its items, their locks and its lines) and reported in the next one. Deleting an item also removes its lines.

Returns `(result, item_id)`.

### <a id="board_link_removed"></a>`board_link_removed`

```python
ui.board_link_removed() -> tuple[bool, int]
```

True once for each link the user deleted, with its id.

Returns `(result, link_id)`.

### <a id="board_label_changed"></a>`board_label_changed`

```python
ui.board_label_changed() -> tuple[bool, int]
```

A line whose `label_edit` was changed and kept, one per call, reported in the frame after; call it right after `ui.board`, like the events below.

Returns `(result, link_id)`.

### <a id="board_link_created"></a>`board_link_created`

```python
ui.board_link_created() -> tuple[bool, int, int]
```

A line pulled from an item's handle and dropped on another item: add it if you want it. The board does not report a second line between the same two items.

Returns `(result, from_item, to_item)`.

### <a id="board_link_dropped"></a>`board_link_dropped`

```python
ui.board_link_dropped() -> tuple[bool, int, float, float]
```

A line pulled from an item's handle and dropped on the empty canvas at (x, y), canvas points: the place for a new item joined to it.

Returns `(result, from_item, x, y)`.

### <a id="board_activated"></a>`board_activated`

```python
ui.board_activated() -> tuple[bool, int, float, float]
```

An item double-clicked or given Enter, with (x, y) the canvas point clicked (its centre for Enter), reported in the frame after; item\_id -1 for a double click on the empty canvas: the place for a new item.

Returns `(result, item_id, x, y)`.

## <a id="gantt-chart"></a>Gantt chart

A task list on the left and a timeline that scrolls sideways, with months, day numbers and shaded weekends.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/gantt-chart-dark.png"><img src="img/gantt-chart-light.png" alt="Gantt chart" width="760"></picture>

```python
import datetime

import cui

start = datetime.date(2026, 3, 2)
tasks = [
    cui.GanttTask("Design", "Ada", 0, 5, 1.0, depends_on=-1),
    cui.GanttTask("Build", "Grace", 5, 14, 0.4, depends_on=0),
    cui.GanttTask("Release", None, 15, 15, milestone=True, depends_on=1),
]


def build(ui: cui.Context) -> None:
    global tasks
    with ui.column(pad=20, gap=12):
        _, tasks = ui.gantt("plan", tasks, start, 21, height=210)


cui.App("Gantt chart", 760, 270).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/gantt-chart)

### <a id="gantt"></a>`gantt`

```python
ui.gantt(
    id: str,
    tasks: Sequence[GanttTask],
    origin: DateLike,
    days: int,
    *,
    ...,
) -> tuple[int, list[GanttTask]]
```

Returns the activated task index or -1. Read-only tasks still activate. A drag ends when the task list shrinks, the chart is disabled or `read_only` changes; moving the bar again takes a new press.

Returns `(changed, tasks)`.

Records: [`GanttTask`](../reference/records.md#gantttask)

| Option | Type | Description |
|---|---|---|
| `day_width` | `float` | Points per day, default 30 |
| `row_height` | `float` | Points per task row, default 40 |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `today` | `int` | Day to mark as today, counted from `origin`, with an accent line and a "Today" chip; 0 marks none |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `plain` | `bool` | No surface, border or rounded corners: the chart sits on what you draw behind it |

## <a id="kanban-board"></a>Kanban board

Columns of cards the user drags between stages.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/kanban-board-dark.png"><img src="img/kanban-board-light.png" alt="Kanban board" width="940"></picture>

```python
import cui

columns = {"To do": ["Write docs", "Fix bug"], "Doing": ["Review"], "Done": ["Plan"]}
names = list(columns)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.kanban("work"):
            for name in names:
                cards = columns[name]
                with ui.kanban_column(name, len(cards)):
                    for card in cards:
                        with ui.kanban_card(hash(card) & 0xFFFF):
                            ui.text(card)


cui.App("Kanban board", 940, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/kanban-board)

### <a id="kanban"></a>`kanban`

```python
ui.kanban(id: str) -> KanbanScope
```

Columns of cards the user drags between stages.

Use it in a `with` statement. Its attributes: `move: KanbanMove`, `result: bool | None`.

### <a id="kanban_card"></a>`kanban_card`

```python
ui.kanban_card(card_id: int) -> KanbanCardScope
```

One card of a `kanban_column`; build its content inside.

Use it in a `with` statement. The scope is false when there is nothing to build.

### <a id="kanban_column"></a>`kanban_column`

```python
ui.kanban_column(title: str, card_count: int, *, ...) -> KanbanColumnScope
```

One stage of a `kanban` board, with its title and number of cards.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `dot` | `ColorLike` | A small dot of this color before the title; unset for none |
| `limit` | `int` | Work in progress limit: the count reads "3 / 5" and turns red above it; 0 for none |
| `width` | `float` | Width in points; 0 uses the component's own. |

## <a id="month-calendar"></a>Month calendar

A month grid with the events of each day, for schedules and planners.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/month-calendar-dark.png"><img src="img/month-calendar-light.png" alt="Month calendar" width="760"></picture>

```python
import datetime

import cui

month: datetime.date | None = datetime.date(2026, 3, 1)
events = [
    cui.MonthEvent(
        "Trip", datetime.date(2026, 3, 10), datetime.date(2026, 3, 13), all_day=True
    ),
    cui.MonthEvent(
        "Dentist",
        datetime.date(2026, 3, 18),
        datetime.date(2026, 3, 18),
        9.5,
        tone=cui.TONE_DANGER,
    ),
]


def build(ui: cui.Context) -> None:
    global month
    with ui.column(pad=20, gap=12):
        _, month = ui.month_calendar("calendar", month, events)


cui.App("Month calendar", 760, 680).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/month-calendar)

### <a id="month_calendar"></a>`month_calendar`

```python
ui.month_calendar(
    id: str,
    month: DateLike,
    events: Sequence[MonthEvent],
    *,
    ...,
) -> tuple[MonthResult, datetime.date | None]
```

A month grid with the events of each day, for schedules and planners.

Returns `(changed, month)`.

Records: [`MonthEvent`](../reference/records.md#monthevent), [`MonthResult`](../reference/records.md#monthresult)

| Option | Type | Description |
|---|---|---|
| `selected` | `Ref[datetime.date \| None]` | The selected day: yours to read and set |
| `first_weekday` | `int` | 0 Monday (default) .. 6 Sunday |
| `cell_height` | `float` | Default 104, 44 on a phone |
| `month_names` | `Sequence[str]` | 12 names for another language, January first |
| `day_names` | `Sequence[str]` | 7 short names, Monday first |
| `hour12` | `bool` | 9:30a rather than 9:30 |
| `today` | `DateLike` | Overrides the system date when set (another time zone, tests) |

## <a id="node-editor"></a>Node editor

A canvas of nodes joined by curved links, for shader graphs, audio patching or visual scripting.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/node-editor-dark.png"><img src="img/node-editor-light.png" alt="Node editor" width="680"></picture>

```python
import cui

view = cui.NodeView(0, 0, 1)
links = {1: (11, 21)}


def build(ui: cui.Context) -> None:
    global view
    with ui.node_editor("graph", view, height=cui.FILL) as editor:
        if editor:
            with ui.node(1, 60, 80, "Image", icon=cui.ICON_IMAGE):
                ui.node_output(11, "Color")
            with ui.node(2, 360, 120, "Blur"):
                ui.node_input(21, "Input")
                ui.node_output(22, "Output")
            for key, (start, end) in links.items():
                ui.node_link(key, start, end)
            created, start, end = ui.node_link_created()
            if created:
                links[max(links, default=0) + 1] = (start, end)
    view = editor.view


cui.App("Node editor", 680, 340).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/node-editor)

### <a id="node"></a>`node`

```python
ui.node(node_id: int, x: float, y: float, title: str, *, ...) -> NodeScope
```

A node at a canvas position. The scope's `x` and `y` follow a drag.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `x: float`, `y: float`.

| Option | Type | Description |
|---|---|---|
| `width` | `float` | Width in points; 0 uses the component's own. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |

### <a id="node_content"></a>`node_content`

```python
ui.node_content() -> NodeContentScope
```

A row for ordinary components. They are laid out at 100% and scaled with the view, so their text is sharpest at 100% zoom and below.

Use it in a `with` statement.

### <a id="node_editor"></a>`node_editor`

```python
ui.node_editor(id: str, view: NodeView, *, ...) -> NodeEditorScope
```

A canvas of nodes whose pins the user connects.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `view: NodeView`.

Records: [`NodeView`](../reference/records.md#nodeview)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default: fill the width, 440 tall |
| `height` | `SizeLike` | Default: fill the width, 440 tall |
| `min_zoom` | `float` | Default 0.25 .. 2 |
| `max_zoom` | `float` | Default 0.25 .. 2 |
| `no_grid` | `bool` | Hides the grid lines. |
| `minimap` | `bool` | An overview of the graph in the bottom right corner; click it to move there |
| `plain` | `bool` | No background or border: the canvas sits on what you draw behind it |

### <a id="node_input"></a>`node_input`

```python
ui.node_input(pin_id: int, label: str, *, ...) -> bool
```

A row with a pin on the left (input) or right (output). type picks the pin color from the series palette and limits links to pins of the same type (0 connects to anything). Returns true when the pin has a link.

| Option | Type | Description |
|---|---|---|
| `type` | `int` | 0 links to any pin; another number links only to pins of that type and picks their color |

### <a id="node_output"></a>`node_output`

```python
ui.node_output(pin_id: int, label: str, *, ...) -> bool
```

A row with a pin on the left (input) or right (output). type picks the pin color from the series palette and limits links to pins of the same type (0 connects to anything). Returns true when the pin has a link.

| Option | Type | Description |
|---|---|---|
| `type` | `int` | 0 links to any pin; another number links only to pins of that type and picks their color |

### <a id="node_link"></a>`node_link`

```python
ui.node_link(link_id: int, from_pin: int, to_pin: int) -> bool
```

A link from an output pin to an input pin. Returns true while it is selected.

### <a id="node_link_created"></a>`node_link_created`

```python
ui.node_link_created() -> tuple[bool, int, int]
```

What the user did this frame, one event per call; call them after `ui.node_editor` (and up to the end of the frame).

Returns `(result, from_pin, to_pin)`.

### <a id="node_link_removed"></a>`node_link_removed`

```python
ui.node_link_removed() -> tuple[bool, int]
```

True once for each link the user deleted, with its id.

Returns `(result, link_id)`.

### <a id="node_deleted"></a>`node_deleted`

```python
ui.node_deleted() -> tuple[bool, int]
```

True once for each node the user deleted, with its id.

Returns `(result, node_id)`.

## <a id="week-calendar"></a>Week calendar

A week of timed events on a day grid, which can be moved and resized by dragging.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/week-calendar-dark.png"><img src="img/week-calendar-light.png" alt="Week calendar" width="760"></picture>

```python
import datetime

import cui

monday = datetime.date(2026, 3, 9)
events = [
    cui.CalEvent("Stand-up", "Room 2", 0, 9, 9.5),
    cui.CalEvent("Review", None, 2, 10, 12, cui.TONE_SUCCESS),
]


def build(ui: cui.Context) -> None:
    global events
    with ui.column(pad=20, gap=12):
        _, events = ui.week_calendar(
            "week", monday, events, start_hour=8, end_hour=16, height=400
        )


cui.App("Week calendar", 760, 460).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/week-calendar)

### <a id="week_calendar"></a>`week_calendar`

```python
ui.week_calendar(
    id: str,
    week_start: DateLike,
    events: Sequence[CalEvent],
    *,
    ...,
) -> tuple[int, list[CalEvent]]
```

Returns the activated event index or -1. Read-only events still activate. Pointer activation requires staying within the drag threshold through release. A drag ends when the event list shrinks, the calendar is disabled or `read_only` changes; moving the event again takes a new press.

Returns `(changed, events)`.

Records: [`CalEvent`](../reference/records.md#calevent)

| Option | Type | Description |
|---|---|---|
| `start_hour` | `float` | First hour shown, default 7; set together with `end_hour` |
| `end_hour` | `float` | Last hour shown, default 21; used only when it is greater than `start_hour` |
| `hour_height` | `float` | Points per hour, default 52 |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `plain` | `bool` | No surface, border or rounded corners: the grid sits on what you draw behind it |
