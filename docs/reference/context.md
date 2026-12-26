# Context

`Context` is the `ui` argument of every build function. The methods that draw a component are under [Components](../components/index.md).

```python
cui.Context(
    width: float = 800,
    height: float = 600,
    scale: float = 1.0,
    *,
    theme: int = 0,
    accent: int = 0,
    reduced_motion: bool = False,
    default_fonts: bool = True,
)
```

A CUI context.

Built directly, it has no window: it renders with the software renderer, and input comes from the `input_*` methods. `App.ui` is a context owned by a window.

## Frame and window

### <a id="set_viewport"></a>`set_viewport`

```python
ui.set_viewport(width: float, height: float, scale: float) -> None
```

Size of the drawable area in logical points, and the scale to pixels (2.0 on a typical retina display).

### <a id="viewport_size"></a>`viewport_size`

```python
ui.viewport_size() -> Vec2
```

The drawable size in points. Branch on it to change a layout.

Records: [`Vec2`](../reference/records.md#vec2)

### <a id="dpi_scale"></a>`dpi_scale`

```python
ui.dpi_scale() -> float
```

Pixels per point: 2.0 on a typical Retina display.

### <a id="needs_redraw"></a>`needs_redraw`

```python
ui.needs_redraw() -> bool
```

True while something animates or input is still settling. Event driven apps can sleep until the next input event when this is false.

### <a id="next_wakeup"></a>`next_wakeup`

```python
ui.next_wakeup() -> float
```

Seconds until CUI wants a frame (for caret blink, tooltips, toasts). Negative means "only on input".

### <a id="request_redraw"></a>`request_redraw`

```python
ui.request_redraw() -> None
```

Asks for another frame after this one, without waiting for input.

### <a id="request_wakeup"></a>`request_wakeup`

```python
ui.request_wakeup(seconds: float) -> None
```

Asks for a frame within this many seconds even with no input, for things that change on a timer (a clock, polling, a countdown). Call it each frame while it is needed; an idle app then sleeps until the soonest one instead of redrawing continuously.

### <a id="time"></a>`time`

```python
ui.time() -> float
```

Seconds since the context was made, as the frames counted them.

### <a id="delta_time"></a>`delta_time`

```python
ui.delta_time() -> float
```

Seconds since the last frame.

### <a id="frame_count"></a>`frame_count`

```python
ui.frame_count() -> int
```

Frames built since the context was made.

### <a id="request_component_focus"></a>`request_component_focus`

```python
ui.request_component_focus(id: int) -> None
```

Request focus for a submitted canvas with component\_input enabled. The last request wins at end\_frame and expires there. An absent, disabled, or nonparticipating target leaves the current focus unchanged. Removal revokes participating focus; built-in forward-focus behavior is unchanged.

### <a id="in_frame"></a>`in_frame`

```python
ui.in_frame: bool
```

True between `begin_frame` and `end_frame`.

### <a id="begin_frame"></a>`begin_frame`

```python
ui.begin_frame(dt: float = ...) -> None
```

dt is the elapsed time since the previous frame in seconds. Timers use the full interval (up to an hour). Animation steps are capped after idle.

### <a id="end_frame"></a>`end_frame`

```python
ui.end_frame() -> None
```

Lays out and paints the frame. Re-raises an error from a paint callback.

### <a id="frame"></a>`frame`

```python
ui.frame(dt: float = ...) -> Any
```

`with ctx.frame(): ...` builds one frame.

### <a id="close"></a>`close`

```python
ui.close() -> None
```

Frees the context. Later calls raise RuntimeError.

## Layout

### <a id="box"></a>`box`

```python
ui.box(*, ...) -> BoxScope
```

A container. `dir` sets how it places its children: `COLUMN`, `ROW`, `STACK` or `GRID`.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `id` | `str` | Identity for scroll state etc. (defaults to an automatic id) |
| `dir` | `int` | `cui.COLUMN` (default), `cui.ROW`, `cui.STACK`, `cui.GRID` |
| `width` | `SizeLike` | Default: fit content (columns stretch children horizontally) |
| `height` | `SizeLike` | Default: fit content (columns stretch children horizontally) |
| `min_width` | `float` | Smallest width, in points. |
| `max_width` | `float` | Largest width, in points. |
| `min_height` | `float` | Smallest height, in points. |
| `max_height` | `float` | Largest height, in points. |
| `pad` | `float` | Padding inside, in points. |
| `pad_x` | `float` | Left and right padding, instead of `pad`. |
| `pad_y` | `float` | Top and bottom padding, instead of `pad`. |
| `pad_top` | `float` | Padding on the top, instead of `pad_x` or `pad_y`. |
| `pad_right` | `float` | Padding on the right, instead of `pad_x` or `pad_y`. |
| `pad_bottom` | `float` | Padding on the bottom, instead of `pad_x` or `pad_y`. |
| `pad_left` | `float` | Padding on the left, instead of `pad_x` or `pad_y`. |
| `gap` | `float` | Space between children (and between wrapped lines) |
| `columns` | `int` | `cui.GRID`: column count (with min\_column\_width: the most columns) |
| `min_column_width` | `float` | `cui.GRID`: as many columns as fit at this width, at least one |
| `wrap` | `bool` | `cui.ROW`: children that do not fit move to a new line |
| `align` | `int` | Cross axis alignment of children |
| `justify` | `int` | Main axis distribution |
| `bg` | `ColorLike` | Background |
| `border_color` | `ColorLike` | Defaults to `cui.COLOR_BORDER` when border &gt; 0 |
| `border` | `float` | Border width |
| `radius` | `float` | Corner radius; use radius\_tl.. for single corners |
| `radius_tl` | `float` | Radius of the top left corner, instead of `radius`. |
| `radius_tr` | `float` | Radius of the top right corner, instead of `radius`. |
| `radius_br` | `float` | Radius of the bottom right corner, instead of `radius`. |
| `radius_bl` | `float` | Radius of the bottom left corner, instead of `radius`. |
| `elevation` | `int` | One of `cui.ELEVATION_NONE`, `cui.ELEVATION_RESTING`, `cui.ELEVATION_RAISED` or `cui.ELEVATION_FLOATING`. |
| `scroll_x` | `bool` | Make the box a scroll area (clips content) |
| `scroll_y` | `bool` | Make the box a scroll area (clips content) |
| `clip` | `bool` | Clip children to the box |
| `opacity` | `float` | 0 means 1 (fully opaque) |
| `direction` | `int` | Inherited by default; mirrors horizontal layout and padding |

### <a id="column"></a>`column`

```python
ui.column(*, ...) -> ColumnScope
```

A container that places its children from top to bottom.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `id` | `str` | Identity for scroll state etc. (defaults to an automatic id) |
| `dir` | `int` | `cui.COLUMN` (default), `cui.ROW`, `cui.STACK`, `cui.GRID` |
| `width` | `SizeLike` | Default: fit content (columns stretch children horizontally) |
| `height` | `SizeLike` | Default: fit content (columns stretch children horizontally) |
| `min_width` | `float` | Smallest width, in points. |
| `max_width` | `float` | Largest width, in points. |
| `min_height` | `float` | Smallest height, in points. |
| `max_height` | `float` | Largest height, in points. |
| `pad` | `float` | Padding inside, in points. |
| `pad_x` | `float` | Left and right padding, instead of `pad`. |
| `pad_y` | `float` | Top and bottom padding, instead of `pad`. |
| `pad_top` | `float` | Padding on the top, instead of `pad_x` or `pad_y`. |
| `pad_right` | `float` | Padding on the right, instead of `pad_x` or `pad_y`. |
| `pad_bottom` | `float` | Padding on the bottom, instead of `pad_x` or `pad_y`. |
| `pad_left` | `float` | Padding on the left, instead of `pad_x` or `pad_y`. |
| `gap` | `float` | Space between children (and between wrapped lines) |
| `columns` | `int` | `cui.GRID`: column count (with min\_column\_width: the most columns) |
| `min_column_width` | `float` | `cui.GRID`: as many columns as fit at this width, at least one |
| `wrap` | `bool` | `cui.ROW`: children that do not fit move to a new line |
| `align` | `int` | Cross axis alignment of children |
| `justify` | `int` | Main axis distribution |
| `bg` | `ColorLike` | Background |
| `border_color` | `ColorLike` | Defaults to `cui.COLOR_BORDER` when border &gt; 0 |
| `border` | `float` | Border width |
| `radius` | `float` | Corner radius; use radius\_tl.. for single corners |
| `radius_tl` | `float` | Radius of the top left corner, instead of `radius`. |
| `radius_tr` | `float` | Radius of the top right corner, instead of `radius`. |
| `radius_br` | `float` | Radius of the bottom right corner, instead of `radius`. |
| `radius_bl` | `float` | Radius of the bottom left corner, instead of `radius`. |
| `elevation` | `int` | One of `cui.ELEVATION_NONE`, `cui.ELEVATION_RESTING`, `cui.ELEVATION_RAISED` or `cui.ELEVATION_FLOATING`. |
| `scroll_x` | `bool` | Make the box a scroll area (clips content) |
| `scroll_y` | `bool` | Make the box a scroll area (clips content) |
| `clip` | `bool` | Clip children to the box |
| `opacity` | `float` | 0 means 1 (fully opaque) |
| `direction` | `int` | Inherited by default; mirrors horizontal layout and padding |

### <a id="row"></a>`row`

```python
ui.row(*, ...) -> RowScope
```

A container that places its children from left to right.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `id` | `str` | Identity for scroll state etc. (defaults to an automatic id) |
| `dir` | `int` | `cui.COLUMN` (default), `cui.ROW`, `cui.STACK`, `cui.GRID` |
| `width` | `SizeLike` | Default: fit content (columns stretch children horizontally) |
| `height` | `SizeLike` | Default: fit content (columns stretch children horizontally) |
| `min_width` | `float` | Smallest width, in points. |
| `max_width` | `float` | Largest width, in points. |
| `min_height` | `float` | Smallest height, in points. |
| `max_height` | `float` | Largest height, in points. |
| `pad` | `float` | Padding inside, in points. |
| `pad_x` | `float` | Left and right padding, instead of `pad`. |
| `pad_y` | `float` | Top and bottom padding, instead of `pad`. |
| `pad_top` | `float` | Padding on the top, instead of `pad_x` or `pad_y`. |
| `pad_right` | `float` | Padding on the right, instead of `pad_x` or `pad_y`. |
| `pad_bottom` | `float` | Padding on the bottom, instead of `pad_x` or `pad_y`. |
| `pad_left` | `float` | Padding on the left, instead of `pad_x` or `pad_y`. |
| `gap` | `float` | Space between children (and between wrapped lines) |
| `columns` | `int` | `cui.GRID`: column count (with min\_column\_width: the most columns) |
| `min_column_width` | `float` | `cui.GRID`: as many columns as fit at this width, at least one |
| `wrap` | `bool` | `cui.ROW`: children that do not fit move to a new line |
| `align` | `int` | Cross axis alignment of children |
| `justify` | `int` | Main axis distribution |
| `bg` | `ColorLike` | Background |
| `border_color` | `ColorLike` | Defaults to `cui.COLOR_BORDER` when border &gt; 0 |
| `border` | `float` | Border width |
| `radius` | `float` | Corner radius; use radius\_tl.. for single corners |
| `radius_tl` | `float` | Radius of the top left corner, instead of `radius`. |
| `radius_tr` | `float` | Radius of the top right corner, instead of `radius`. |
| `radius_br` | `float` | Radius of the bottom right corner, instead of `radius`. |
| `radius_bl` | `float` | Radius of the bottom left corner, instead of `radius`. |
| `elevation` | `int` | One of `cui.ELEVATION_NONE`, `cui.ELEVATION_RESTING`, `cui.ELEVATION_RAISED` or `cui.ELEVATION_FLOATING`. |
| `scroll_x` | `bool` | Make the box a scroll area (clips content) |
| `scroll_y` | `bool` | Make the box a scroll area (clips content) |
| `clip` | `bool` | Clip children to the box |
| `opacity` | `float` | 0 means 1 (fully opaque) |
| `direction` | `int` | Inherited by default; mirrors horizontal layout and padding |

### <a id="scroll"></a>`scroll`

```python
ui.scroll(*, ...) -> ScrollScope
```

Scroll area with smooth scrolling and overlay scrollbars.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `id` | `str` |  |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `horizontal` | `bool` | Also scroll horizontally |
| `pad` | `float` | Padding inside, in points. |
| `gap` | `float` | Space between the items, in points. |
| `fade_edges` | `bool` | Content fades out at an edge with more to scroll |
| `fade_color` | `ColorLike` | What it fades into (default: the nearest opaque box around it) |

### <a id="split"></a>`split`

```python
ui.split(id: str, ratio: float, *, ...) -> SplitScope
```

Resizable split view: two panes with a draggable divider. `ratio` is the size of the first pane in 0..1. Call `ui.split_next` between the panes.

Use it in a `with` statement. Its attributes: `ratio: float`.

| Option | Type | Description |
|---|---|---|
| `vertical` | `bool` |  |
| `min_first` | `float` |  |
| `min_second` | `float` |  |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

### <a id="virtual_list"></a>`virtual_list`

```python
ui.virtual_list(
    id: str,
    count: int,
    row_height: float,
    height: SizeLike,
) -> VirtualListScope
```

Virtual list: only the visible rows are built, so lists with a million rows stay fast. Fills first/last with the visible range for this row count.

Use it in a `with` statement. Its attributes: `first: int`, `last: int`.

### <a id="spacer"></a>`spacer`

```python
ui.spacer() -> None
```

Empty space that grows, and pushes what follows to the end.

### <a id="gap"></a>`gap`

```python
ui.gap(size: float) -> None
```

Fixed empty space of `size` points.

### <a id="separator"></a>`separator`

```python
ui.separator() -> None
```

A thin line: horizontal in a column, vertical in a row.

### <a id="scroll_to"></a>`scroll_to`

```python
ui.scroll_to(scroll_id: str, y: float) -> None
```

Scrolls the area named `scroll_id` to `y` points from its top.

### <a id="scroll_reveal"></a>`scroll_reveal`

```python
ui.scroll_reveal(scroll_id: str, row: int) -> None
```

Scrolls the area the least that shows `row` (any id from `ui.box`, `ui.last_id` or `ui.make_id`), comparing both rectangles from the latest layout: nothing when the row is wholly in view or either rectangle is not known yet, else just enough to show its clipped edge; a row taller than the view gets its top at the top. For keyboard selection in a list.

### <a id="split_next"></a>`split_next`

```python
ui.split_next() -> None
```

Starts the second pane of a `split`.

## Identity and focus

### <a id="click_on_press_scope"></a>`click_on_press_scope`

```python
ui.click_on_press_scope(enabled: bool) -> ClickOnPressScopeScope
```

Override click-on-press for the following widgets until the matching cui\_pop\_click\_on\_press (or use `ui.click_on_press_scope`). Overrides work in both directions (true inside false, or false inside true). Up to 32 overrides fit; further pushes keep the current mode and still require matching pops.

Use it in a `with` statement.

### <a id="disabled_scope"></a>`disabled_scope`

```python
ui.disabled_scope(disabled: bool) -> DisabledScopeScope
```

Disable the following widgets until the matching cui\_pop\_disabled (or use `ui.disabled_scope`); inside a disabled scope everything is disabled. Up to 32 scopes nest; a push past that keeps the state around it and still needs its pop.

Use it in a `with` statement.

### <a id="focus_scope"></a>`focus_scope`

```python
ui.focus_scope(id: int, active: bool) -> FocusScopeScope
```

Restrict Tab / Shift+Tab navigation to widgets built inside the active scope (for example, the focused pane in a multi-pane workspace). An inactive scope and its descendants remain clickable but outside the Tab order. With no active scope, Tab visits unscoped controls. An open modal takes precedence.

Use it in a `with` statement.

### <a id="id_scope"></a>`id_scope`

```python
ui.id_scope(str: str) -> IdScopeScope
```

Make the ids that follow, until the matching cui\_pop\_id, from this scope (or use `ui.id_scope`). Up to 64 scopes nest; ids under a push past that are made as in the 64th, and its pop still matches it.

Use it in a `with` statement.

### <a id="make_id"></a>`make_id`

```python
ui.make_id(str: str) -> int
```

The id CUI gives `str` in the current id scope.

### <a id="push_id_int"></a>`push_id_int`

```python
ui.push_id_int(value: int) -> None
```

Makes the ids that follow depend on `value`, to the end of the frame. In a loop use `id_scope(str(i))`, which ends with its block.

### <a id="last_id"></a>`last_id`

```python
ui.last_id() -> int
```

The id and rectangle of the most recent component (for tooltips, popovers).

### <a id="last_rect"></a>`last_rect`

```python
ui.last_rect() -> Rect
```

Where the component built just before was in the last layout.

Records: [`Rect`](../reference/records.md#rect)

### <a id="get_rect"></a>`get_rect`

```python
ui.get_rect(id: int) -> Rect
```

Rectangle of any component or box id from the latest layout.

Records: [`Rect`](../reference/records.md#rect)

### <a id="last_hovered"></a>`last_hovered`

```python
ui.last_hovered() -> bool
```

True while the pointer is over the component built just before.

### <a id="is_disabled"></a>`is_disabled`

```python
ui.is_disabled() -> bool
```

True inside `disabled_scope(True)`.

### <a id="set_click_on_press"></a>`set_click_on_press`

```python
ui.set_click_on_press(enabled: bool) -> None
```

Trigger click actions on left mouse press instead of release (default: false). Persists across frames. Drag-capable controls (sliders, swipe rows, scrub numbers, canvases) still wait for release so dragging and clicking stay distinct.

### <a id="is_click_on_press"></a>`is_click_on_press`

```python
ui.is_click_on_press() -> bool
```

Whether click actions currently trigger on left mouse press (top of the click-on-press scope stack, or the global setting if no scope is active).

### <a id="component_has_input"></a>`component_has_input`

```python
ui.component_has_input(id: int) -> bool
```

Test eligibility from a completed submission: call after end\_frame or before submitting components in the next frame. Includes window, modal and popup exclusion. Unsubmitted host visibility/disabled changes remain host-owned.

### <a id="focused_id"></a>`focused_id`

```python
ui.focused_id() -> int
```

Current owner, including built-ins. Ownership alone does not imply eligibility.

### <a id="focus_id"></a>`focus_id`

```python
ui.focus_id(id: int) -> None
```

Request keyboard focus for any focusable control by id (takes effect when that control is next built; pass 0 to clear focus).

### <a id="window_focused"></a>`window_focused`

```python
ui.window_focused() -> bool
```

True while the window has the keyboard focus.

### <a id="focus_visible"></a>`focus_visible`

```python
ui.focus_visible(id: int) -> bool
```

Whether `id` has keyboard focus with its ring showing; for a painter.

## Keyboard and pointer

### <a id="input_repeated"></a>`input_repeated`

```python
ui.input_repeated() -> bool
```

Valid inside route: whether this key-down repeats a physical held key.

### <a id="key_action_down"></a>`key_action_down`

```python
ui.key_action_down(key: int) -> bool
```

Held state eligible for default actions. `ui.key_down` remains physical state.

### <a id="touch_count"></a>`touch_count`

```python
ui.touch_count() -> int
```

Touches this frame: count, per-finger state and position; finger -1 reads the first active touch (the one that landed earliest), and on the frame the last finger lifts, that finger. A finger that lifted this frame keeps its last position in `ui.touch_pos` for that frame, so a tap can be placed.

### <a id="touch_down"></a>`touch_down`

```python
ui.touch_down(finger: int) -> bool
```

True while the finger is on the screen.

### <a id="touch_pressed"></a>`touch_pressed`

```python
ui.touch_pressed(finger: int) -> bool
```

True in the frame the finger goes down.

### <a id="touch_released"></a>`touch_released`

```python
ui.touch_released(finger: int) -> bool
```

True in the frame the finger goes up.

### <a id="touch_pos"></a>`touch_pos`

```python
ui.touch_pos(finger: int) -> Vec2
```

The finger's position, in points.

Records: [`Vec2`](../reference/records.md#vec2)

### <a id="set_cursor"></a>`set_cursor`

```python
ui.set_cursor(cursor: int) -> None
```

Request a cursor during component submission or painting. The last request wins. At end of frame the platform hook receives it; the next frame starts with `cui.CURSOR_ARROW`.

### <a id="get_cursor"></a>`get_cursor`

```python
ui.get_cursor() -> int
```

The `CURSOR_*` shape the last frame asked for.

### <a id="key_pressed"></a>`key_pressed`

```python
ui.key_pressed(key: int) -> bool
```

pressed this frame (with repeat)

### <a id="key_down"></a>`key_down`

```python
ui.key_down(key: int) -> bool
```

True while the key is down.

### <a id="shortcut"></a>`shortcut`

```python
ui.shortcut(mods: int, key: int) -> bool
```

True in the frame `key` goes down with exactly the `MOD_*` flags in `mods`.

### <a id="key_mods"></a>`key_mods`

```python
ui.key_mods() -> int
```

The `MOD_*` flags held now.

### <a id="mouse_pos"></a>`mouse_pos`

```python
ui.mouse_pos() -> Vec2
```

The pointer's position, in points.

Records: [`Vec2`](../reference/records.md#vec2)

### <a id="mouse_down"></a>`mouse_down`

```python
ui.mouse_down(b: int) -> bool
```

True while a `MOUSE_*` button is down.

### <a id="mouse_clicked"></a>`mouse_clicked`

```python
ui.mouse_clicked(b: int) -> bool
```

True in the frame a `MOUSE_*` button goes down.

### <a id="wants_keyboard"></a>`wants_keyboard`

```python
ui.wants_keyboard() -> bool
```

True when a text field has keyboard focus (so the app should not treat typing as shortcuts). Safe to call at any point in a frame, including before the focused text field is built.

### <a id="wants_mouse"></a>`wants_mouse`

```python
ui.wants_mouse() -> bool
```

True while the pointer is over a component or drags one.

### <a id="wheel_region"></a>`wheel_region`

```python
ui.wheel_region(id: int, rect: RectLike) -> None
```

Marks the part of a canvas that takes the wheel, for a canvas that zooms, pans or scrolls what it draws the way the built-in charts, graphs and timelines do. Call it from the paint callback; over the rectangle the wheel stops there instead of scrolling an enclosing scroll area or the page. Give it an id of its own, not the canvas's: the region keeps scroll state under that id. A canvas in a disabled scope marks nothing, so the wheel scrolls the page there. Like every hit area, the region is the one painted on the previous frame.

### <a id="wheel_take"></a>`wheel_take`

```python
ui.wheel_take(id: int, delta: Vec2Like) -> tuple[bool, Vec2]
```

Returns the wheel aimed at a `ui.wheel_region` id this frame, in lines with +y up as `ui.input_scroll` gives it, and consumes it, so call it once per frame. Returns false and leaves delta alone when no wheel came, and in a disabled scope: call it in the scope the canvas was built in.

Returns `(changed, delta)`.

Records: [`Vec2`](../reference/records.md#vec2)

## Clipboard and dropped files

### <a id="dropped_file_count"></a>`dropped_file_count`

```python
ui.dropped_file_count() -> int
```

Files dropped this frame (dropzones claim theirs first).

### <a id="dropped_file"></a>`dropped_file`

```python
ui.dropped_file(index: int) -> str | None
```

Path number `index` of the files dropped this frame, or None.

### <a id="file_drag_active"></a>`file_drag_active`

```python
ui.file_drag_active() -> bool
```

True while files are dragged over the window.

### <a id="set_clipboard_text"></a>`set_clipboard_text`

```python
ui.set_clipboard_text(text: str) -> None
```

The system clipboard, for a menu or status bar item that copies or pastes ("Copy path"). They go through the platform's clipboard hooks, as the copy button and text fields do: without a hook, setting does nothing and getting returns "". The returned text stays valid until the next call.

### <a id="get_clipboard_text"></a>`get_clipboard_text`

```python
ui.get_clipboard_text() -> str | None
```

The text on the clipboard; empty when it holds none.

### <a id="clipboard"></a>`clipboard`

```python
ui.clipboard: str
```

Text that copy and paste use when there is no window.

## Drawing

### <a id="measure_text"></a>`measure_text`

```python
ui.measure_text(font: int, size: float, text: str) -> TextMetrics
```

CUI\_TEXT\_SHAPING optionally shapes static RTL lines; see docs/integration.md. Container direction sets the paragraph base. A single-line text field edits right-to-left and mixed text by reading order; text areas, IME composition and explicit bidi formatting are unsupported; the shaper implements an experimental OpenType subset.

Records: [`TextMetrics`](../reference/records.md#textmetrics)

### <a id="draw_emoji"></a>`draw_emoji`

```python
ui.draw_emoji(utf8: str, r: RectLike) -> None
```

Draws one emoji centered in `r`. Works inside a paint callback.

### <a id="draw_rect"></a>`draw_rect`

```python
ui.draw_rect(r: RectLike, radius: CornersLike, fill: ColorLike) -> None
```

Draws a filled rectangle with rounded corners.

### <a id="draw_rect_border"></a>`draw_rect_border`

```python
ui.draw_rect_border(
    r: RectLike,
    radius: CornersLike,
    fill: ColorLike,
    border: ColorLike,
    border_width: float,
) -> None
```

Draws a filled rectangle with a border inside its edge.

### <a id="draw_rect_gradient"></a>`draw_rect_gradient`

```python
ui.draw_rect_gradient(
    r: RectLike,
    radius: CornersLike,
    top: ColorLike,
    bottom: ColorLike,
) -> None
```

Draws a rectangle filled from `top` to `bottom`.

### <a id="draw_shadow"></a>`draw_shadow`

```python
ui.draw_shadow(
    r: RectLike,
    radius: CornersLike,
    blur: float,
    spread: float,
    offset: Vec2Like,
    color: ColorLike,
) -> None
```

Draws the shadow of a rectangle. Draw it before the rectangle.

### <a id="draw_line"></a>`draw_line`

```python
ui.draw_line(a: Vec2Like, b: Vec2Like, thickness: float, color: ColorLike) -> None
```

Draws a line.

### <a id="draw_polyline"></a>`draw_polyline`

```python
ui.draw_polyline(
    points: Sequence[Vec2Like],
    thickness: float,
    color: ColorLike,
    closed: bool,
) -> None
```

Draws connected lines. `closed` joins the last point to the first.

### <a id="draw_polygon"></a>`draw_polygon`

```python
ui.draw_polygon(points: Sequence[Vec2Like], color: ColorLike) -> None
```

convex

### <a id="draw_circle"></a>`draw_circle`

```python
ui.draw_circle(center: Vec2Like, radius: float, color: ColorLike) -> None
```

Draws a filled circle.

### <a id="draw_arc"></a>`draw_arc`

```python
ui.draw_arc(
    center: Vec2Like,
    radius: float,
    a0: float,
    a1: float,
    thickness: float,
    color: ColorLike,
) -> None
```

Draws an arc from angle `a0` to `a1`, in radians, clockwise from the right.

### <a id="draw_text"></a>`draw_text`

```python
ui.draw_text(font: int, size: float, pos: Vec2Like, color: ColorLike, text: str) -> None
```

Draws one line of text with its top left corner at `pos`.

### <a id="draw_icon"></a>`draw_icon`

```python
ui.draw_icon(icon: str, r: RectLike, size: float, color: ColorLike) -> None
```

Draws an icon centered in `r`.

### <a id="draw_image"></a>`draw_image`

```python
ui.draw_image(
    tex: int,
    r: RectLike,
    uv: RectLike,
    radius: CornersLike,
    tint: ColorLike,
) -> None
```

Draws an image. `uv` is the part to show, `(0, 0, 1, 1)` for all of it; `tint` multiplies its colors.

### <a id="push_clip"></a>`push_clip`

```python
ui.push_clip(r: RectLike) -> None
```

Limits drawing to `r` until `pop_clip`.

### <a id="pop_clip"></a>`pop_clip`

```python
ui.pop_clip() -> None
```

Ends the last `push_clip`.

### <a id="animate"></a>`animate`

```python
ui.animate(id: int, target: float) -> float
```

smooth, no overshoot

### <a id="animate_spring"></a>`animate_spring`

```python
ui.animate_spring(id: int, target: float, duration: float, bounce: float) -> float
```

Like `animate`, with a spring of `duration` seconds. `bounce` above 0 overshoots.

### <a id="canvas"></a>`canvas`

```python
ui.canvas(
    id: str,
    width: SizeLike,
    height: SizeLike,
    paint: Callable[[Rect], object] | None = None,
    *,
    focusable: bool = False,
    component_input: bool = False,
) -> CanvasResult
```

A box you paint yourself. `paint(rect)` runs after layout and may call `draw_*`.

`focusable` makes it a Tab stop that Enter and Space click. `component_input` also sends it keys and text through `dispatch_input`'s route.

Records: [`CanvasResult`](../reference/records.md#canvasresult), [`Rect`](../reference/records.md#rect)

## Theme, fonts and text

### <a id="set_theme"></a>`set_theme`

```python
ui.set_theme(mode: int) -> None
```

Sets the theme to a `THEME_*`.

### <a id="get_theme_mode"></a>`get_theme_mode`

```python
ui.get_theme_mode() -> int
```

The current `THEME_*`.

### <a id="set_accent"></a>`set_accent`

```python
ui.set_accent(accent: int) -> None
```

Sets the accent color to an `ACCENT_*`.

### <a id="get_accent"></a>`get_accent`

```python
ui.get_accent() -> int
```

The current `ACCENT_*`.

### <a id="set_reduced_motion"></a>`set_reduced_motion`

```python
ui.set_reduced_motion(reduced: bool) -> None
```

Turns animations off or on.

### <a id="color_of"></a>`color_of`

```python
ui.color_of(c: ColorLike) -> Color
```

resolves tokens

Records: [`Color`](../reference/records.md#color)

### <a id="token_color"></a>`token_color`

```python
ui.token_color(token: int) -> Color
```

The active theme's color for a `TOKEN_*`.

Records: [`Color`](../reference/records.md#color)

### <a id="font_load_file"></a>`font_load_file`

```python
ui.font_load_file(path: str) -> int
```

Loads a TTF, OTF or TTC file. Returns the font, or -1 on failure.

### <a id="font_set_role"></a>`font_set_role`

```python
ui.font_set_role(role: int, font: int) -> None
```

Replace one of the built-in roles (e.g. use your brand font as `cui.FONT_BODY`).

### <a id="font_add_fallback"></a>`font_add_fallback`

```python
ui.font_add_fallback(font: int, fallback: int) -> None
```

Glyphs missing from `font` are looked up in `fallback` (e.g. CJK, emoji). Fallbacks are searched in the order they were added, so one added earlier wins. A font keeps up to four fallbacks; one added past the fourth is ignored.

### <a id="font_add_system_fallback"></a>`font_add_system_fallback`

```python
ui.font_add_system_fallback() -> int
```

Load the CJK font the system has and make it a fallback of the body, medium, display and mono roles, so Chinese, Japanese and Korean text draws without the app loading a face of its own. Faces are probed in a fixed order (Microsoft YaHei, SimHei, SimSun under %WINDIR%\Fonts on Windows; PingFang, STHeiti, Arial Unicode on macOS; Noto Sans CJK, WenQuanYi and AR PL UMing on Linux), and the first one found wins. Returns the font, or -1 when the system has none, in which case nothing is loaded. Off by default, because the face takes as much memory as its file (17 to 20 MB) and reading it adds up to about 10 ms to startup, which an app without CJK text should not pay; cui\_ctx\_desc.load\_system\_cjk calls this when the context is made. Each call loads the face again: call it once. It falls back from the roles as they are when it runs, so a context made with no\_default\_fonts (or a CUI\_NO\_DEFAULT\_FONTS build) loads nothing: set your own role with `ui.font_set_role` first and call this afterwards.

### <a id="emoji_supported"></a>`emoji_supported`

```python
ui.emoji_supported(utf8: str) -> bool
```

the font (or platform) can draw it

### <a id="theme_get"></a>`theme_get`

```python
ui.theme_get() -> Theme
```

The active theme. Edit it to customize; changes apply next frame. Theme changes through `ui.set_theme`/`ui.set_accent` animate smoothly.

Records: [`Theme`](../reference/records.md#theme)

### <a id="theme_update"></a>`theme_update`

```python
ui.theme_update(theme: Theme) -> None
```

Writes the fields of `theme` that are not None into the active theme.

`theme` is a `Theme`, a tuple or a dict of fields. Changes apply next frame.

Records: [`Theme`](../reference/records.md#theme)

### <a id="set_strings"></a>`set_strings`

```python
ui.set_strings(strings: Strings | None) -> None
```

Text the components show, for another language; None restores English.

`strings` is a `Strings`, a tuple or a dict of fields. A field left None falls back to English. The context keeps a copy until the next call.

Records: [`Strings`](../reference/records.md#strings)

### <a id="get_strings"></a>`get_strings`

```python
ui.get_strings() -> Strings | None
```

what was set, or None

Records: [`Strings`](../reference/records.md#strings)

### <a id="font_load_memory"></a>`font_load_memory`

```python
ui.font_load_memory(data: bytes) -> int
```

Load a TrueType/OpenType font. The data must stay alive if copy is false. Returns a font id, or -1 on failure.

### <a id="emoji_font_load_memory"></a>`emoji_font_load_memory`

```python
ui.emoji_font_load_memory(data: bytes) -> bool
```

Loads a color emoji font from the bytes of its file. True if it can be used.

## Headless input and output

### <a id="input_mouse_move"></a>`input_mouse_move`

```python
ui.input_mouse_move(x: float, y: float) -> None
```

Reports the pointer's position, in points.

### <a id="input_mouse_button"></a>`input_mouse_button`

```python
ui.input_mouse_button(button: int, down: bool) -> None
```

Reports a `MOUSE_*` button going down or up at the last position.

### <a id="input_mouse_leave"></a>`input_mouse_leave`

```python
ui.input_mouse_leave() -> None
```

Reports that the pointer left the window.

### <a id="input_scroll"></a>`input_scroll`

```python
ui.input_scroll(dx: float, dy: float) -> None
```

Reports the wheel or trackpad, in lines. Positive `dy` scrolls up.

### <a id="input_key"></a>`input_key`

```python
ui.input_key(key: int, down: bool, mods: int) -> None
```

Reports a key going down or up, with the `MOD_*` flags held. `KEY_NONE` reports modifiers alone.

### <a id="input_text"></a>`input_text`

```python
ui.input_text(utf8: str) -> None
```

Reports typed text.

### <a id="input_focus"></a>`input_focus`

```python
ui.input_focus(window_focused: bool) -> None
```

Reports that the window gained or lost the keyboard focus.

### <a id="input_touch"></a>`input_touch`

```python
ui.input_touch(finger: int, down: bool, x: float, y: float) -> None
```

Reports a finger going down or up at x, y.

### <a id="input_touch_move"></a>`input_touch_move`

```python
ui.input_touch_move(finger: int, x: float, y: float) -> None
```

Reports a new position of a finger that is down.

### <a id="input_touch_cancel"></a>`input_touch_cancel`

```python
ui.input_touch_cancel(finger: int) -> None
```

Reports that the system took a touch away; nothing is clicked.

### <a id="input_file_hover"></a>`input_file_hover`

```python
ui.input_file_hover(hovering: bool, x: float, y: float) -> None
```

Files dragged from the OS: hover while a drag is over the window (where the platform reports it), then the drop itself. Paths are UTF-8 and copied.

### <a id="input_file_drop"></a>`input_file_drop`

```python
ui.input_file_drop(paths: Sequence[str], x: float, y: float) -> None
```

Reports files dropped at x, y.

### <a id="set_input_hook"></a>`set_input_hook`

```python
ui.set_input_hook(hook: Callable[[InputEvent], object] | None) -> None
```

None unregisters. Install before input delivery; do not change inside hook.

Records: [`InputEvent`](../reference/records.md#inputevent)

### <a id="dispatch_input"></a>`dispatch_input`

```python
ui.dispatch_input(
    event: InputEvent,
    route: Callable[[InputEvent], object] | None = None,
) -> None
```

Applies a KEY, TEXT or FOCUS `InputEvent`, after the frame begins and before components.

`route(event)` returns True to handle the event instead of CUI. The input hook is off while this runs. Re-raises an exception from `route`.

Records: [`InputEvent`](../reference/records.md#inputevent)

### <a id="draw_counts"></a>`draw_counts`

```python
ui.draw_counts() -> tuple[int, int, int]
```

(vertices, indices, commands) of the last frame.

### <a id="render_size"></a>`render_size`

```python
ui.render_size() -> tuple[int, int]
```

(width\_px, height\_px) of the last frame.

### <a id="render"></a>`render`

```python
ui.render() -> bytes
```

RGBA pixels of the last frame, `width_px * height_px * 4` bytes.

### <a id="save_png"></a>`save_png`

```python
ui.save_png(path: str | os.PathLike[str]) -> None
```

Writes the last frame to a PNG file.
