# Records

Named tuples that components take and return. Where a component takes one, a plain tuple or a dict of fields works too, and a field you leave out is zero.

## ApiEndpoint

| Field | Type | Description |
|---|---|---|
| `method` | `str \| None` | "GET" |
| `path` | `str \| None` | "/users/{id}" |
| `summary` | `str \| None` | One line after the path; the filter field searches it |
| `tag` | `str \| None` | Groups the list; None groups as "Other" |
| `deprecated` | `bool` | Struck through and muted, with a "Deprecated" badge |
| `params` | `Sequence[ApiParam] \| None` | The parameters listed when the endpoint is opened; may be `None` |

## ApiExplorerResult

| Field | Type | Description |
|---|---|---|
| `selected` | `int` | The selected endpoint, or -1 |
| `try_it` | `int` | Endpoint, or -1 |

## ApiParam

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | The parameter's name, in the code font |
| `in_` | `str \| None` | Where it goes: "path", "query", "header" or "body" |
| `type` | `str \| None` | E.g. "string"; shown before where it goes |
| `required` | `bool` | A red asterisk after the name |
| `description` | `str \| None` | What the parameter is for, shown after its type and place; may be `None` |

## Aspect

| Field | Type | Description |
|---|---|---|
| `w` | `int` |  |
| `h` | `int` |  |
| `label` | `str \| None` | A label shown above or beside the control. |

## BlameCommit

| Field | Type | Description |
|---|---|---|
| `hash` | `str \| None` | The commit id; its first 7 characters are shown |
| `author` | `str \| None` | Shown in the gutter; on a phone as initials |
| `summary` | `str \| None` | The commit's message line, shown in the gutter's tooltip |
| `time` | `int` | Unix seconds |

## BlameResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Commit whose gutter entry was clicked this frame, or -1 |
| `hovered` | `int` | Commits, or -1 |

## BoardTarget

| Field | Type | Description |
|---|---|---|
| `item` | `int` | The item, or -1 |
| `link` | `int` | The line, or -1; both -1 on the empty canvas |
| `x` | `float` | Canvas points |
| `y` | `float` | Canvas points |

## CalEvent

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | Shown on the event |
| `detail` | `str \| None` | A second line such as the place, shown when the event is tall enough; may be `None` |
| `day` | `int` | Day column, 0 (the day of `week_start`) to 6; dragging the event changes it |
| `start` | `float` | Start in hours (13.5 is 13:30); dragging the event changes it |
| `end` | `float` | End in hours; moving or resizing the event changes it |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

## Candle

| Field | Type | Description |
|---|---|---|
| `open` | `float` | Price at the start of the period |
| `high` | `float` | Highest price in the period |
| `low` | `float` | Lowest price in the period |
| `close` | `float` | Price at the end of the period |
| `volume` | `float` | Amount traded in the period, drawn as a bar under the candle; 0 for none |

## CanvasResult

| Field | Type | Description |
|---|---|---|
| `rect` | `Rect` |  |
| `hovered` | `bool` |  |
| `pressed` | `bool` |  |
| `clicked` | `bool` |  |
| `mouse` | `Vec2` |  |

## ChartAnnotation

| Field | Type | Description |
|---|---|---|
| `kind` | `int` | One of `cui.ANNOTATION_X`, `cui.ANNOTATION_Y` or `cui.ANNOTATION_POINT`. |
| `x` | `float` | In the chart's x units: x\_min to x\_max, or the point's index in a line or bar chart that sets neither |
| `y` | `float` | A value, in the chart's value units |
| `label` | `str \| None` | First line, e.g. "PEAK 203 MG"; `None` for a line with no label |
| `detail` | `str \| None` | Second line, muted, e.g. "13:06"; `None` for none |
| `accent` | `bool` | The line, dot and label in the accent color |
| `color` | `Color` | The line, dot and label in this color, e.g. `cui.COLOR_SUCCESS`; default: `accent` decides |

## CheckStep

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The step's text; muted once the step is done |
| `description` | `str \| None` | A second line of smaller text. |
| `action` | `str \| None` | Label of the button shown under the first step that is not done; `None` for none |
| `done` | `bool` | The step is complete; clicking its circle flips this |

## Choice

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The card's heading, in medium weight; wraps when long |
| `description` | `str \| None` | A second line of smaller text. |
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `badge` | `str \| None` | Small accent badge beside the title, e.g. "Popular"; `None` for none |

## CodeEditorResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | The text changed this frame |
| `refused` | `bool` | An edit did not fit in the capacity and was dropped |
| `focused` | `bool` | The editor or its find bar has the keyboard |
| `cursor` | `int` | Caret and the other end of the selection, byte offsets |
| `anchor` | `int` | Caret and the other end of the selection, byte offsets |
| `line` | `int` | The caret, 1 based; columns count tabs to their stop |
| `column` | `int` | The caret, 1 based; columns count tabs to their stop |
| `line_count` | `int` | Lines, and bytes of text |
| `length` | `int` | Lines, and bytes of text |
| `bracket` | `int` | The bracket beside the caret and its partner, byte offsets, or -1 |
| `bracket_match` | `int` | The bracket beside the caret and its partner, byte offsets, or -1 |
| `find_matches` | `int` | With the find bar open: matches, and which one is selected (1 based, 0 none) |
| `find_index` | `int` | With the find bar open: matches, and which one is selected (1 based, 0 none) |

## Color

| Field | Type | Description |
|---|---|---|
| `r` | `int` |  |
| `g` | `int` |  |
| `b` | `int` |  |
| `a` | `int` |  |

## Command

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The command's text in the list; what typing in the palette searches |
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `group` | `str \| None` | Heading above a run of commands with the same group, shown while the search is empty |
| `shortcut` | `str \| None` | The shortcut shown beside it, as text such as `"Ctrl N"`. |

## Commit

