# Overlays

## <a id="command-palette"></a>Command palette

A search box over the app's commands, opened with a shortcut.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/command-palette-dark.png"><img src="img/command-palette-light.png" alt="Command palette" width="640"></picture>

```python
import cui

commands = [
    cui.Command("New file", cui.ICON_FILE, "File", "Ctrl N"),
    cui.Command("Save", cui.ICON_SAVE, "File", "Ctrl S"),
    cui.Command("Dark theme", cui.ICON_MOON, "View"),
]
showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        if ui.button("Commands") or ui.shortcut(cui.MOD_PRIMARY, cui.KEY_K):
            showing = True
        chosen, showing = ui.command_palette(showing, commands)
        if chosen >= 0:
            ui.toast(f"Ran {commands[chosen].title}")


cui.App("Command palette", 640, 420).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/command-palette)

### <a id="command_palette"></a>`command_palette`

```python
ui.command_palette(open: bool, commands: Sequence[Command]) -> tuple[int, bool]
```

A command search over the window. Returns the index of the chosen command, or -1.

Returns `(changed, open)`.

Records: [`Command`](../reference/records.md#command)

### <a id="command_palette_query"></a>`command_palette_query`

```python
ui.command_palette_query() -> str | None
```

The text typed into the palette's search field, or "" while it is closed. Call it in the same id scope as `ui.command_palette`; before that call it is the text as of the last frame. The string is the palette's own and changes with its next call.

## <a id="confirm-popover"></a>Confirm popover

A small question anchored to the button that opened it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/confirm-popover-dark.png"><img src="img/confirm-popover-light.png" alt="Confirm popover" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.button("Remove"):
            ui.popover_open("sure")
        if ui.confirm_popover("sure", title="Remove this item?", danger=True):
            ui.toast("Removed")


cui.App("Confirm popover", 420, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/confirm-popover)

### <a id="popover_open"></a>`popover_open`

```python
ui.popover_open(id: str) -> None
```

Open, close, toggle or read a popover by the id it began with, from its id scope. Close, toggle and read also work from inside its block and from the popovers in it; open there opens a popover of that id declared in the block. Once that one exists, all four use it, also while it is closed.

### <a id="confirm_popover"></a>`confirm_popover`

```python
ui.confirm_popover(id: str, *, ...) -> bool
```

A small question anchored to the previous component. `popover_open(id)` opens it. Returns True when confirmed.

| Option | Type | Description |
|---|---|---|
| `title` | `str` | The question, in medium weight at the top, e.g. "Delete this file?" |
| `description` | `str` | A second line of smaller text. |
| `confirm_label` | `str` | Default "Confirm" |
| `cancel_label` | `str` | Default "Cancel" |
| `danger` | `bool` | Drawn in the danger color, for destructive actions. |
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |

## <a id="dialog"></a>Dialog

A modal window for a decision or a short form, which blocks the rest of the app until it is closed.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dialog-dark.png"><img src="img/dialog-light.png" alt="Dialog" width="560"></picture>

```python
import cui

showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        if ui.button("Rename"):
            showing = True
        close = False
        with ui.dialog(
            "Rename the file", showing, description="Choose a new name."
        ) as d:
            if d:
                with ui.dialog_footer():
                    close = ui.button("Cancel")
                    if ui.button("Rename", variant=cui.BUTTON_PRIMARY):
                        close = True
        showing = d.open and not close


cui.App("Dialog", 560, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dialog)

### <a id="dialog"></a>`dialog`

```python
ui.dialog(title: str, open: bool, *, ...) -> DialogScope
```

Modal dialog. Shown while open is true; closing sets it to false. Escape leaves a focused text field before it can dismiss the dialog. Closing gives the focus back to the control that had it on opening, unless the focus left the dialog or another modal is open over that control.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `open: bool`.

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `width` | `float` | Default 440 |
| `no_close_button` | `bool` | Hides the x in the corner (Esc and a click outside still close it unless `persistent`) |
| `persistent` | `bool` | Clicking outside or Esc does not close |
| `draggable` | `bool` | The header moves the dialog; it stays inside the window |
| `resizable` | `bool` | The edges and corners resize it, down to a minimum size; the content is clipped when it no longer fits |

