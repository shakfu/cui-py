# Constants

Every constant is an attribute of the `cui` module.

## Accent

`cui.ACCENT_NEUTRAL`, `cui.ACCENT_VIOLET`, `cui.ACCENT_BLUE`, `cui.ACCENT_GREEN`, `cui.ACCENT_AMBER`, `cui.ACCENT_ORANGE`, `cui.ACCENT_CORAL`, `cui.ACCENT_ROSE`, `cui.ACCENT_COUNT`

## Align

`cui.ALIGN_DEFAULT`: columns stretch their children, rows center them.

`cui.ALIGN_DEFAULT`, `cui.ALIGN_START`, `cui.ALIGN_CENTER`, `cui.ALIGN_END`, `cui.ALIGN_STRETCH`

## Annotation kind

A line, a threshold or a point drawn over a chart, with a two-line label: the label in the foreground color and a muted detail under it. Line and bar charts take them in cui\_chart\_opts, the dot chart in cui\_dot\_chart\_opts. Labels that would overlap move to the other side of their line, then down.

| Constant | Description |
|---|---|
| `cui.ANNOTATION_X` | a vertical line at `x`, labelled at its top |
| `cui.ANNOTATION_Y` | a dashed horizontal line at the value `y`, labelled at its end |
| `cui.ANNOTATION_POINT` | a dot at `x`, `y`, labelled beside it |

## Axis units

How an axis labels its values.

| Constant | Description |
|---|---|
| `cui.AXIS_NUMBER` | numbers, printed with the axis format (default "%g") |
| `cui.AXIS_HOURS` | hours shown as a time of day: 12.25 is 12:15, and 30 is 06:00 the next day |

## Board cap

| Constant | Description |
|---|---|
| `cui.BOARD_CAP_NONE` |  |
| `cui.BOARD_CAP_ARROW` | a filled arrowhead touching the item |
| `cui.BOARD_CAP_DOT` | a dot on the item's edge |

## Board dash

`cui.BOARD_SOLID`, `cui.BOARD_DASHED`, `cui.BOARD_DOTTED`

## Board path

Board: boxes placed freely on a canvas that pans and zooms, joined by lines, for mind maps, concept maps and whiteboards. You own the items (an id and a rectangle in canvas points each) and the links; the board moves and resizes the rectangles you pass and reports what the user did. Read what it reports right after `ui.board`, so an item you remove is not built in that frame.

Any component goes inside an item, except another board (boards do not nest: `ui.board` returns false inside one): it is laid out at 100% and scaled with the view, and stays interactive at any zoom. Strings and other data it shows must live until the end of the frame, as for every component. Mouse: the wheel zooms around the pointer; dragging the empty canvas pans it (Shift or Ctrl, Command on macOS, and drag draws a marquee; with .drag\_selects the other way round), as do the middle button and Space and drag. Drag an item to move it with the rest of the selection, its edges and corners to resize it. Click an item or a line to select it, Shift or Ctrl (Command) to add. A hovered item shows a handle on each side: drag one onto another item to join them (`ui.board_link_created`), or onto the empty canvas to ask for a new item there (`ui.board_link_dropped`). Double-click an item or the empty canvas for `ui.board_activated`. Keyboard: Tab moves between items, arrows move the selection (Shift for a point), Alt and an arrow go along a line to the item joined that way, Delete removes the selection, Ctrl+A (Command+A) selects all, Esc clears, F fits, + - and 0 zoom, Shift+F10 opens the context menu. The view is the node editor's: `ui.canvas_controls` and `ui.live_cursors` work with it.

| Constant | Description |
|---|---|
| `cui.BOARD_CURVE` | leaves and enters the sides facing each other, in a soft curve |
| `cui.BOARD_STRAIGHT` | from centre to centre, cut at the edges |
| `cui.BOARD_ELBOW` | between the sides facing each other in right angles, with rounded corners |

## Button variant

| Constant | Description |
|---|---|
| `cui.BUTTON_DEFAULT` | secondary for buttons, ghost for icon buttons |
| `cui.BUTTON_SECONDARY` | neutral filled |
| `cui.BUTTON_PRIMARY` | the one main action |
| `cui.BUTTON_OUTLINE` |  |
| `cui.BUTTON_GHOST` |  |
| `cui.BUTTON_DANGER` |  |
| `cui.BUTTON_LINK` |  |

## Control size

`cui.SIZE_MD`, `cui.SIZE_SM`, `cui.SIZE_LG`

## Cursor

`cui.CURSOR_ARROW`, `cui.CURSOR_HAND`, `cui.CURSOR_TEXT`, `cui.CURSOR_RESIZE_EW`, `cui.CURSOR_RESIZE_NS`, `cui.CURSOR_MOVE`, `cui.CURSOR_NOT_ALLOWED`, `cui.CURSOR_COUNT`

## Curve mode

Curve editor: keyframes on a plot, for easing, animation timing and response curves. You own the array of keys, sorted by x; the editor edits it in place (moves, handles, modes, adds and removes) and reports what it did in the result, so data you keep beside each key can follow.

The mode of a key shapes the segment that leaves it: SMOOTH and FREE are cubic beziers, LINEAR a straight line, STEP holds the key's value until the next key. A SMOOTH key computes its tangents (no overshoot, flat at the ends and at peaks); a FREE key uses its handles, which are relative to the key in curve units (in\_dx &lt;= 0, out\_dx &gt;= 0) and are shortened to the neighbouring key so the curve never folds back. The incoming segment of a LINEAR or STEP key arrives with an automatic tangent. Before the first key the curve holds the first value, after the last key the last value.