| Field | Type | Description |
|---|---|---|
| `hash` | `str \| None` | The commit id; its first 7 characters are shown |
| `message` | `str \| None` | The first line is shown |
| `author` | `str \| None` | Shown in its own column, which a narrow panel leaves out |
| `date` | `str \| None` | Already formatted: "2 hours ago", "Mar 3" |
| `refs` | `str \| None` | "main, origin/main, tag: v1.2", may be None |
| `parent` | `Sequence[int] \| None` | Row of each parent, -1 for none |

## CommitGraphResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Row clicked this frame, or -1 |
| `activated` | `int` | Row double-clicked or chosen with Enter this frame, or -1 |
| `hovered` | `int` | Row under the pointer, or -1 |

## Corners

| Field | Type | Description |
|---|---|---|
| `tl` | `float` |  |
| `tr` | `float` |  |
| `br` | `float` |  |
| `bl` | `float` |  |

## CoverageFile

| Field | Type | Description |
|---|---|---|
| `path` | `str \| None` | "src/core/layout.c" |
| `lines` | `int` | Lines that can be covered |
| `lines_hit` | `int` | Lines the tests ran |
| `branches` | `int` | 0 branches: not measured |
| `branches_hit` | `int` | 0 branches: not measured |
| `functions` | `int` | Functions in the file |
| `functions_hit` | `int` | Functions the tests called |

## CoverageResult

| Field | Type | Description |
|---|---|---|
| `activated` | `int` | File opened this frame (Enter or a double-click), or -1 |
| `lines` | `float` | Percent of all lines covered |

## CurveKey

| Field | Type | Description |
|---|---|---|
| `x` | `float` | Position along the horizontal axis, in curve units (seconds in a timeline track) |
| `y` | `float` | The curve's value at the key |
| `in_dx` | `float` | Handle toward the previous key, relative to the key (FREE) |
| `in_dy` | `float` | Handle toward the previous key, relative to the key (FREE) |
| `out_dx` | `float` | Handle toward the next key, relative to the key (FREE) |
| `out_dy` | `float` | Handle toward the next key, relative to the key (FREE) |
| `mode` | `int` | Cui\_curve\_mode |

## CurveResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | A key moved, a handle or mode changed, or a key was added or removed |
| `added` | `int` | Index of the key added this frame, or -1 |
| `removed` | `int` | Index the removed key had, or -1 |
| `selected` | `int` | The selected key, or -1 |
| `hovered` | `bool` | The pointer is over the plot: |
| `hover_x` | `float` | The x under it and the curve's value there |
| `hover_y` | `float` | The x under it and the curve's value there |

## DateRange

| Field | Type | Description |
|---|---|---|
| `start` | `datetime.date \| None` | First day of the range; a zero date means nothing is chosen |
| `end` | `datetime.date \| None` | Last day of the range, inclusive |

## Diagnostic

| Field | Type | Description |
|---|---|---|
| `severity` | `int` | One of `cui.SEVERITY_ERROR`, `cui.SEVERITY_WARNING`, `cui.SEVERITY_INFO` or `cui.SEVERITY_HINT`. |
| `message` | `str \| None` | The text of the row; the whole message shows on hover |
| `file` | `str \| None` | Groups the rows; None or "" groups as "No file" |
| `line` | `int` | 1 based; 0 leaves it out |
| `column` | `int` | 1 based; 0 leaves it out |
| `source` | `str \| None` | "gcc", "clang-tidy"... (may be None) |
| `code` | `str \| None` | "-Wunused-variable"... (may be None) |

## DiffHunk

| Field | Type | Description |
|---|---|---|
| `old_start` | `int` |  |
| `old_count` | `int` |  |
| `new_start` | `int` |  |
| `new_count` | `int` |  |

## DiffRange

| Field | Type | Description |
|---|---|---|
| `start` | `int` |  |
| `length` | `int` |  |

## DiffResult

| Field | Type | Description |
|---|---|---|
| `added` | `int` | Lines |
| `removed` | `int` | Lines |
| `changes` | `int` | Change blocks (hunks without context) |
| `current` | `int` | The selected change, -1 none |
| `current_changed` | `bool` | This frame, by the keys, a click or .current |
| `mode` | `int` | What is shown: inline when split did not fit |
| `folds` | `int` | Folded rows shown, and the unchanged lines they hide |
| `hidden` | `int` | Folded rows shown, and the unchanged lines they hide |
| `recomputed` | `bool` | A text changed and was diffed this frame |
| `approximate` | `bool` | The search hit its limit: correct, maybe not the shortest |

## DiffRow

| Field | Type | Description |
|---|---|---|
| `kind` | `int` | One of `cui.DIFF_ROW_SAME`, `cui.DIFF_ROW_REMOVED`, `cui.DIFF_ROW_ADDED`, `cui.DIFF_ROW_CHANGED` or `cui.DIFF_ROW_FOLD`. |
| `old_line` | `int` | 0 based, -1 for none |
| `new_line` | `int` | 0 based, -1 for none |
| `change` | `int` | The change it belongs to, or -1 |
| `hidden` | `int` | Fold rows: lines hidden |

## DiffStats

| Field | Type | Description |
|---|---|---|
| `added` | `int` |  |
| `removed` | `int` |  |
| `hunks` | `int` |  |
| `old_lines` | `int` |  |
| `new_lines` | `int` |  |
| `approximate` | `bool` |  |

## DocTab

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The tab's text and its identity; add "##key" to tell two tabs with one name apart |
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `tooltip` | `str \| None` | Text shown when the pointer rests on it. |
| `dirty` | `bool` | Unsaved changes: a dot in place of the x, which returns under the pointer |

## DocTabsResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | Selected changed (click, keys or a move) |
| `close` | `int` | Tab to close, or -1 |
| `move_from` | `int` | Move the tab at move\_from to move\_to, or -1 |
| `move_to` | `int` | Move the tab at move\_from to move\_to, or -1 |

## DotChartResult

| Field | Type | Description |
|---|---|---|
| `hovered` | `int` | Pointer or keyboard sample, middle on first keyboard activation, else -1 |
| `x` | `float` | That sample's x, in x units |
| `value` | `float` | The stacked value there |
| `clicked` | `bool` | The plot was clicked, or Enter was pressed on it, this frame: `x` is where |