### <a id="dialog_footer"></a>`dialog_footer`

```python
ui.dialog_footer() -> DialogFooterScope
```

A right-aligned row for dialog actions.

Use it in a `with` statement.

## <a id="dropdown-and-context-menu"></a>Dropdown and context menu

A menu of commands that opens from a button, or at the pointer on a right click.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dropdown-and-context-menu-dark.png"><img src="img/dropdown-and-context-menu-light.png" alt="Dropdown and context menu" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.menu("Actions") as menu:
            if menu:
                if ui.menu_item("Duplicate", icon=cui.ICON_COPY, shortcut="Ctrl D"):
                    ui.toast("Duplicated")
                ui.menu_item("Show grid", checked=True)
                ui.menu_separator()
                ui.menu_item("Delete", icon=cui.ICON_TRASH_2, danger=True)
        ui.list_item("Right-click this row")
        with ui.context_menu("row") as context:
            if context:
                ui.menu_item("Rename")


cui.App("Dropdown and context menu", 420, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dropdown-and-context-menu)

### <a id="context_menu"></a>`context_menu`

```python
ui.context_menu(id: str) -> ContextMenuScope
```

Context menu: opens on right click over the previous component.

Use it in a `with` statement. The scope is false when there is nothing to build.

### <a id="menu"></a>`menu`

```python
ui.menu(label: str, *, ...) -> MenuScope
```

Dropdown menu: a button that opens a menu. Items return true when chosen.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `variant` | `int` | One of `cui.BUTTON_DEFAULT`, `cui.BUTTON_SECONDARY`, `cui.BUTTON_PRIMARY`, `cui.BUTTON_OUTLINE`, `cui.BUTTON_GHOST`, `cui.BUTTON_DANGER` or `cui.BUTTON_LINK`. |
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |
| `width` | `float` | Width in points; 0 uses the component's own. |
| `icon_only` | `bool` | An icon button (the ellipsis unless `icon` is set) with the label as its tooltip |

### <a id="menu_item"></a>`menu_item`

```python
ui.menu_item(label: str, *, ...) -> bool
```

One entry of a menu. True when chosen; the menu then closes.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `shortcut` | `str` | The shortcut shown beside it, as text such as `"Ctrl N"`. |
| `danger` | `bool` | Drawn in the danger color, for destructive actions. |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `checked` | `bool` | A check mark at the right edge of the item |
| `font` | `int` | The label's font, default `cui.FONT_BODY`: a style menu shows each style in its own |
| `text_size` | `float` | The label's size in points, default the body size; the item grows to fit it |

### <a id="menu_separator"></a>`menu_separator`

```python
ui.menu_separator() -> None
```

A line between menu entries.

### <a id="menu_label"></a>`menu_label`

```python
ui.menu_label(text: str) -> None
```

A heading inside a menu.

## <a id="expandable-text-and-card"></a>Expandable text and card

Long text clamped to a few lines with a Show more link, and a card that opens to show its details.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/expandable-text-and-card-dark.png"><img src="img/expandable-text-and-card-light.png" alt="Expandable text and card" width="460"></picture>

```python
import cui

opened = True
story = "A long text is cut after a few lines. " * 8


def build(ui: cui.Context) -> None:
    global opened
    with ui.column(pad=20, gap=12):
        ui.expandable_text("story", story, lines=2)
        with ui.expandable_card("Details", opened, icon=cui.ICON_INFO) as card:
            if card:
                ui.text("More about this item.")
        opened = card.open


cui.App("Expandable text and card", 460, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/expandable-text-and-card)

### <a id="expandable_card"></a>`expandable_card`

```python
ui.expandable_card(title: str, open: bool, *, ...) -> ExpandableCardScope
```

Expandable card: a card whose header opens a body with a height spring.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `open: bool`.

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `badge` | `str` | Small badge in the header before the chevron, colored by `badge_tone`; `None` for none |
| `badge_tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |

