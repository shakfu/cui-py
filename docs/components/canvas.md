# Canvas and bars

## <a id="canvas-controls"></a>Canvas controls

A floating rail of zoom controls over a canvas: zoom in, the zoom as a percentage that resets to 100%, zoom out, fit, and toggles of your own.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/canvas-controls-dark.png"><img src="img/canvas-controls-light.png" alt="Canvas controls" width="480"></picture>

```python
import cui

view = cui.NodeView(0, 0, 1)


def build(ui: cui.Context) -> None:
    global view
    with ui.node_editor("graph", view, height=cui.FILL) as editor:
        if editor:
            with ui.node(1, 60, 80, "Image"):
                ui.node_output(11, "Color")
    view = editor.view
    _, view = ui.canvas_controls("zoom", view, content=cui.Rect(0, 0, 800, 600))


cui.App("Canvas controls", 480, 280).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/canvas-controls)

### <a id="canvas_controls"></a>`canvas_controls`

```python
ui.canvas_controls(id: str, view: NodeView, *, ...) -> tuple[int, NodeView]
```

Returns `cui.CANVAS`\_\* flags.

Returns `(changed, view)`.

Records: [`NodeView`](../reference/records.md#nodeview)

| Option | Type | Description |
|---|---|---|
| `steps` | `Sequence[float]` | Zoom presets, ascending; `None`: 0.25 0.33 0.5 0.67 0.8 1 1.25 1.5 2 3 4 |
| `content` | `RectLike` | The content's bounds in canvas points, for fit; empty: fit is only reported |
| `no_fit` | `bool` | Leaves out the fit button |
| `start_side` | `bool` | The rail sits at the start edge (left, or right in a right-to-left interface) |

## <a id="format-bar"></a>Format bar

A floating bar that edits the format of a text selection: color, bold, underline, link, the text style, alignment, lists and delete.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/format-bar-dark.png"><img src="img/format-bar-light.png" alt="Format bar" width="640"></picture>

```python
import cui

style = cui.TextFormat(bold=True, style=3, size=16)


def build(ui: cui.Context) -> None:
    global style
    with ui.column(pad=20, gap=12):
        action, style = ui.format_bar("format", style)
        if action & cui.FORMAT_DELETE:
            ui.toast("Deleted")


cui.App("Format bar", 640, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/format-bar)

### <a id="format_bar"></a>`format_bar`

```python
ui.format_bar(id: str, format: TextFormat, *, ...) -> tuple[int, TextFormat]
```

Returns `cui.FORMAT`\_\* flags.

Returns `(changed, format)`.