## DotSeries

| Field | Type | Description |
|---|---|---|
| `values` | `Sequence[float] \| None` | `count` values, one per sample; negative values count as 0 |
| `name` | `str \| None` | Names the series in the readout when there are several |
| `accent` | `bool` | Drawn in the accent color |

## EventTrackResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | An event was moved, added or removed this frame |
| `added` | `int` | Index of the event added this frame, or -1 |
| `removed` | `int` | Index the removed event had, or -1 |
| `selected` | `int` | The selected event after this frame, or -1 |
| `dragging` | `bool` | An event is being dragged |

## FeatureFlag

| Field | Type | Description |
|---|---|---|
| `key` | `str \| None` | The flag's name, in the code font; the filter field searches it |
| `description` | `str \| None` | A second line of smaller text. |
| `on` | `Sequence[bool] \| None` | The flag's switch in each environment, in the order of `envs` |
| `rollout` | `Sequence[int] \| None` | Percent of users while on; 0 and 100 mean everyone |

## FeatureFlagsResult

| Field | Type | Description |
|---|---|---|
| `flag` | `int` | Changed this frame, or -1 |
| `env` | `int` | Changed this frame, or -1 |

## FileBrowserResult

| Field | Type | Description |
|---|---|---|
| `picked` | `str \| None` | A file double-clicked or Entered, as a full path; valid this frame |
| `selected` | `str \| None` | The selected entry as a full path, or None; valid this frame |
| `navigated` | `bool` | The folder in path changed |
| `error` | `bool` | The folder could not be read |