### <a id="expandable_text"></a>`expandable_text`

```python
ui.expandable_text(id: str, text: str, *, ...) -> bool
```

Text clamped to a few lines with a fade and Show more / Show less.

| Option | Type | Description |
|---|---|---|
| `lines` | `int` | Lines shown while collapsed, default 3 |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `fade_to` | `ColorLike` | Color the last line fades into; set it to the surface behind the text, default the background |

## <a id="guided-tour"></a>Guided tour

A spotlight on one control at a time, with a card beside it saying what the control does, for onboarding and "what's new".

<picture><source media="(prefers-color-scheme: dark)" srcset="img/guided-tour-dark.png"><img src="img/guided-tour-light.png" alt="Guided tour" width="560"></picture>

```python
import cui

step = 0


def build(ui: cui.Context) -> None:
    global step
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            ui.button("New")
            new = ui.last_id()
            ui.button("Share")
            share = ui.last_id()
        steps = [
            cui.TourStep(new, "Create", "Start a document here."),
            cui.TourStep(share, "Share", "Send it to someone."),
        ]
        _, step = ui.tour("intro", steps, step)


cui.App("Guided tour", 560, 290).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/guided-tour)

### <a id="tour"></a>`tour`

```python
ui.tour(id: str, steps: Sequence[TourStep], step: int, *, ...) -> tuple[int, int]
```

What happened this frame: one of `cui.TOUR`\_\*.

Returns `(changed, step)`.

Records: [`TourStep`](../reference/records.md#tourstep)

| Option | Type | Description |
|---|---|---|
| `width` | `float` | The card, default 300 |
| `padding` | `float` | Room around the target inside the spotlight, default 6 |
| `block_target` | `bool` | The spotlighted control ignores the pointer too |
| `next_label` | `str` | Default "Next", "Back", "Done" |
| `back_label` | `str` | Default "Next", "Back", "Done" |
| `done_label` | `str` | Default "Next", "Back", "Done" |
| `count_format` | `str` | The step count, default "%d of %d" (step, then total) |

## <a id="hover-card"></a>Hover card

A preview card that opens when the pointer rests on a link, a button or another component that reacts to the pointer.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/hover-card-dark.png"><img src="img/hover-card-light.png" alt="Hover card" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.link("@ada")
        with ui.hover_card("ada", width=260, delay=0.01) as card:
            if card:
                with ui.row(gap=12):
                    ui.avatar("Ada Lovelace")
                    with ui.column():
                        ui.label("Ada Lovelace")
                        ui.secondary("Wrote the first program")


cui.App("Hover card", 420, 170).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/hover-card)

### <a id="hover_card"></a>`hover_card`

```python
ui.hover_card(id: str, *, ...) -> HoverCardScope
```

Hover card: rich content that appears when the pointer rests on the previous component, and stays while the pointer is over either. Holding the left mouse button defers opening until release.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |
| `width` | `float` | Width in points; 0 uses the component's own. |
| `delay` | `float` | Seconds the pointer must rest on the component before the card shows, default 0.45 |

## <a id="popover"></a>Popover

A small floating panel anchored to a control, for content that does not need a dialog.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/popover-dark.png"><img src="img/popover-light.png" alt="Popover" width="420"></picture>

```python
import cui

gap = 8.0


def build(ui: cui.Context) -> None:
    global gap
    with ui.column(pad=20, gap=12):
        if ui.button("Spacing"):
            ui.popover_toggle("spacing")
        with ui.popover("spacing", width=260) as p:
            if p:
                _, gap = ui.slider("Gap", gap, 0, 32, show_value=True)


cui.App("Popover", 420, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/popover)

### <a id="popover"></a>`popover`

```python
ui.popover(id: str, *, ...) -> PopoverScope
```