Drag a key to move it (x stays between its neighbours, both axes inside the range); drag the handles of the selected key (a SMOOTH key becomes FREE); Shift or `snap` snaps a drag to the grid. Double click empty space to add a key (on the curve when the click is near it), Delete or Backspace removes the selected key (never fewer than two). Keys are focusable: Tab moves through them, the arrows nudge (Shift for fine steps). Hovering shows the value under the pointer. The row under the plot sets the selected key's mode and exact position (its fields stack on a narrow editor).

| Constant | Description |
|---|---|
| `cui.CURVE_SMOOTH` | automatic tangents |
| `cui.CURVE_FREE` | the key's own handles |
| `cui.CURVE_LINEAR` | a straight line to the next key |
| `cui.CURVE_STEP` | hold this value until the next key |

## Diff mode

Diff viewer: compares two versions of a text line by line, side by side or inline, with changed words marked inside changed lines. The texts are yours (UTF-8, read during the call); the view keeps a copy and diffs again only when one of them changes, so it is cheap to call every frame.

The line diff is Myers' algorithm (the shortest edit script, in linear memory). Very different large texts are capped: past about 16 million search steps the remaining parts are shown as replaced, still a correct diff but not the shortest (r.approximate). Insertions and deletions slide to end on a blank line where they can, the way an added function reads best. Paired changed lines get word marks when they have enough in common.

Split shows the old text on the left and the new on the right, rows aligned with a blank filler opposite added or removed lines; narrower than split\_min\_width (560 points) it shows inline instead (r.mode says which). Each side has its line numbers and a + or - sign. Unchanged stretches keep .context lines (3) beside each change; longer ones fold into a "42 unchanged lines" row that opens on a click. Lines longer than the view scroll sideways, both sides together; the first 1024 bytes of a line are drawn.

With the view focused: N or Alt+Down goes to the next change, P or Alt+Up to the previous one, arrows and Page Up/Down scroll, E opens every fold and Shift+E folds them again, Esc clears the selected change. A click on a change selects it. Only the rows in sight are built.

`cui.DIFF_SPLIT`, `cui.DIFF_INLINE`

## Diff row kind