## FileEntry

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` |  |
| `dir` | `bool` |  |
| `size` | `int` | Bytes |
| `modified` | `int` | Seconds since 1970 (UTC); 0 unknown |

## FilterField

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | The field's name, on its chip and in the "+ Filter" menu |
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `options` | `Sequence[str] \| None` | The values to choose from; at most 32, one bit of the mask each |

## FlameResult

| Field | Type | Description |
|---|---|---|
| `selection_changed` | `bool` | Selected changed (click or keys) |
| `view_changed` | `bool` | View changed (zoom, pan, fit, animation) |
| `hovered` | `int` | Span under the pointer, or -1 |
| `zoomed` | `int` | Span zoomed to this frame (double-click, Enter), or -1 |
| `has_hover_time` | `bool` | The pointer is over the graph, ruler included, and not panning: |
| `hover_time` | `float` | The time under it, in span time like `view.start`; 0 otherwise |

## FlameSpan

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Drawn in the span when it fits, and in its tooltip |
| `start` | `float` | Seconds, end &gt;= start |
| `end` | `float` | Seconds, end &gt;= start |
| `depth` | `int` | Row, 0 = top |
| `color_key` | `int` | 0: hashed from name |

## FlameView

| Field | Type | Description |
|---|---|---|
| `start` | `float` | Visible time range; end &lt;= start fits every span |
| `end` | `float` | Visible time range; end &lt;= start fits every span |
| `scroll` | `float` | Rows scrolled off the top, in points |

## GanttTask

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the task list and, when it fits, on the bar |
| `owner` | `str \| None` | A name: shows that person's avatar in the task list; `None` for none |
| `start` | `int` | Day the bar starts, counted from `origin`; dragging the bar changes it |
| `end` | `int` | Day the bar ends, counted from `origin` (it is end - start days long); dragging changes it |
| `progress` | `float` | 0..1: the part of the bar filled in, as done, with the percentage at its end |
| `tone` | `int` | Overrides the state's color when set |
| `depends_on` | `int` | Index of the task this one waits for: a curve runs from its end to this start. -1 for none |
| `milestone` | `bool` | An outlined diamond at `start`, labelled with its name and date, instead of a bar; it cannot be resized |
| `state` | `int` | Done, active or planned; `cui.GANTT_AUTO` works it out from `progress` and `today` |

## GaugeBand

| Field | Type | Description |
|---|---|---|
| `to` | `float` | The band runs from the band before (or min) up to here |
| `tone` | `int` | Its color |
| `name` | `str \| None` | Shown as a chip while the value is in this band (segments style); `None` for none |

## GradientResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | A stop moved, changed color, or was added or removed |
| `added` | `int` | Index of the stop added this frame, or -1 |
| `removed` | `int` | Index the removed stop had, or -1 |
| `selected` | `int` | The selected stop |

## GradientStop

| Field | Type | Description |
|---|---|---|
| `pos` | `float` | Position along the ramp, 0..1 |
| `color` | `Color` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

## GraphEdge

| Field | Type | Description |
|---|---|---|
| `from_` | `int` | Index of the node the arrow starts at |
| `to` | `int` | Index of the node the arrow points to |
| `weight` | `float` | Stroke width multiplier; 0: 1.0, positive clamped to 0.5..4.0 |
| `label` | `str \| None` | Optional short label drawn in a pill at the edge's midpoint; `None` for none |
| `style` | `int` | `cui.GRAPH_EDGE_SOLID` (0), `cui.GRAPH_EDGE_DASHED`, or `cui.GRAPH_EDGE_DOTTED` |
| `tone` | `int` | Optional edge color; `cui.TONE_NEUTRAL` (0): theme border / emphasis color |

## GraphNode

| Field | Type | Description |
|---|---|---|
| `label` | `str \| None` | A label shown above or beside the control. |
| `detail` | `str \| None` | Smaller second line under the label, e.g. the node's kind; `None` for none |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

## GraphResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Node clicked this frame, or -1 |
| `activated` | `int` | Node double-clicked or chosen with Enter this frame, or -1 |
| `hovered` | `int` | Node under the pointer, or -1 |

## GridColumn

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | Text of the column's header |
| `width` | `float` | Initial width in points, default 150 |
| `align` | `int` | One of `cui.TEXT_START`, `cui.TEXT_CENTER`, `cui.TEXT_RIGHT`, `cui.TEXT_LEFT` or `cui.TEXT_END`. |
| `sortable` | `bool` | The column's header can be clicked to sort by it. |
| `fixed` | `bool` | Not resizable |
| `priority` | `int` | 0 always shown; when the grid is too narrow, columns with a priority hide, the highest number first, until the rest fit |
| `descending_first` | `bool` | The first click sorts high to low, as counts, sizes and dates are read |

## HexResult

| Field | Type | Description |
|---|---|---|
| `selection` | `HexSelection` | After this frame (the same as sel when you pass one) |
| `selection_changed` | `bool` | By the pointer, the keys or `ui.hex_view_goto` |
| `edited` | `bool` | Bytes in .edit were overwritten this frame |
| `edit_offset` | `int` | With `edited`: offset of the first byte overwritten this frame |
| `edit_length` | `int` | With `edited`: bytes from `edit_offset` up to the last one overwritten |
| `hovered` | `int` | Byte under the pointer, or -1 |
| `copied` | `bool` | Ctrl+C or Ctrl+Shift+C put the selection on the clipboard |

## HexSelection

| Field | Type | Description |
|---|---|---|
| `start` | `int` | Offset of the first selected byte |
| `length` | `int` | Bytes selected; 0 means nothing is selected |
| `cursor` | `int` | The byte the keys move from; one end of the selection |

## HistogramSeries

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the legend and in the hover tooltip |
| `counts` | `Sequence[float] \| None` | One count per bucket; `None` counts as zeros |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

## ImageView

| Field | Type | Description |
|---|---|---|
| `zoom` | `float` | Screen points per image pixel; 0 fits the image in the view |
| `cx` | `float` | The image point at the middle of the view, in pixels |
| `cy` | `float` | The image point at the middle of the view, in pixels |

## InputEvent

| Field | Type | Description |
|---|---|---|
| `kind` | `int` | One of `cui.INPUT_MOUSE_MOVE`, `cui.INPUT_MOUSE_BUTTON`, `cui.INPUT_MOUSE_LEAVE`, `cui.INPUT_SCROLL`, `cui.INPUT_KEY`, `cui.INPUT_TEXT`, `cui.INPUT_FOCUS`, `cui.INPUT_TOUCH` or `cui.INPUT_TOUCH_MOVE`. |
| `position` | `Vec2` | Mouse move and touch only |
| `delta` | `Vec2` | Scroll only, same units as `ui.input_scroll` |
| `button` | `int` | Mouse button only |
| `key` | `int` | Key only |
| `mods` | `int` | Key only; track modifier-only events too |
| `finger` | `int` | Touch only |
| `down` | `bool` | Key/button/touch only |
| `focused` | `bool` | Window focus only |
| `text` | `str \| None` | Text only; NUL terminated, borrowed |

## KanbanMove

| Field | Type | Description |
|---|---|---|
| `card` | `int` | The `card_id` of the card that was dropped |
| `from_column` | `int` | Index of the column it came from, in the order the columns were begun |
| `to_column` | `int` | Index of the column it was dropped in |
| `to_index` | `int` | Its position in that column, counted with the dragged card left out |

## KeyCombo

| Field | Type | Description |
|---|---|---|
| `mods` | `int` |  |
| `key` | `int` |  |

## KeymapBinding

| Field | Type | Description |
|---|---|---|
| `combo` | `KeyCombo` | The modifiers and key the action is bound to |
| `action` | `str \| None` | Name of the action, shown on the key and in its tooltip |
| `category` | `int` | Index into the categories, colors the key |

## KeymapResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Key clicked this frame, or `cui.KEY_NONE` |
| `conflicts` | `int` | Bindings that repeat a combination another binding already uses |

## KvPair

| Field | Type | Description |
|---|---|---|
| `key` | `str \| None` | The name, e.g. "Accept"; edited in place |
| `value` | `str \| None` | The value, e.g. "application/json"; edited in place |
| `enabled` | `bool` | The pair is in use; its checkbox toggles this |
| `secret` | `bool` | The value shows as dots, with an eye to reveal it; the lock button toggles this |

## LiveUser

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | On the flag, and the identity that keeps a cursor gliding: keep it stable |
| `color` | `Color` | The cursor, flag and avatar; unset: `tone` |
| `tone` | `int` | The color as a tone of the theme when `color` is unset; 0: a tone chosen from the name |
| `x` | `float` | Where the pointer is |
| `y` | `float` | Where the pointer is |
| `says` | `str \| None` | A chat bubble under the flag; `None` for none |
| `speaking` | `bool` | Presence pill: a ring and moving level bars on this person |
| `away` | `bool` | The pointer is hidden (it left the canvas); still in the presence pill |
| `avatar` | `int` | Presence pill: a picture instead of the initials |

## LogLine

| Field | Type | Description |
|---|---|---|
| `level` | `int` | A `cui_log_level` |
| `time` | `float` | The timestamp it was appended with, in seconds |
| `text` | `str` |  |

## MarkdownResult

| Field | Type | Description |
|---|---|---|
| `link` | `str \| None` | URL of the link clicked (or activated with Enter) this frame, or None; frame memory |
| `hovered_link` | `str \| None` | URL of the link under the pointer, or None; frame memory |
| `task_offset` | `int` | A task box was toggled: byte offset in text of the character between its brackets, else -1 |
| `task_line` | `int` | That item's 1 based line in text, 0 when none |
| `task_checked` | `bool` | The state the box was toggled to |
| `height` | `float` | Height of the view in the latest layout |

## MeterPart

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | In the legend and the readout |
| `value` | `float` | In the meter's units |
| `color` | `Color` | Default: the series palette, in order |
| `density` | `float` | Share of dots lit, 0..1; 0 takes the next of 1, 0.66, 0.42, 0.24, 0.14, 0.08 |

## Model

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown on the button and as the row's heading in the list |
| `detail` | `str \| None` | Smaller muted line under the name in the list, e.g. what the model is good at |
| `badge` | `str \| None` | Small accent badge after the name, e.g. "New"; `None` for none |
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |

## MonthEvent

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | Shown on the event's bar, or after the time of a timed event |
| `start` | `datetime.date \| None` | Inclusive; an unset or earlier end means one day |
| `end` | `datetime.date \| None` | Inclusive; an unset or earlier end means one day |
| `time` | `float` | Hour of a timed event (9.5 is 9:30); ignored when all\_day |
| `all_day` | `bool` | A bar, like every event that spans days |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

## MonthResult

| Field | Type | Description |
|---|---|---|
| `event` | `int` | Clicked event, or -1 |
| `day_clicked` | `bool` | A day was clicked or moved to with the keys (see selected) |
| `day_activated` | `bool` | Double-clicked or Enter: add an event there |
| `month_changed` | `bool` | The arrows, Today or the keys changed month |

## NetRequest

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Path or URL; the last part is shown |
| `method` | `str \| None` | "GET" |
| `status` | `int` | 0 while pending or when it failed |
| `type` | `str \| None` | "fetch", "script", "image"... |
| `size` | `float` | Bytes transferred |
| `start` | `float` | Seconds from the start of the page |
| `timing` | `Sequence[float] \| None` | Seconds: queued, dns, connect, tls, waiting, download |

## NodeView

| Field | Type | Description |
|---|---|---|
| `x` | `float` | Where the canvas origin sits, in points from the editor's left edge; panning changes it |
| `y` | `float` | Where the canvas origin sits, in points from the editor's top edge |
| `zoom` | `float` | Scale of the canvas; 0 means 1. Kept between `min_zoom` and `max_zoom` |

## NowPlaying

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | Name of the track, in medium weight |
| `artist` | `str \| None` | Shown under the title |
| `art` | `int` | Artwork texture; 0 shows a tile in `art_color` with a note icon |
| `art_color` | `Color` | Color of the tile behind (or in place of) the artwork |
| `position` | `float` | Seconds played; written when the user seeks |
| `duration` | `float` | Length of the track in seconds |
| `playing` | `bool` | Shows pause instead of play; the play button flips it |

## PathBarResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Segment clicked (here or in the "..." menu), else -1 |
| `submitted` | `str \| None` | The typed path after Enter, else None; valid this frame |
| `editing` | `bool` | The bar is showing its text field for typing a path |

## PipelineJob

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown on the job's row and in its tooltip |
| `stage` | `int` | Index into the stage names |
| `status` | `int` | One of `cui.JOB_PENDING`, `cui.JOB_RUNNING`, `cui.JOB_PASSED`, `cui.JOB_FAILED`, `cui.JOB_SKIPPED` or `cui.JOB_CANCELED`. |
| `duration` | `float` | Seconds; negative when it has not run |
| `allow_failure` | `bool` | A failure does not fail the stage |

## PipelineResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Job clicked this frame (or chosen with Enter or Space), or -1 |
| `hovered` | `int` | Job under the pointer, or -1 |

## PlanStep

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The step's text; shimmers while the step is running |
| `detail` | `str \| None` | Smaller muted line under the title (red when the step failed); may be `None` |
| `status` | `int` | One of `cui.TASK_PENDING`, `cui.TASK_RUNNING`, `cui.TASK_DONE`, `cui.TASK_FAILED` or `cui.TASK_SKIPPED`. |

## PresenceUser

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the tooltip, and as initials when there is no avatar |
| `color` | `Color` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `avatar` | `int` | Picture to show instead of the initials |
| `idle` | `bool` | Away: the avatar dims, its ring turns gray and the tooltip adds "(away)" |

## ProblemsResult

| Field | Type | Description |
|---|---|---|
| `selected` | `int` | Diagnostic selected, or -1 |
| `activated` | `int` | Diagnostic opened this frame (Enter, double-click), or -1 |
| `shown` | `int` | Diagnostics that pass the filters |

## PromptSuggestion

| Field | Type | Description |
|---|---|---|
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `title` | `str \| None` | The card's heading, in medium weight |
| `detail` | `str \| None` | Smaller muted text under the title; may be `None` |

## QueryField

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the field select and in the text `cui.query_text` writes |
| `type` | `int` | One of `cui.QUERY_TEXT`, `cui.QUERY_NUMBER`, `cui.QUERY_CHOICE` or `cui.QUERY_BOOL`. |
| `choices` | `Sequence[str] \| None` | `cui.QUERY_CHOICE`: the values to pick from |

## QueryNode

| Field | Type | Description |
|---|---|---|
| `depth` | `int` | 0 for the outer group |
| `group` | `bool` | A group of the nodes after it that are one level deeper; otherwise a rule |
| `any` | `bool` | Group: any rule (or) instead of all (and) |
| `field` | `int` | Rule: index into the fields |
| `op` | `int` | Rule: see `cui.query_op_name` |
| `value` | `str \| None` | Rule: the text, number or choice compared with |

## Reaction

| Field | Type | Description |
|---|---|---|
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `count` | `int` | The number beside the icon; a click adds or takes away 1 |
| `active` | `bool` | The user has reacted: the pill is highlighted; a click flips it |

## Rect

| Field | Type | Description |
|---|---|---|
| `x` | `float` |  |
| `y` | `float` |  |
| `w` | `float` |  |
| `h` | `float` |  |

## RegexMatch

| Field | Type | Description |
|---|---|---|
| `start` | `int` | Bytes |
| `end` | `int` | Bytes |
| `groups` | `int` | Capture groups in the pattern |
| `group_start` | `Sequence[int] \| None` | 1 based; -1 when a group took no part |
| `group_end` | `Sequence[int] \| None` | 1 based; -1 when a group took no part |
| `group_name` | `Sequence[str \| None] \| None` | The name of each `(?<name> )` group, indexed like `group_start`; "" when unnamed |

## RegexTesterResult

| Field | Type | Description |
|---|---|---|
| `valid` | `bool` | The pattern is valid and matching finished in time |
| `matches` | `int` | Matches found in the test text |
| `error` | `str \| None` | Why, when `valid` is false; otherwise `None` |

## RequestBarResult

| Field | Type | Description |
|---|---|---|
| `send` | `bool` | Send was pressed, or Enter in the URL: start the request |
| `cancel` | `bool` | Cancel was pressed while `loading` |
| `changed` | `bool` | The method or the URL was edited this frame |

## SankeyLink

| Field | Type | Description |
|---|---|---|
| `from_` | `int` | Index of the node the flow leaves |
| `to` | `int` | Index of the node the flow enters |
| `value` | `float` | Size of the flow: sets the link's thickness |

## ScatterSeries

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the legend, which appears with two or more series |
| `points` | `Sequence[Vec2Like] \| None` | The points, x and y in data units |
| `sizes` | `Sequence[float] \| None` | Optional, one per point: makes a bubble chart, each bubble sized against the largest |
| `color` | `Color` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

## ScheduleResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | `cron` was edited this frame |
| `valid` | `bool` | `cron` is a valid expression |
| `next` | `int` | The next run, Unix seconds, 0 none |

## SelectionAction

| Field | Type | Description |
|---|---|---|
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `label` | `str \| None` | A label shown above or beside the control. |
| `tone` | `int` | `cui.TONE_DANGER` for a destructive action |

## Series

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the legend and in the hover tooltip |
| `values` | `Sequence[float] \| None` | The series' data, one value per point |
| `color` | `Color` | Default: series palette |

## Shadow

| Field | Type | Description |
|---|---|---|
| `y` | `float` |  |
| `blur` | `float` |  |
| `spread` | `float` |  |
| `alpha` | `float` |  |

## Size

| Field | Type | Description |
|---|---|---|
| `kind` | `int` | One of `cui.SIZE_FIT`, `cui.SIZE_GROW`, `cui.SIZE_FIXED` or `cui.SIZE_PERCENT`. |
| `value` | `float` |  |

## Source

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The card's heading; `None` shows the URL's domain |
| `url` | `str \| None` | The address: its domain is shown, and the whole URL as the card's tooltip |
| `snippet` | `str \| None` | An excerpt, shown in the hover card of a citation |

## SpeedAction

| Field | Type | Description |
|---|---|---|
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `label` | `str \| None` | A label shown above or beside the control. |

## StackFrame

| Field | Type | Description |
|---|---|---|
| `function` | `str \| None` | Name of the function; `None` or "" shows as &lt;anonymous&gt; |
| `file` | `str \| None` | Path shown with the line and column; on a phone only the file's name |
| `line` | `int` | 1 based; 0 leaves it out |
| `column` | `int` | 1 based; 0 leaves it out |
| `external` | `bool` | Library or runtime code |
| `source` | `Sequence[str] \| None` | Lines around the frame, may be None |
| `source_first` | `int` | Line number of source\[0\] |

## StackTraceResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Frame, or -1 |

## Strings

| Field | Type | Description |
|---|---|---|
| `month` | `Sequence[str \| None] \| None` | "January" ... |
| `month_short` | `Sequence[str \| None] \| None` | "Jan" ... |
| `weekday` | `Sequence[str \| None] \| None` | "Monday" ... "Sunday" |
| `weekday_short` | `Sequence[str \| None] \| None` | "Mon" ... |
| `weekday_min` | `Sequence[str \| None] \| None` | "Mo" ... |
| `today` | `str \| None` | "Today" |
| `day_first` | `bool` | True: day before month ("15 Nov", "15 Nov 2025"); false (default): month first ("Nov 15", "Nov 15, 2025") |

## SwipeAction

| Field | Type | Description |
|---|---|---|
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `label` | `str \| None` | A label shown above or beside the control. |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

## TabBarItem

| Field | Type | Description |
|---|---|---|
| `icon` | `str \| None` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `label` | `str \| None` | A label shown above or beside the control. |
| `badge` | `int` | A count on the icon ("9+" above 9); 0 for none |

## TableColumn

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | Text of the column's header |
| `width` | `Size` | Default fill |
| `align` | `int` | One of `cui.TEXT_START`, `cui.TEXT_CENTER`, `cui.TEXT_RIGHT`, `cui.TEXT_LEFT` or `cui.TEXT_END`. |
| `sortable` | `bool` | The column's header can be clicked to sort by it. |
| `descending_first` | `bool` | The first click sorts high to low, as counts, sizes and dates are read |

## TableSort

| Field | Type | Description |
|---|---|---|
| `column` | `int` |  |
| `descending` | `bool` |  |

## TerminalResult

| Field | Type | Description |
|---|---|---|
| `command` | `str \| None` | The line entered (Enter), already echoed; valid this frame |
| `interrupt` | `bool` | Ctrl+C with nothing selected |

## TestExplorerResult

| Field | Type | Description |
|---|---|---|
| `selected` | `int` | Items, or -1 |
| `activated` | `int` | Items, or -1 |
| `run` | `int` | Item whose run button was pressed this frame, or -1 |
| `run_all` | `bool` | The Run all button was pressed this frame |
| `passed` | `int` | Tests, not suites |
| `failed` | `int` | Tests, not suites |
| `skipped` | `int` | Tests, not suites |
| `total` | `int` | Tests, not suites |

## TestItem

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Name of the suite or test; the toolbar's field filters by it |
| `depth` | `int` | 0 for the top suites |
| `status` | `int` | A suite's own status is ignored when it has tests |
| `duration` | `float` | Seconds, negative when it has not run |
| `message` | `str \| None` | Why it failed, may be None |

## TextFormat

| Field | Type | Description |
|---|---|---|
| `color` | `int` | The text color, as a tone so it follows the theme; `cui.TONE_NEUTRAL` is the text color |
| `bold` | `bool` |  |
| `underline` | `bool` |  |
| `link` | `bool` | The selection is a link: the link button shows pressed |
| `style` | `int` | Index into the styles (default: 0 Header, 1 Title, 2 Subtitle, 3 Normal text) |
| `size` | `float` | The size readout, in your units; set from the style when the style changes |
| `align` | `int` | One of `cui.FORMAT_ALIGN_LEFT`, `cui.FORMAT_ALIGN_CENTER`, `cui.FORMAT_ALIGN_RIGHT` or `cui.FORMAT_ALIGN_JUSTIFY`. |
| `list` | `int` | One of `cui.FORMAT_LIST_NONE`, `cui.FORMAT_LIST_BULLETS`, `cui.FORMAT_LIST_NUMBERS` or `cui.FORMAT_LIST_CHECKS`. |

## TextMark

| Field | Type | Description |
|---|---|---|
| `start` | `int` |  |
| `end` | `int` |  |
| `color` | `int` |  |

## TextMetrics

| Field | Type | Description |
|---|---|---|
| `width` | `float` | Width in points; 0 uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `ascent` | `float` |  |
| `descent` | `float` |  |
| `line_height` | `float` |  |

## TextStyle

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | "Header" |
| `size` | `float` | The size it sets in your document, shown in the readout, e.g. 44 |
| `preview_size` | `float` | The size of its name in the menu, in points |
| `font` | `int` | The font of its name in the menu |

## Theme

| Field | Type | Description |
|---|---|---|
| `colors` | `Sequence[ColorLike] \| None` |  |
| `tone_sky` | `Color` |  |
| `tone_teal` | `Color` |  |
| `tone_green` | `Color` |  |
| `tone_amber` | `Color` |  |
| `tone_rose` | `Color` |  |
| `tone_orchid` | `Color` |  |
| `tone_violet` | `Color` |  |
| `radius_control` | `float` | Buttons, inputs (default 10) |
| `radius_panel` | `float` | Menus, popovers, nested panels (default 14) |
| `radius_surface` | `float` | Cards, dialogs (default 18) |
| `control_sm` | `float` | Control heights (30/36/44) |
| `control_md` | `float` | Control heights (30/36/44) |
| `control_lg` | `float` | Control heights (30/36/44) |
| `text_xs` | `float` | 11/12/13/15 |
| `text_sm` | `float` | 11/12/13/15 |
| `text_body` | `float` | 11/12/13/15 |
| `text_lg` | `float` | 11/12/13/15 |
| `heading` | `Sequence[float] \| None` | H1..h4: 36/28/22/17 |
| `shadow_resting` | `Sequence[Shadow] \| None` |  |
| `shadow_raised` | `Sequence[Shadow] \| None` |  |
| `shadow_floating` | `Sequence[Shadow] \| None` |  |
| `motion` | `float` | 1 = normal, 0 = reduced motion (no travel), &gt;1 slow motion |
| `font_scale` | `float` | User text scale multiplier (default 1) |

## TickerItem

| Field | Type | Description |
|---|---|---|
| `label` | `str \| None` | A label shown above or beside the control. |
| `value` | `str \| None` | Text after the label in medium weight, e.g. a price; may be `None` |
| `delta` | `float` | Percent change, shown with a trend arrow in green or red; 0 hides it |
| `lower_is_better` | `bool` | A fall in `delta` is good news: it shows green, and a rise red |

## TimeHistogramResult

| Field | Type | Description |
|---|---|---|
| `selection_changed` | `bool` | `*sel_start` or `*sel_end` changed this frame (a drag, or a click that cleared it) |
| `hovered` | `int` | Bucket, or -1 |

## TimelineClip

| Field | Type | Description |
|---|---|---|
| `start` | `float` | Seconds, end &gt; start |
| `end` | `float` | Seconds, end &gt; start |
| `offset` | `float` | Where the clip starts in its media; trimming the start moves it along |
| `name` | `str \| None` | Drawn in the clip's bar when it fits, and in its tooltip |
| `selected` | `bool` | The clip is selected: set and cleared by clicks, kept by you |

## TimelineEditorResult

| Field | Type | Description |
|---|---|---|
| `changed` | `bool` | Keys or clips moved, were added or removed, or a track flag changed |
| `time_changed` | `bool` | Time moved (scrub, ruler click, keys) |
| `scrubbing` | `bool` | The playhead is being dragged |
| `play_toggled` | `bool` | Space: start or stop playback |
| `selection_changed` | `bool` | A key or clip was selected or unselected this frame |
| `view_changed` | `bool` | The visible time range or the row scroll changed (zoom, pan, fit) |
| `keys_moved` | `bool` | Selected keys moved this frame (drag or Alt+arrows) |
| `added_track` | `int` | The key added this frame (double click), or -1 |
| `added_key` | `int` | The key added this frame (double click), or -1 |
| `removed_keys` | `int` | How many were removed this frame (Delete) |
| `removed_clips` | `int` | How many were removed this frame (Delete) |
| `clip_track` | `int` | The clip moved or trimmed this frame, or -1 |
| `clip` | `int` | The clip moved or trimmed this frame, or -1 |
| `toggled` | `int` | The track whose collapsed, muted or locked flag changed, or -1 |
| `current_track` | `int` | Track of the key last clicked or added, or -1 |
| `current_key` | `int` | Index of that key in its track, or -1 |
| `hovered_track` | `int` | The key under the pointer, or -1 |
| `hovered_key` | `int` | The key under the pointer, or -1 |

## TimelineTrack

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown in the track list and in tooltips |
| `icon` | `str \| None` | Optional, before the name |
| `depth` | `int` | 0 top level; the deeper tracks after a track belong to it (a group) |
| `collapsed` | `bool` | A group hides its tracks (its chevron toggles this) |
| `muted` | `bool` | Toggled by the row's buttons (.toggles); a locked track can't be edited |
| `locked` | `bool` | Toggled by the row's buttons (.toggles); a locked track can't be edited |
| `color` | `int` | Series color 1..6; 0 takes the group's, or the next one at the top level |
| `keys` | `Sequence[CurveKey] \| None` | Sorted by x: x is the time in seconds, y the value (may be None) |
| `key_capacity` | `int` | Room in `keys`; a double click adds no key once it is full (or 0) |
| `key_selected` | `Sequence[bool] \| None` | Parallel to keys, kept by you; None: the keys are shown but not selectable |
| `clips` | `Sequence[TimelineClip] \| None` | Sorted by start, not overlapping (may be None) |

## TocItem

| Field | Type | Description |
|---|---|---|
| `title` | `str \| None` | The entry's text in the list |
| `anchor` | `str \| None` | The name given to `ui.toc_anchor` at that section's heading |
| `level` | `int` | Indentation: 0 for a top level section, up to 4 (12 points each) |

## TourStep

| Field | Type | Description |
|---|---|---|
| `target` | `int` | The control to point at (`ui.last_id` after it); 0: a card in the middle |
| `title` | `str \| None` | Heading of the step's card; `None` or "" leaves it out |
| `body` | `str \| None` | The explanation under the title; wraps to the card's width |
| `placement` | `int` | The card's side of the target, default below it |

## TraceLink

| Field | Type | Description |
|---|---|---|
| `from_` | `int` | Indices into the spans: from the end of `from` to the start of `to` |
| `to` | `int` | Indices into the spans: from the end of `from` to the start of `to` |
| `tone` | `int` | The curve's color; `cui.TONE_NEUTRAL` (0): the emphasis color |
| `width` | `float` | Line width in points; 0: 1.25 |
| `dashed` | `bool` | A weaker or inferred dependency |

## TraceMarker

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` |  |
| `time` | `float` |  |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