Records: [`TextFormat`](../reference/records.md#textformat), [`TextStyle`](../reference/records.md#textstyle)

| Option | Type | Description |
|---|---|---|
| `styles` | `Sequence[TextStyle]` | `None`: Header, Title, Subtitle and Normal text |
| `colors` | `Sequence[int]` | The color grid; `None`: eight tones, the text color first |
| `footer` | `str` | A muted line under the styles, default "Text options"; "" leaves it out |
| `footer_keys` | `str` | Keycaps beside it, default "Ctrl Alt 0" ("" for none); a hint, the shortcut is yours |
| `delete_question` | `str` | Default "Delete this text?" |
| `no_delete` | `bool` | Leaves out the delete button |
| `no_more` | `bool` | Leaves out the "..." button |

## <a id="grouped-toolbar"></a>Grouped toolbar

A toolbar whose items sit in raised groups inside one pill, with an inset set of modes and a filled primary action at the end.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/grouped-toolbar-dark.png"><img src="img/grouped-toolbar-light.png" alt="Grouped toolbar" width="640"></picture>

```python
import cui

mode = 0
bold = cui.Ref(True)


def build(ui: cui.Context) -> None:
    global mode
    with ui.column(pad=20, gap=12):
        with ui.toolbar("edit", style=cui.TOOLBAR_GROUPED):
            with ui.toolbar_group():
                ui.toolbar_button(cui.ICON_UNDO_2, tooltip="Undo")
                ui.toolbar_button(cui.ICON_BOLD, tooltip="Bold", toggle=bold)
                ui.toolbar_button(cui.ICON_PALETTE, tooltip="Color")
                ui.flyout_mark()
            with ui.toolbar_group():
                icons = [cui.ICON_TARGET, cui.ICON_MOVE, cui.ICON_PENCIL]
                _, mode = ui.toolbar_radio(
                    "mode", icons, mode, labels=["Select", "Pan", "Draw"]
                )
            if ui.toolbar_primary(cui.ICON_PLAY, tooltip="Run"):
                ui.toast("Running")


cui.App("Grouped toolbar", 640, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/grouped-toolbar)

### <a id="toolbar_group"></a>`toolbar_group`

```python
ui.toolbar_group() -> ToolbarGroupScope
```

A group of items: a raised well in the grouped style, set apart by separators in the others.

Use it in a `with` statement.

### <a id="toolbar_button"></a>`toolbar_button`

```python
ui.toolbar_button(icon: str, *, ...) -> bool
```

One icon button of a toolbar. True when clicked.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Text on the button (icon may be None); also its name in the overflow menu |
| `tooltip` | `str` | The name of an icon only button |
| `shortcut` | `str` | Shown in the tooltip, e.g. "Ctrl B" |
| `toggle` | `Ref[bool]` | Toggle button: flipped on click, shown pressed while true |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `tone` | `int` | Icon and label color: always on a plain button (`cui.TONE_DANGER` for delete), only while on for a toggle |
| `flyout` | `bool` | The corner mark that says the button opens more options (`ui.flyout_mark`) |

### <a id="toolbar_radio"></a>`toolbar_radio`

```python
ui.toolbar_radio(id: str, icons: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

An inset set of icons of which one is on, like a segmented control. Left and Right move the choice. Returns true when index changed. In the overflow menu each icon is an item named by its label.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `labels` | `Sequence[str]` | A name for each icon, for the overflow menu; `None` leaves them unnamed |

### <a id="toolbar_primary"></a>`toolbar_primary`

```python
ui.toolbar_primary(icon: str, *, ...) -> bool
```

The main action at the end of a grouped toolbar: a larger button filled with the text color.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Text on the button (icon may be None); also its name in the overflow menu |
| `tooltip` | `str` | The name of an icon only button |
| `shortcut` | `str` | Shown in the tooltip, e.g. "Ctrl B" |
| `toggle` | `Ref[bool]` | Toggle button: flipped on click, shown pressed while true |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `tone` | `int` | Icon and label color: always on a plain button (`cui.TONE_DANGER` for delete), only while on for a toggle |
| `flyout` | `bool` | The corner mark that says the button opens more options (`ui.flyout_mark`) |

### <a id="flyout_mark"></a>`flyout_mark`

```python
ui.flyout_mark() -> None
```

A small triangle in the corner of the previous component (at the end side) that says it opens a flyout or a menu. Any button can take it.

## <a id="live-cursors"></a>Live cursors

Other people's pointers over a canvas, each an arrow in their color with a name flag and an optional chat bubble, gliding to each new position; with a presence pill and a selection ring.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/live-cursors-dark.png"><img src="img/live-cursors-light.png" alt="Live cursors" width="560"></picture>

```python
import cui

people = [
    cui.LiveUser("Ada", tone=cui.TONE_ACCENT, x=60, y=130, says="Look here"),
    cui.LiveUser("Grace", tone=cui.TONE_SUCCESS, x=330, y=110, speaking=True),
]
view = cui.NodeView(0, 0, 1)


def build(ui: cui.Context) -> None:
    global view
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12):
            ui.presence_pill("here", people)
            ui.button("Shared button")
            ui.selection_ring(cui.COLOR_SUCCESS, name="Grace")
        with ui.node_editor("canvas", view, height=220) as editor:
            if editor:
                with ui.node(1, 60, 40, "Image"):
                    ui.node_output(11, "Color")
        view = editor.view
        ui.live_cursors("cursors", people, view=view)


cui.App("Live cursors", 560, 320).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/live-cursors)

### <a id="live_cursors"></a>`live_cursors`

```python
ui.live_cursors(id: str, users: Sequence[LiveUser], *, ...) -> None
```

The pointers of other users, drawn over the previous component and clipped to it.

Records: [`LiveUser`](../reference/records.md#liveuser), [`NodeView`](../reference/records.md#nodeview)

| Option | Type | Description |
|---|---|---|
| `view` | `NodeView` | Positions are canvas points under this pan and zoom; `None`: points in the component |
| `no_glide` | `bool` | Jump to each new position |

### <a id="presence_pill"></a>`presence_pill`

```python
ui.presence_pill(id: str, users: Sequence[LiveUser], *, ...) -> None
```

Presence pill: who is here, as overlapping avatars in their colors. Whoever is speaking gets a ring, and the pill shows moving level bars and their name.

Records: [`LiveUser`](../reference/records.md#liveuser)

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Avatar size, default 26 |
| `max_visible` | `int` | Default 5; the rest become "+n" |

### <a id="selection_ring"></a>`selection_ring`

```python
ui.selection_ring(color: ColorLike, *, ...) -> None
```

Selection ring: a ring in someone's color around the previous component, for "this item is selected by Kate", with an optional name flag on its corner.

| Option | Type | Description |
|---|---|---|
| `name` | `str` | A small flag at the top end corner; `None` for none |
| `radius` | `float` | The ring's corner radius; 0 follows the component's corners |

## <a id="result-card"></a>Result card

A picture with rounded corners, a status chip, and a title and caption on a fade at the bottom, with its actions in a floating toolbar under it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/result-card-dark.png"><img src="img/result-card-light.png" alt="Result card" width="340"></picture>

```python
import cui

pixels = bytes(
    v for y in range(64) for x in range(96) for v in (x * 2, 120, y * 3, 255)
)
image = 0
scale = 0


def build(ui: cui.Context) -> None:
    global image, scale
    with ui.column(pad=20, gap=12):
        if not image:
            image = ui.image_create(96, 64, pixels)
        if ui.result_card(
            "sky",
            image,
            "Sky",
            caption="96 x 64",
            badge="New",
            image_w=96,
            image_h=64,
            width=300,
            aspect=0.75,
        ):
            ui.toast("Open")
        with ui.toolbar("result", style=cui.TOOLBAR_FLOATING):
            _, scale = ui.toolbar_cycle(
                "scale", ["1x", "2x", "4x"], scale, tooltip="Scale"
            )
            ui.toolbar_button(cui.ICON_DOWNLOAD, tooltip="Save")


cui.App("Result card", 340, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/result-card)

### <a id="toolbar_cycle"></a>`toolbar_cycle`

```python
ui.toolbar_cycle(id: str, items: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

A small picker that steps through its choices on each click ("1x", "2x", "4x"). Returns true when index changed.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Text on the button (icon may be None); also its name in the overflow menu |
| `tooltip` | `str` | The name of an icon only button |
| `shortcut` | `str` | Shown in the tooltip, e.g. "Ctrl B" |
| `toggle` | `Ref[bool]` | Toggle button: flipped on click, shown pressed while true |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `tone` | `int` | Icon and label color: always on a plain button (`cui.TONE_DANGER` for delete), only while on for a toggle |
| `flyout` | `bool` | The corner mark that says the button opens more options (`ui.flyout_mark`) |

### <a id="result_card"></a>`result_card`

```python
ui.result_card(id: str, image: int, title: str, *, ...) -> bool
```

Result card: a picture with rounded corners, an optional status chip in the top corner, and a title and caption on a soft fade at the bottom, for a render, an export or a generated image. Put its actions under it in a floating toolbar (`ui.toolbar` with `cui.TOOLBAR_FLOATING`, cycle pickers for choices like 2x or PNG). The picture fills the card and is cropped to it. The card is focusable; a click, Enter or Space returns true (open it large).

| Option | Type | Description |
|---|---|---|
| `caption` | `str` | Under the title, wraps |
| `badge` | `str` | The status chip, e.g. "Done in 4.2 s"; `None` for none |
| `badge_tone` | `int` | The chip's dot, default success |
| `image_w` | `int` | The picture's size in pixels, to crop it without stretching; 0: stretched |
| `image_h` | `int` | The picture's size in pixels, to crop it without stretching; 0: stretched |
| `width` | `SizeLike` | Default fill, up to 320 |
| `aspect` | `float` | Height over width, default 1.25 |

## <a id="selection-bar"></a>Selection bar

A floating bar that slides up under a list while something in it is selected, with the count, a clear button and labeled actions.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/selection-bar-dark.png"><img src="img/selection-bar-light.png" alt="Selection bar" width="560"></picture>

```python
import cui

actions = [
    cui.SelectionAction(cui.ICON_ARCHIVE, "Archive"),
    cui.SelectionAction(cui.ICON_TRASH_2, "Delete", cui.TONE_DANGER),
]
selected = cui.Ref([True, True, False])


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        count = sum(selected.value)
        action = ui.selection_bar("bulk", count, actions, selected=selected)
        if action >= 0:
            ui.toast(actions[action].label or "")


cui.App("Selection bar", 560, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/selection-bar)

### <a id="selection_bar"></a>`selection_bar`

```python
ui.selection_bar(id: str, count: int, actions: Sequence[SelectionAction], *, ...) -> int
```

Returns the action picked, `cui.SELECTION_CLEARED` when the clear button or Esc cleared the selection, or `cui.SELECTION_NONE`.

Records: [`SelectionAction`](../reference/records.md#selectionaction)

| Option | Type | Description |
|---|---|---|
| `selected` | `Ref[list[bool]]` | Your flags, one per item: counted, and cleared by the clear button and Esc |
| `count_format` | `str` | Default "%d selected" |
| `anchor` | `int` | The component it sits under; 0: the previous component |
| `no_escape` | `bool` | Esc does not clear |