Popover anchored to the previous component. Toggle it with `ui.popover_toggle` / `ui.popover_open`.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |
| `width` | `float` | Width in points; 0 uses the component's own. |
| `pad` | `float` | Padding inside, in points. |
| `gap` | `float` | Space between the items, in points. |

### <a id="popover_close"></a>`popover_close`

```python
ui.popover_close(id: str) -> None
```

Closes the popover named `id`.

### <a id="popover_toggle"></a>`popover_toggle`

```python
ui.popover_toggle(id: str) -> None
```

Opens the popover named `id`, or closes it.

### <a id="popover_is_open"></a>`popover_is_open`

```python
ui.popover_is_open(id: str) -> bool
```

True while the popover named `id` is open.

## <a id="sheet"></a>Sheet

A panel that slides in from an edge.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/sheet-dark.png"><img src="img/sheet-light.png" alt="Sheet" width="640"></picture>

```python
import cui

showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        if ui.button("Filters"):
            showing = True
        with ui.sheet("Filters", showing, side=cui.SIDE_RIGHT, size=280) as s:
            if s:
                ui.checkbox("In stock", True)
                ui.checkbox("On sale", False)
        showing = s.open


cui.App("Sheet", 640, 340).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/sheet)

### <a id="sheet"></a>`sheet`

```python
ui.sheet(title: str, open: bool, *, ...) -> SheetScope
```

A panel that slides in from an edge. Escape or a click outside closes it.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `open: bool`.

| Option | Type | Description |
|---|---|---|
| `side` | `int` | One of `cui.SIDE_RIGHT`, `cui.SIDE_LEFT`, `cui.SIDE_BOTTOM` or `cui.SIDE_TOP`. |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `description` | `str` | A second line of smaller text. |

## <a id="tooltip"></a>Tooltip

A short label that appears when the pointer rests on a control.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/tooltip-dark.png"><img src="img/tooltip-light.png" alt="Tooltip" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.button("Hover me")
        ui.tooltip("Shown when the pointer rests on the button")


cui.App("Tooltip", 420, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/tooltip)

### <a id="tooltip"></a>`tooltip`

```python
ui.tooltip(text: str) -> None
```

Tooltip for the previous component. The first hover waits for the delay, measured in elapsed time even when the app sleeps between frames. The text is copied, up to 255 bytes, and ends before a UTF-8 character that does not fit whole.

## <a id="veil"></a>Veil

Covers sensitive content, a secret or a spoiler with slowly moving dots in muted tones that keep its space, and dissolves when it is revealed.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/veil-dark.png"><img src="img/veil-light.png" alt="Veil" width="420"></picture>

```python
import cui

shown = False


def build(ui: cui.Context) -> None:
    global shown
    with ui.column(pad=20, gap=12):
        with ui.veil(
            "secret", shown, label="Sensitive", hint="Click to show", toggle=True
        ) as v:
            with ui.card(pad=24, height=140):
                ui.heading("The password is 1234", 4)
        shown = v.revealed


cui.App("Veil", 420, 220).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/veil)

### <a id="veil"></a>`veil`

```python
ui.veil(id: str, revealed: bool, *, ...) -> VeilScope
```

Veil: covers what is built inside it (a picture, a secret such as an API key, a spoiler) with a slowly moving dither in muted tones that keeps its space. A click, or Enter or Space, reveals it: the veil dissolves dot by dot in about a quarter of a second, and comes back the same way when revealed is set to false again. While covered, the content takes no clicks and no keyboard focus. Reduced motion holds the noise still and reveals at once.

`ui.veil` returns true on the frame a click or a key changed revealed.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `revealed: bool`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A line in the middle of the veil, e.g. "Sensitive image"; `None` for none |
| `hint` | `str` | A smaller line under it, e.g. "Click to show" |
| `toggle` | `bool` | A click on the revealed content covers it again |
| `radius` | `float` | Corners of the veil, default 0 |
| `color` | `ColorLike` | The veil's ground, default the muted surface; its dots are a step toward the text color |
| `width` | `SizeLike` | Default: the content's width |