## TraceResult

| Field | Type | Description |
|---|---|---|
| `selection_changed` | `bool` | `*selected` changed this frame (click or keys) |
| `view_changed` | `bool` | Time range, scroll position, or measurement in `*view` changed |
| `hovered` | `int` | Span under the pointer, or -1 |
| `hovered_link` | `int` | Link under the pointer (when no span is), or -1 |
| `hovered_track` | `int` | Lane under the pointer (gutter or plot), or -1 |
| `has_hover_time` | `bool` | The pointer is over the rows, markers or ruler (not the lane names) and not panning: |
| `hover_time` | `float` | The time under it, in span time like `view.start`; 0 otherwise |

## TraceSpan

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Drawn in the span when it fits, and in its tooltip |
| `start` | `float` | When the span begins, in seconds |
| `end` | `float` | When the span ends, in seconds; end &gt;= start |
| `track` | `int` | Index into the tracks: the lane the span is drawn in |
| `depth` | `int` | Row within the lane, 0 = top; a child lies within its parent |
| `color_key` | `int` | Picks the color; 0: hashed from the name |

## TraceTrack

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | The lane's name, in the column on the left |
| `collapsed` | `bool` | The lane shows only its top row; a click on its name toggles this |

## TraceView

| Field | Type | Description |
|---|---|---|
| `start` | `float` | Visible time range; end &lt;= start fits everything |
| `end` | `float` | Visible time range; end &lt;= start fits everything |
| `scroll` | `float` | Points scrolled down |
| `mark_start` | `float` | Measured range; mark\_end &lt;= mark\_start: none |
| `mark_end` | `float` | Measured range; mark\_end &lt;= mark\_start: none |