The rows the view shows after folding, e.g. to put a comment button beside a line. Copies rows \[first, first + cap) and returns how many there are (0 before the view's first frame). Call it in the same id scope as the view.

| Constant | Description |
|---|---|
| `cui.DIFF_ROW_SAME` |  |
| `cui.DIFF_ROW_REMOVED` |  |
| `cui.DIFF_ROW_ADDED` |  |
| `cui.DIFF_ROW_CHANGED` | split: a removed line beside the added line that replaced it |
| `cui.DIFF_ROW_FOLD` | hidden unchanged lines, starting at old\_line / new\_line |

## Dir

`cui.COLUMN`, `cui.ROW`, `cui.STACK`, `cui.GRID`

## Direction

Zero inherits the parent, or LTR at the context root. With text shaping, AUTO uses the first strong character in descendant text, ignoring explicitly directed subtrees. Without text shaping, AUTO resolves to LTR.

`cui.DIRECTION_INHERIT`, `cui.DIRECTION_LTR`, `cui.DIRECTION_RTL`, `cui.DIRECTION_AUTO`

## Elevation

`cui.ELEVATION_NONE`, `cui.ELEVATION_RESTING`, `cui.ELEVATION_RAISED`, `cui.ELEVATION_FLOATING`

## File dialog kind

Native file dialogs. Blocking; returns true and writes the chosen path (UTF-8) to out when the user confirms. On Linux this uses zenity or kdialog when installed. Pass None as app to use the current app (handy in `App.run` callbacks). On Windows the folder chooser also works when the calling thread already uses a multithreaded COM apartment.

`cui.FILE_OPEN`, `cui.FILE_SAVE`, `cui.FILE_FOLDER`

## Format align

Format bar: a floating bar that edits the format of a text selection. A color swatch opens a grid of colors; bold and underline toggle; link reports a click; the size readout follows the text style, chosen from a menu that shows each style at its own size; alignment and list open small flyouts (a corner mark says so); delete asks first, in a small tip with a Delete button. You pass one struct with the format and the bar edits it.

It is a floating toolbar, so Tab moves through its items and what does not fit goes into the toolbar's "more" menu.

`cui.FORMAT_ALIGN_LEFT`, `cui.FORMAT_ALIGN_CENTER`, `cui.FORMAT_ALIGN_RIGHT`, `cui.FORMAT_ALIGN_JUSTIFY`

## Format list

`cui.FORMAT_LIST_NONE`, `cui.FORMAT_LIST_BULLETS`, `cui.FORMAT_LIST_NUMBERS`, `cui.FORMAT_LIST_CHECKS`

## Gantt state

Gantt chart: a task list beside a timeline of bars. Drag a bar to move it, its ends to resize it. Bars are colored by state (done, active, planned) with their progress inside, dependencies are soft curves with small arrowheads, and today is an accent line. Returns the index of a clicked task, or -1.

| Constant | Description |
|---|---|
| `cui.GANTT_AUTO` | from the progress and today: 1 is done, more than 0 is active; untouched work is planned when it starts after today, else active |
| `cui.GANTT_DONE` | a green bar |
| `cui.GANTT_ACTIVE` | a bar in the first series color |
| `cui.GANTT_PLANNED` | a dashed, lightly tinted bar |

## Gauge style

| Constant | Description |
|---|---|
| `cui.GAUGE_AUTO` | segments with `bands`, the arc without |
| `cui.GAUGE_ARC` | a track and a value arc with round caps, min and max at its ends |
| `cui.GAUGE_SEGMENTS` | short segments lit up to the value, in the band colors |
| `cui.GAUGE_RING` | a slim full ring starting at the top |

## Gradient track

Gradient slider: a slider whose track is the value itself (a hue wheel, a white balance temperature, an opacity over a checkerboard, or your own stops), with a thumb filled with the color under it. An optional tool button after the track (an eyedropper) reports clicks. Keys as for the slider. Returns `cui.WELL`\_\* flags.

`cui.GRADIENT_HUE`, `cui.GRADIENT_TEMPERATURE`, `cui.GRADIENT_OPACITY`

## Graph edge style

`cui.GRAPH_EDGE_SOLID`, `cui.GRAPH_EDGE_DASHED`, `cui.GRAPH_EDGE_DOTTED`

## Http method

The method, the URL and Send, as in an API client. Enter in the URL sends; while `loading` the button cancels. `ui.response_status` shows a response's status, time and size in one line. `cui.url_params` and `cui.url_set_params` move a URL's query to and from key-value pairs, decoding and encoding it, so a parameters table can stay in step with the URL.

`cui.HTTP_GET`, `cui.HTTP_POST`, `cui.HTTP_PUT`, `cui.HTTP_PATCH`, `cui.HTTP_DELETE`, `cui.HTTP_HEAD`, `cui.HTTP_OPTIONS`

## Input event kind

Optional application-owned input capture, before legacy aggregation. Runs synchronously on the UI thread. Event and text storage are borrowed only during the callback. true consumes the event; false preserves the existing widget behavior. No UI construction or input injection is allowed inside the callback. Copy retained text. Unregister before freeing user. To replay captured input, unregister, call the existing cui\_input\_\* entry points, then register again. Legacy replay retains existing text-size limits. The caller owns queue limits and error policy. Key events preserve each call, including repeated down and modifier-only `cui.KEY_NONE` events. Text events hold no ASCII control characters: Enter, Tab, Backspace, Escape and Delete arrive as keys only. Touch events (`ui.input_touch` and `ui.input_touch_move`) also pass through this interface as `cui.INPUT_TOUCH` and `cui.INPUT_TOUCH_MOVE`. File drops are not intercepted by this interface.

`cui.INPUT_MOUSE_MOVE`, `cui.INPUT_MOUSE_BUTTON`, `cui.INPUT_MOUSE_LEAVE`, `cui.INPUT_SCROLL`, `cui.INPUT_KEY`, `cui.INPUT_TEXT`, `cui.INPUT_FOCUS`, `cui.INPUT_TOUCH`, `cui.INPUT_TOUCH_MOVE`

## Job status

A CI/CD run: stages left to right, each a column of jobs with their status and duration. A stage's header sums up its jobs (failed, running, passed). Running jobs spin. Click a job to get its index (open its log). Below 560 points the stages stack top to bottom.

`cui.JOB_PENDING`, `cui.JOB_RUNNING`, `cui.JOB_PASSED`, `cui.JOB_FAILED`, `cui.JOB_SKIPPED`, `cui.JOB_CANCELED`

## Justify

`cui.JUSTIFY_START`, `cui.JUSTIFY_CENTER`, `cui.JUSTIFY_END`, `cui.JUSTIFY_BETWEEN`, `cui.JUSTIFY_AROUND`

## Key

`cui.KEY_NONE`, `cui.KEY_TAB`, `cui.KEY_ENTER`, `cui.KEY_ESCAPE`, `cui.KEY_BACKSPACE`, `cui.KEY_DELETE`, `cui.KEY_SPACE`, `cui.KEY_LEFT`, `cui.KEY_RIGHT`, `cui.KEY_UP`, `cui.KEY_DOWN`, `cui.KEY_HOME`, `cui.KEY_END`, `cui.KEY_PAGE_UP`, `cui.KEY_PAGE_DOWN`, `cui.KEY_A`, `cui.KEY_B`, `cui.KEY_C`, `cui.KEY_D`, `cui.KEY_E`, `cui.KEY_F`, `cui.KEY_G`, `cui.KEY_H`, `cui.KEY_I`, `cui.KEY_J`, `cui.KEY_K`, `cui.KEY_L`, `cui.KEY_M`, `cui.KEY_N`, `cui.KEY_O`, `cui.KEY_P`, `cui.KEY_Q`, `cui.KEY_R`, `cui.KEY_S`, `cui.KEY_T`, `cui.KEY_U`, `cui.KEY_V`, `cui.KEY_W`, `cui.KEY_X`, `cui.KEY_Y`, `cui.KEY_Z`, `cui.KEY_0`, `cui.KEY_1`, `cui.KEY_2`, `cui.KEY_3`, `cui.KEY_4`, `cui.KEY_5`, `cui.KEY_6`, `cui.KEY_7`, `cui.KEY_8`, `cui.KEY_9`, `cui.KEY_MINUS`, `cui.KEY_EQUAL`, `cui.KEY_COMMA`, `cui.KEY_PERIOD`, `cui.KEY_SLASH`, `cui.KEY_F1`, `cui.KEY_F2`, `cui.KEY_F3`, `cui.KEY_F4`, `cui.KEY_F5`, `cui.KEY_F6`, `cui.KEY_F7`, `cui.KEY_F8`, `cui.KEY_F9`, `cui.KEY_F10`, `cui.KEY_F11`, `cui.KEY_F12`, `cui.KEY_LEFT_BRACKET`, `cui.KEY_RIGHT_BRACKET`, `cui.KEY_SEMICOLON`, `cui.KEY_APOSTROPHE`, `cui.KEY_BACKSLASH`, `cui.KEY_GRAVE`, `cui.KEY_COUNT`

## Loader style

`cui.LOADER_DOTS`, `cui.LOADER_BARS`, `cui.LOADER_PULSE`, `cui.LOADER_ORBIT`, `cui.LOADER_GRID`

## Log level

Log console. The app owns the storage: give cui\_log\_init an array of line records and a byte buffer for the text. Appending never allocates; when either is full the oldest lines are dropped (a ring buffer). Lines longer than the text buffer are cut to fit.

Each append is one line: a trailing newline is dropped and other control characters show as spaces. The view keeps its own filter, search, follow and selection state (a small index of the matching lines, at most one entry per line slot, freed with the context).

`cui.LOG_TRACE`, `cui.LOG_DEBUG`, `cui.LOG_INFO`, `cui.LOG_WARN`, `cui.LOG_ERROR`, `cui.LOG_LEVEL_COUNT`

## Mod

| Constant | Description |
|---|---|
| `cui.MOD_SHIFT` |  |
| `cui.MOD_CTRL` |  |
| `cui.MOD_ALT` |  |
| `cui.MOD_SUPER` | Command on macOS, Windows key elsewhere |

## Mouse button

`cui.MOUSE_LEFT`, `cui.MOUSE_RIGHT`, `cui.MOUSE_MIDDLE`

## Placement

`cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT`, `cui.PLACE_LEFT`

## Query type

Conditions joined by "all" or "any", in groups you can nest: the filter of an issue tracker, a log search or a database view. You own the nodes, in order, each with its depth: node 0 is the outer group (made for you when count is 0). A rule picks a field, an operator for the field's type and a value; a group picks all or any. Returns true when anything changed. `cui.query_text` writes the query as a sentence, `cui.query_match` tests a record against it.

`cui.QUERY_TEXT`, `cui.QUERY_NUMBER`, `cui.QUERY_CHOICE`, `cui.QUERY_BOOL`

## Renderer kind

| Constant | Description |
|---|---|
| `cui.RENDERER_AUTO` | OpenGL, or software when there is no GPU (CPU-drawn OpenGL, X11 and Win32) |
| `cui.RENDERER_OPENGL` |  |
| `cui.RENDERER_SOFTWARE` |  |
| `cui.RENDERER_GPU` | the platform's GPU renderer, in builds that have it: Direct3D 12 on Windows (CUI\_D3D12), Vulkan on Linux (CUI\_VULKAN), Metal on macOS (CUI\_METAL). Also CUI\_RENDERER=gpu, or its name |

## Severity

Compiler and linter diagnostics, grouped by file: errors, warnings, notes and hints with their position, source and code. Toggles above filter by severity (with counts) and a field filters by text. A file's header folds its group. Up and Down move the selection, Left and Right fold and unfold, Enter or a double-click reports `activated` (open the file there). Only the rows in view are built, so thousands of diagnostics stay fast. The array needs to be valid only during the call.

`cui.SEVERITY_ERROR`, `cui.SEVERITY_WARNING`, `cui.SEVERITY_INFO`, `cui.SEVERITY_HINT`

## Side

`cui.SIDE_RIGHT`, `cui.SIDE_LEFT`, `cui.SIDE_BOTTOM`, `cui.SIDE_TOP`

## Size kind

`cui.SIZE_FIT`, `cui.SIZE_GROW`, `cui.SIZE_FIXED`, `cui.SIZE_PERCENT`

## Spinner style

Spinner: says that something is happening, for as long as you call it. `size` is its height in points (20 when 0). The default style is a ring with a sweeping arc that holds still with reduced motion. The other styles are drawn in dots on an 8x8 ordered dither, one point a dot below 32 points tall and two from there, and each fits a kind of wait.

A dither spinner asks for a frame only when its dots move (12 to 30 times a second by style) and only while it is on screen; reduced motion holds each style on a still frame.

| Constant | Description |
|---|---|
| `cui.SPINNER_ARC` | a ring with an arc sweeping round it |
| `cui.SPINNER_COMET` | a ring of dots with a head and a tail that thins out dot by dot |
| `cui.SPINNER_DOT_MATRIX` | a 5x5 grid of dots with a wave running through it, for dense layouts |
| `cui.SPINNER_FILL_DRAIN` | a tile that fills from the bottom, then dissolves: a step of a job |
| `cui.SPINNER_RADAR` | a sweep round a dial; points light up as it passes: searching, scanning |
| `cui.SPINNER_RIPPLE` | rings spreading from a dot: connecting, pairing, waiting for the other side |
| `cui.SPINNER_UPLOAD` | chevrons streaming up: sending |
| `cui.SPINNER_DOWNLOAD` | chevrons streaming down: receiving |
| `cui.SPINNER_TRANSFER` | both, side by side: syncing both ways |
| `cui.SPINNER_ORBIT` | two dots circling, their trails dissolving: syncing |
| `cui.SPINNER_BOUNCE` | three bouncing dots with short trails: typing, a chat reply |
| `cui.SPINNER_SCAN` | a scan line reading a page: indexing, importing |
| `cui.SPINNER_PULSE` | a soft disc breathing in density: recording, live |
| `cui.SPINNER_SPIRAL` | three arms turning: a long, calm background wait |
| `cui.SPINNER_PLASMA` | slow moving noise in a tile: generating an image or audio |

## Status

Button that shows the result of the work it started: idle, a spinner while busy, then a check (or an error) that settles back. Width morphs smoothly between the states. Returns true when clicked while idle.

`cui.STATUS_IDLE`, `cui.STATUS_BUSY`, `cui.STATUS_SUCCESS`, `cui.STATUS_ERROR`

## Sw format

| Constant | Description |
|---|---|
| `cui.SW_RGBA` | bytes R, G, B, A in memory |
| `cui.SW_BGRA` | bytes B, G, R, A in memory (Win32 DIBs, X11, Cairo) |

## Tabs variant

`cui.TABS_UNDERLINE`, `cui.TABS_PILL`

## Tag status

Status tag: an icon, a label and a fill tinted by the state, for a table cell, a card header or a group of tags. "In progress" turns its dashed ring slowly (it holds still with reduced motion). A None label shows the state's English name.

| Constant | Description |
|---|---|
| `cui.TAG_PENDING` |  |
| `cui.TAG_IN_PROGRESS` |  |
| `cui.TAG_SUBMITTED` |  |
| `cui.TAG_IN_REVIEW` |  |
| `cui.TAG_SUCCESS` |  |
| `cui.TAG_FAILED` |  |
| `cui.TAG_EXPIRED` |  |
| `cui.TAG_CUSTOM` | your `icon` and `tone` only |

## Task status

Tool call: a compact row with the tool, a detail and its status; opens to show the input and the output (shown as JSON when they parse).

`cui.TASK_PENDING`, `cui.TASK_RUNNING`, `cui.TASK_DONE`, `cui.TASK_FAILED`, `cui.TASK_SKIPPED`

## Text align

`cui.TEXT_START`, `cui.TEXT_CENTER`, `cui.TEXT_RIGHT`, `cui.TEXT_LEFT`, `cui.TEXT_END`

## Texture format

`cui.TEXTURE_R8`, `cui.TEXTURE_RGBA8`

## Theme mode

`cui.THEME_LIGHT`, `cui.THEME_DARK`

## Timeline ruler

Timeline editor (dope sheet): a track list on the left, a time ruler on top and a row per track with its keys (and clips, for video and audio tracks). You own the tracks, their keys and clips, the playhead time and the selection; the editor edits them in place and reports what it did.

Keys are curve keys (x is the time in seconds, y the value), so a track's array goes straight into `ui.curve_editor` and `cui.curve_eval`; the mode sets the mark: a diamond for SMOOTH and FREE, a circle for LINEAR, a square for STEP. Keys stay sorted by time and inside start..end. A track whose next tracks are deeper is a group: a chevron collapses it and its row shows its tracks' keys as small marks. Only the rows in view are visited and only the keys in view are searched (binary searches), so thousands of tracks stay fast.

Mouse: click the ruler or drag in it to scrub (snapped to frames); click a key to select it, Shift+click adds, Ctrl+click toggles; drag in empty space for a box selection (Shift or Ctrl adds to the selection); drag selected keys to move them, by whole frames (hold Shift to move freely); double-click a row to add a key there (on the curve, so the motion is kept); drag a clip to move it, its ends to trim it; click a track name to select its keys. Wheel scrolls the track list or overflowing rows. On the time ruler or when all rows fit in the plot, it zooms at the pointer. Ctrl/Cmd+vertical wheel zooms anywhere, Shift+wheel or sideways scroll pans time, and a middle-button drag pans both ways. Hovering a key shows its time and value. Keys when focused: Left/Right step the playhead a frame (Shift: 10), Alt+Left/Right move the selected keys a frame (Shift: 10), Up/Down jump to the previous/next key, Home/End to the start/end, Space reports a play request, Delete or Backspace removes the selected keys and clips, Ctrl+A selects every key on the visible tracks, Esc clears the selection, F fits the whole sequence (animated, snaps with reduced motion), + and - zoom around the playhead. The view follows the playhead when it leaves the view.

| Constant | Description |
|---|---|
| `cui.TIMELINE_FRAMES` | frame numbers |
| `cui.TIMELINE_SECONDS` | 1.5 s |
| `cui.TIMELINE_TIMECODE` | minutes:seconds:frames (hours too past an hour) |

## Title bar hit

For a platform layer whose window\_frame hook returns true: what the last frame's `ui.title_bar` has at x, y (window points). `cui.TITLE_BAR_CAPTION` moves the window: the bar's empty space and its title. `cui.TITLE_BAR_MAXIMIZE` is the maximize button, where Windows 11 offers its snap layouts. `cui.TITLE_BAR_NONE` is everything else: the controls, a popup or a dialog over the bar, any point while a control is being dragged, and every point of a frame without a title bar.

`cui.TITLE_BAR_NONE`, `cui.TITLE_BAR_CAPTION`, `cui.TITLE_BAR_MAXIMIZE`

## Token

Semantic colors. Use these instead of raw colors so your UI follows the theme (light/dark) and the accent. They can go anywhere a Color goes.

`cui.TOKEN_NONE`, `cui.TOKEN_BACKGROUND`, `cui.TOKEN_SURFACE`, `cui.TOKEN_SURFACE_RAISED`, `cui.TOKEN_SURFACE_MUTED`, `cui.TOKEN_FOREGROUND`, `cui.TOKEN_TEXT_SECONDARY`, `cui.TOKEN_TEXT_MUTED`, `cui.TOKEN_BORDER`, `cui.TOKEN_BORDER_SUBTLE`, `cui.TOKEN_BORDER_STRONG`, `cui.TOKEN_ACCENT`, `cui.TOKEN_ACCENT_STRONG`, `cui.TOKEN_ACCENT_SUBTLE`, `cui.TOKEN_ACCENT_FOREGROUND`, `cui.TOKEN_SUCCESS`, `cui.TOKEN_WARNING`, `cui.TOKEN_DANGER`, `cui.TOKEN_INFO`, `cui.TOKEN_CONTROL_ON`, `cui.TOKEN_CONTROL_GLYPH`, `cui.TOKEN_CONTROL_TRACK`, `cui.TOKEN_CONTROL_TRACK_HOVER`, `cui.TOKEN_CONTROL_THUMB`, `cui.TOKEN_CONTROL_THUMB_ON`, `cui.TOKEN_HOVER`, `cui.TOKEN_ACTIVE`, `cui.TOKEN_SCRIM`, `cui.TOKEN_FOCUS_RING`, `cui.TOKEN_SERIES_1`, `cui.TOKEN_SERIES_2`, `cui.TOKEN_SERIES_3`, `cui.TOKEN_SERIES_4`, `cui.TOKEN_SERIES_5`, `cui.TOKEN_SERIES_6`, `cui.TOKEN_COUNT`

## Tone

`cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE`, `cui.TONE_ACCENT`

## Toolbar style

Toolbar: a row of compact icon buttons, toggles, separators and small text buttons. Icon only buttons show their tooltip as their name. Items that do not fit collapse, from the end, into a "more" menu; an item chosen there returns true on the next frame. Tab moves through the items.

The grouped style puts groups of items on raised wells inside one muted pill, with an optional inset radio set and a filled primary action at the end; the floating style is one bordered pill for bars that sit over content (a format bar, the actions under an image). Both are as wide as their items and measure the room their parent gives them for the overflow.

| Constant | Description |
|---|---|
| `cui.TOOLBAR_PLAIN` | a strip as wide as its parent, with a hairline under it |
| `cui.TOOLBAR_GROUPED` | raised groups inside one muted pill |
| `cui.TOOLBAR_FLOATING` | one bordered surface pill |

## Voice owner

`cui.VOICE_YOU`, `cui.VOICE_REPLY`

## Voice state

What a voice conversation is doing, for the voice session's label (and the voice orb, which shows the first four).

`cui.VOICE_IDLE`, `cui.VOICE_LISTENING`, `cui.VOICE_THINKING`, `cui.VOICE_SPEAKING`, `cui.VOICE_MUTED`

## Window backdrop

The material behind the window. A backend maps these roles to its native material: a window, sidebar or popover material, a blur behind the window, or a translucent background. A backend that cannot provide one leaves the window opaque. The background is transparent where the material shows; the components stay opaque. On Win32, the software composition path keeps the native frame. On the layered fallback, translucency and always-on blur have no system title bar, border or shadow. Set custom\_title\_bar and draw `ui.title_bar` for a title bar there.

| Constant | Description |
|---|---|
| `cui.BACKDROP_NONE` | an opaque window, the default |
| `cui.BACKDROP_TRANSLUCENT` | the desktop shows through the background; `App.set_backdrop_opacity` sets how much |
| `cui.BACKDROP_BLUR` | a blur behind the window, following window focus |
| `cui.BACKDROP_BLUR_ALWAYS` | a blur that stays when the window is not focused |
| `cui.BACKDROP_WINDOW` | the window material: Mica, or window vibrancy |
| `cui.BACKDROP_SIDEBAR` | the sidebar or tabbed variant: Mica Alt, or sidebar vibrancy |
| `cui.BACKDROP_POPOVER` | the transient variant: desktop Acrylic, or popover vibrancy |

## Window button

The window buttons of `ui.title_bar`, as cui\_platform\_iface.window\_button receives them.

`cui.WINDOW_BUTTON_MINIMIZE`, `cui.WINDOW_BUTTON_MAXIMIZE`, `cui.WINDOW_BUTTON_RESTORE`, `cui.WINDOW_BUTTON_CLOSE`

## Window state

How the window is shown.

`cui.WINDOW_NORMAL`, `cui.WINDOW_MAXIMIZED`, `cui.WINDOW_MINIMIZED`, `cui.WINDOW_FULLSCREEN`

## Font

| Constant | Description |
|---|---|
| `cui.FONT_BODY` | Inter Regular |
| `cui.FONT_MEDIUM` | Inter Medium |
| `cui.FONT_DISPLAY` | Geist Medium, for headings 28pt and up |
| `cui.FONT_MONO` | Geist Mono |
| `cui.FONT_ICONS` | Lucide icons |

## Input results

`cui.CHANGED`, `cui.SUBMITTED`, `cui.FOCUSED`, `cui.BLURRED`

## Tour

`cui.TOUR_NONE`, `cui.TOUR_NEXT`, `cui.TOUR_BACK`, `cui.TOUR_DONE`, `cui.TOUR_SKIPPED`

## Tree

| Constant | Description |
|---|---|
| `cui.TREE_HAS_CHILDREN` | shows a chevron before its children are loaded |
| `cui.TREE_OPEN` | expanded (the table toggles it) |
| `cui.TREE_SELECTED` | the table sets and clears it |
| `cui.TREE_LOADING` | children pending: an open node shows a spinner row; clear it when loaded |

## Tree drop

where dropped nodes go, next to a target node

`cui.TREE_DROP_BEFORE`, `cui.TREE_DROP_INSIDE`, `cui.TREE_DROP_AFTER`

## Diff ignore

flags

`cui.DIFF_IGNORE_EOL`

## Comment

`cui.COMMENT_LIKE`, `cui.COMMENT_REPLY`

## Player

`cui.PLAYER_TOGGLE`, `cui.PLAYER_PREV`, `cui.PLAYER_NEXT`, `cui.PLAYER_SEEK`, `cui.PLAYER_SPEED`

## Response

`cui.RESPONSE_COPY`, `cui.RESPONSE_REGENERATE`, `cui.RESPONSE_UP`, `cui.RESPONSE_DOWN`, `cui.RESPONSE_SHARE`

## Composer

`cui.COMPOSER_SEND`, `cui.COMPOSER_STOP`, `cui.COMPOSER_ATTACH`, `cui.COMPOSER_REMOVE`, `cui.COMPOSER_MODEL`, `cui.COMPOSER_RECORD`, `cui.COMPOSER_CANCEL`, `cui.COMPOSER_VOICE`

## Voice session

`cui.VOICE_SESSION_MUTE`, `cui.VOICE_SESSION_END`

## Well

the value changed; the action button was pressed

`cui.WELL_CHANGED`, `cui.WELL_ACTION`

## Regex

`cui.REGEX_ICASE`, `cui.REGEX_MULTILINE`, `cui.REGEX_DOTALL`

## Format

| Constant | Description |
|---|---|
| `cui.FORMAT_CHANGED` | a field of the format changed |
| `cui.FORMAT_LINK` | the link button was clicked |
| `cui.FORMAT_DELETE` | delete was confirmed |
| `cui.FORMAT_MORE` | the "..." button was clicked |

## Canvas

| Constant | Description |
|---|---|
| `cui.CANVAS_ZOOMED` | the zoom changed (in, out, reset or fit) |
| `cui.CANVAS_FIT` | fit was clicked |
| `cui.CANVAS_TOGGLED` | a toggle flipped |

## Selection

`cui.SELECTION_NONE`, `cui.SELECTION_CLEARED`

## Shade

| Constant | Description |
|---|---|
| `cui.SHADE_TEXT` |  |
| `cui.SHADE_RRECT` |  |
| `cui.SHADE_SHADOW` |  |
| `cui.SHADE_IMAGE` |  |
| `cui.SHADE_SOLID` |  |
| `cui.SHADE_DITHER` | ordered dither: dots of border\_color where border &lt;= threshold(u, v) &lt; color.a |

## Theme colors

`cui.COLOR_BACKGROUND`, `cui.COLOR_SURFACE`, `cui.COLOR_SURFACE_RAISED`, `cui.COLOR_SURFACE_MUTED`, `cui.COLOR_FOREGROUND`, `cui.COLOR_TEXT_SECONDARY`, `cui.COLOR_TEXT_MUTED`, `cui.COLOR_BORDER`, `cui.COLOR_BORDER_SUBTLE`, `cui.COLOR_BORDER_STRONG`, `cui.COLOR_ACCENT`, `cui.COLOR_ACCENT_STRONG`, `cui.COLOR_ACCENT_SUBTLE`, `cui.COLOR_ACCENT_FOREGROUND`, `cui.COLOR_SUCCESS`, `cui.COLOR_WARNING`, `cui.COLOR_DANGER`, `cui.COLOR_INFO`, `cui.COLOR_HOVER`, `cui.COLOR_SCRIM`

## Icons

[Lucide](https://lucide.dev/icons/) icons, as strings.

`cui.ICON_CHECK`, `cui.ICON_X`, `cui.ICON_PLUS`, `cui.ICON_MINUS`, `cui.ICON_CHEVRON_DOWN`, `cui.ICON_CHEVRON_UP`, `cui.ICON_CHEVRON_LEFT`, `cui.ICON_CHEVRON_RIGHT`, `cui.ICON_CHEVRONS_UP_DOWN`, `cui.ICON_CHEVRONS_LEFT`, `cui.ICON_CHEVRONS_RIGHT`, `cui.ICON_SEARCH`, `cui.ICON_SETTINGS`, `cui.ICON_USER`, `cui.ICON_USERS`, `cui.ICON_HOUSE`, `cui.ICON_BELL`, `cui.ICON_MAIL`, `cui.ICON_CALENDAR`, `cui.ICON_CLOCK`, `cui.ICON_TRASH_2`, `cui.ICON_PENCIL`, `cui.ICON_COPY`, `cui.ICON_CHECK_CHECK`, `cui.ICON_EYE`, `cui.ICON_EYE_OFF`, `cui.ICON_LOCK`, `cui.ICON_UNLOCK`, `cui.ICON_STAR`, `cui.ICON_HEART`, `cui.ICON_INFO`, `cui.ICON_CIRCLE_ALERT`, `cui.ICON_TRIANGLE_ALERT`, `cui.ICON_CIRCLE_CHECK`, `cui.ICON_CIRCLE_X`, `cui.ICON_CIRCLE_HELP`, `cui.ICON_ELLIPSIS`, `cui.ICON_ELLIPSIS_VERTICAL`, `cui.ICON_MENU`, `cui.ICON_PANEL_LEFT`, `cui.ICON_SUN`, `cui.ICON_MOON`, `cui.ICON_MONITOR`, `cui.ICON_DOWNLOAD`, `cui.ICON_UPLOAD`, `cui.ICON_FILE`, `cui.ICON_FOLDER`, `cui.ICON_FOLDER_OPEN`, `cui.ICON_IMAGE`, `cui.ICON_LINK`, `cui.ICON_EXTERNAL_LINK`, `cui.ICON_LOG_OUT`, `cui.ICON_LOG_IN`, `cui.ICON_ARROW_RIGHT`, `cui.ICON_ARROW_LEFT`, `cui.ICON_ARROW_UP`, `cui.ICON_ARROW_DOWN`, `cui.ICON_ARROW_UP_RIGHT`, `cui.ICON_REFRESH_CW`, `cui.ICON_ROTATE_CCW`, `cui.ICON_FILTER`, `cui.ICON_SLIDERS_HORIZONTAL`, `cui.ICON_GRIP_VERTICAL`, `cui.ICON_LAYOUT_DASHBOARD`, `cui.ICON_CHART_BAR`, `cui.ICON_CHART_LINE`, `cui.ICON_CHART_PIE`, `cui.ICON_INBOX`, `cui.ICON_SEND`, `cui.ICON_MESSAGE_SQUARE`, `cui.ICON_BOOKMARK`, `cui.ICON_TAG`, `cui.ICON_ZAP`, `cui.ICON_SPARKLES`, `cui.ICON_SHIELD`, `cui.ICON_CREDIT_CARD`, `cui.ICON_GLOBE`, `cui.ICON_MAP_PIN`, `cui.ICON_PHONE`, `cui.ICON_PLAY`, `cui.ICON_PAUSE`, `cui.ICON_SQUARE_TERMINAL`, `cui.ICON_CODE`, `cui.ICON_TERMINAL`, `cui.ICON_COMMAND`, `cui.ICON_KEYBOARD`, `cui.ICON_SAVE`, `cui.ICON_SHARE_2`, `cui.ICON_CLOUD`, `cui.ICON_DATABASE`, `cui.ICON_SERVER`, `cui.ICON_CPU`, `cui.ICON_WIFI`, `cui.ICON_BATTERY`, `cui.ICON_VOLUME_2`, `cui.ICON_VOLUME_X`, `cui.ICON_MIC`, `cui.ICON_CAMERA`, `cui.ICON_VIDEO`, `cui.ICON_MUSIC`, `cui.ICON_PALETTE`, `cui.ICON_TYPE`, `cui.ICON_BOLD`, `cui.ICON_ITALIC`, `cui.ICON_UNDERLINE`, `cui.ICON_ALIGN_LEFT`, `cui.ICON_LIST`, `cui.ICON_LIST_CHECKS`, `cui.ICON_GRID_3X3`, `cui.ICON_MAXIMIZE_2`, `cui.ICON_MINIMIZE_2`, `cui.ICON_MOVE`, `cui.ICON_ZOOM_IN`, `cui.ICON_ZOOM_OUT`, `cui.ICON_UNDO_2`, `cui.ICON_REDO_2`, `cui.ICON_LOADER_CIRCLE`, `cui.ICON_CIRCLE_DOT`, `cui.ICON_DOT`, `cui.ICON_PLUS_CIRCLE`, `cui.ICON_PACKAGE`, `cui.ICON_BOX`, `cui.ICON_LAYERS`, `cui.ICON_GIT_BRANCH`, `cui.ICON_ACTIVITY`, `cui.ICON_TRENDING_UP`, `cui.ICON_TRENDING_DOWN`, `cui.ICON_DOLLAR_SIGN`, `cui.ICON_SHOPPING_CART`, `cui.ICON_WALLET`, `cui.ICON_BRIEFCASE`, `cui.ICON_BUILDING_2`, `cui.ICON_FLAG`, `cui.ICON_GIFT`, `cui.ICON_AWARD`, `cui.ICON_THUMBS_UP`, `cui.ICON_THUMBS_DOWN`, `cui.ICON_SMILE`, `cui.ICON_AT_SIGN`, `cui.ICON_HASH`, `cui.ICON_PERCENT`, `cui.ICON_PAPERCLIP`, `cui.ICON_PRINTER`, `cui.ICON_SCISSORS`, `cui.ICON_CLIPBOARD`, `cui.ICON_FILE_TEXT`, `cui.ICON_NOTEBOOK_PEN`, `cui.ICON_SQUARE_PEN`, `cui.ICON_BADGE_CHECK`, `cui.ICON_CIRCLE_USER`, `cui.ICON_USER_PLUS`, `cui.ICON_KEY_ROUND`, `cui.ICON_FINGERPRINT`, `cui.ICON_BUG`, `cui.ICON_ROCKET`, `cui.ICON_TARGET`, `cui.ICON_COMPASS`, `cui.ICON_HISTORY`, `cui.ICON_ARCHIVE`, `cui.ICON_CIRCLE`, `cui.ICON_SQUARE_CHECK`, `cui.ICON_SQUARE`, `cui.ICON_SKIP_BACK`, `cui.ICON_SKIP_FORWARD`, `cui.ICON_SHUFFLE`, `cui.ICON_REPEAT`, `cui.ICON_RADIO`, `cui.ICON_AUDIO_LINES`