## TreeNode

| Field | Type | Description |
|---|---|---|
| `parent` | `int` | -1 for a top level node |
| `first_child` | `int` | -1 when it has none, or none loaded yet |
| `next_sibling` | `int` | -1 for the last one |
| `flags` | `int` | `cui.TREE`\_\* |

## TreeTableEvents

| Field | Type | Description |
|---|---|---|
| `activated` | `int` | Node chosen with Enter or a double click, else -1 |
| `expanded` | `int` | A node opened or closed this frame, else -1 |
| `collapsed` | `int` | A node opened or closed this frame, else -1 |
| `load_count` | `int` | Number of nodes in `load`; at most 64 a frame |
| `selection_changed` | `bool` | A node's `cui.TREE_SELECTED` flag changed this frame |
| `sort_changed` | `bool` | Re-sort every sibling list by sort |
| `drop_count` | `int` | Number of nodes in `dropped`, 0 without a drop |
| `drop_target` | `int` | They go `cui.TREE_DROP_BEFORE`, \_INSIDE (as the last children) or \_AFTER this node, else -1 |
| `drop_where` | `int` | They go `cui.TREE_DROP_BEFORE`, \_INSIDE (as the last children) or \_AFTER this node, else -1 |

## UptimeResult

| Field | Type | Description |
|---|---|---|
| `service` | `int` | Under the pointer, or -1 |
| `day` | `int` | Under the pointer, or -1 |

## UptimeService

| Field | Type | Description |
|---|---|---|
| `name` | `str \| None` | Shown above the service's bars |
| `days` | `Sequence[float] \| None` | Oldest first: the fraction of the day it was up, 0..1; negative: no data |

## Vec2

| Field | Type | Description |
|---|---|---|
| `x` | `float` |  |
| `y` | `float` |  |

## VizItem

| Field | Type | Description |
|---|---|---|
| `label` | `str \| None` | A label shown above or beside the control. |
| `value` | `float` | The item's amount: its area, length or share, by chart (activity rings: 1 is a full turn) |
| `color` | `Color` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

## VoiceNote

| Field | Type | Description |
|---|---|---|
| `levels` | `Sequence[float] \| None` | The clip's loudness, 0..1, oldest first (resampled to fit) |
| `position` | `float` | Seconds played; written when the user seeks |
| `duration` | `float` | Length of the clip in seconds |
| `speed` | `float` | Playback rate, 1, 1.5 or 2 (0 reads as 1); the chip moves it to the next |
| `playing` | `bool` | Shows pause instead of play; the play button flips it |

## WaterfallResult

| Field | Type | Description |
|---|---|---|
| `clicked` | `int` | Request clicked this frame, or -1 |
| `activated` | `int` | Request double-clicked or chosen with Enter this frame, or -1 |
| `hovered` | `int` | Request under the pointer, or -1 |
