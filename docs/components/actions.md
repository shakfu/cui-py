# Actions

## <a id="button"></a>Button

Starts an action when clicked. It comes in six variants and three sizes, with an optional icon and a loading state.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/button-dark.png"><img src="img/button-light.png" alt="Button" width="560"></picture>

```python
import cui

clicks = 0


def build(ui: cui.Context) -> None:
    global clicks
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            if ui.button("Save", variant=cui.BUTTON_PRIMARY, icon=cui.ICON_CHECK):
                clicks += 1
            ui.button("Cancel")
            ui.button("Outline", variant=cui.BUTTON_OUTLINE)
            ui.button("Ghost", variant=cui.BUTTON_GHOST)
            ui.button("Delete", variant=cui.BUTTON_DANGER)
        with ui.row(gap=8):
            ui.button("Small", size=cui.SIZE_SM)
            ui.button("Saving", loading=True)
            ui.button("Disabled", disabled=True)
        ui.text(f"Saved {clicks} times")


cui.App("Button", 560, 160).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/button)

### <a id="button"></a>`button`

```python
ui.button(label: str, *, ...) -> bool
```

Starts an action when clicked. It comes in six variants and three sizes, with an optional icon and a loading state.

| Option | Type | Description |
|---|---|---|
| `variant` | `int` | One of `cui.BUTTON_DEFAULT`, `cui.BUTTON_SECONDARY`, `cui.BUTTON_PRIMARY`, `cui.BUTTON_OUTLINE`, `cui.BUTTON_GHOST`, `cui.BUTTON_DANGER` or `cui.BUTTON_LINK`. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `icon` | `str` | Leading icon, e.g. `cui.ICON_PLUS` |
| `icon_right` | `str` | Trailing icon |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `loading` | `bool` | Spinner, ignores clicks |
| `full_width` | `bool` | Stretches to the width of its container. |
| `selected` | `bool` | Toggled look |
| `tooltip` | `str` | Text shown when the pointer rests on it. |
| `shortcut` | `str` | Shown as a hint in the tooltip, e.g. "Ctrl S" |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `color` | `ColorLike` | Text and icon color, e.g. `cui.COLOR_ACCENT` for a toggled icon |

## <a id="button-group-copy-and-hold-to-confirm"></a>Button group, copy and hold to confirm

Three small helpers for actions: buttons joined into one group, a button that copies text to the clipboard, and a button that must be held to fire.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/button-group-copy-and-hold-to-confirm-dark.png"><img src="img/button-group-copy-and-hold-to-confirm-light.png" alt="Button group, copy and hold to confirm" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.button_group():
            ui.button("Day")
            ui.button("Week")
            ui.button("Month")
        with ui.row(gap=8):
            ui.code("pip install cui-py")
            ui.copy_button("copy", "pip install cui-py")
        if ui.hold_button("Hold to delete", icon=cui.ICON_TRASH_2):
            ui.toast("Deleted")


cui.App("Button group, copy and hold to confirm", 420, 180).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/button-group-copy-and-hold-to-confirm)

### <a id="button_group"></a>`button_group`

```python
ui.button_group() -> ButtonGroupScope
```

Connected buttons. Put buttons between begin and end.

Use it in a `with` statement.

### <a id="copy_button"></a>`copy_button`

```python
ui.copy_button(id: str, text: str) -> bool
```

Icon button that copies text to the clipboard and confirms with a check. Keyboard focus stays on the button when the check appears or disappears.

### <a id="hold_button"></a>`hold_button`

```python
ui.hold_button(label: str, *, ...) -> bool
```

Hold to confirm: a destructive action that fills while held and fires when full. Returns true once.

| Option | Type | Description |
|---|---|---|
| `duration` | `float` | Seconds the button must be held before it fires, default 1.2 |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `variant` | `int` | One of `cui.BUTTON_DEFAULT`, `cui.BUTTON_SECONDARY`, `cui.BUTTON_PRIMARY`, `cui.BUTTON_OUTLINE`, `cui.BUTTON_GHOST`, `cui.BUTTON_DANGER` or `cui.BUTTON_LINK`. |

## <a id="confirm-button"></a>Confirm button

A button for destructive actions that asks for a second click before it fires.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/confirm-button-dark.png"><img src="img/confirm-button-light.png" alt="Confirm button" width="360"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.confirm_button(
            "Delete", confirm_label="Click again", icon=cui.ICON_TRASH_2
        ):
            ui.toast("Deleted")


cui.App("Confirm button", 360, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/confirm-button)

### <a id="confirm_button"></a>`confirm_button`

```python
ui.confirm_button(label: str, *, ...) -> bool
```

Two step destructive button: the first click morphs it into a confirm state with a countdown, the second click confirms. Returns true once.

| Option | Type | Description |
|---|---|---|
| `confirm_label` | `str` | Default "Click to confirm" |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `variant` | `int` | Resting look, default secondary |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `timeout` | `float` | Seconds before it disarms, default 3 |

## <a id="icon-button"></a>Icon button

A round button with only an icon, ghost by default.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/icon-button-dark.png"><img src="img/icon-button-light.png" alt="Icon button" width="360"></picture>

```python
import cui

starred = False


def build(ui: cui.Context) -> None:
    global starred
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            if ui.icon_button(cui.ICON_STAR, tooltip="Star", selected=starred):
                starred = not starred
            ui.icon_button(
                cui.ICON_PENCIL, tooltip="Edit", variant=cui.BUTTON_SECONDARY
            )
            ui.icon_button(cui.ICON_PLUS, tooltip="Add", variant=cui.BUTTON_PRIMARY)


cui.App("Icon button", 360, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/icon-button)

### <a id="icon_button"></a>`icon_button`

```python
ui.icon_button(icon: str, *, ...) -> bool
```

Square/round button with only an icon. Give it a tooltip so it has a name.

| Option | Type | Description |
|---|---|---|
| `variant` | `int` | One of `cui.BUTTON_DEFAULT`, `cui.BUTTON_SECONDARY`, `cui.BUTTON_PRIMARY`, `cui.BUTTON_OUTLINE`, `cui.BUTTON_GHOST`, `cui.BUTTON_DANGER` or `cui.BUTTON_LINK`. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `icon_` | `str` | Leading icon, e.g. `cui.ICON_PLUS` |
| `icon_right` | `str` | Trailing icon |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `loading` | `bool` | Spinner, ignores clicks |
| `full_width` | `bool` | Stretches to the width of its container. |
| `selected` | `bool` | Toggled look |
| `tooltip` | `str` | Text shown when the pointer rests on it. |
| `shortcut` | `str` | Shown as a hint in the tooltip, e.g. "Ctrl S" |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `color` | `ColorLike` | Text and icon color, e.g. `cui.COLOR_ACCENT` for a toggled icon |

## <a id="reactions"></a>Reactions

Reaction buttons with a count each, as under a message or a post.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/reactions-dark.png"><img src="img/reactions-light.png" alt="Reactions" width="360"></picture>

```python
import cui

items = [
    cui.Reaction(cui.ICON_THUMBS_UP, 4, True),
    cui.Reaction(cui.ICON_HEART, 2, False),
]


def build(ui: cui.Context) -> None:
    global items
    with ui.column(pad=20, gap=12):
        _, items = ui.reactions("post", items)


cui.App("Reactions", 360, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/reactions)

### <a id="reactions"></a>`reactions`

```python
ui.reactions(id: str, items: Sequence[Reaction]) -> tuple[int, list[Reaction]]
```

Reaction buttons with a count each, as under a message or a post.

Returns `(changed, items)`.

Records: [`Reaction`](../reference/records.md#reaction)

## <a id="speed-dial"></a>Speed dial

A round floating button that fans out a few related actions.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/speed-dial-dark.png"><img src="img/speed-dial-light.png" alt="Speed dial" width="360"></picture>

```python
import cui

actions = [
    cui.SpeedAction(cui.ICON_FILE_TEXT, "Note"),
    cui.SpeedAction(cui.ICON_IMAGE, "Picture"),
    cui.SpeedAction(cui.ICON_MIC, "Recording"),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.gap(170)
        with ui.row(justify=cui.JUSTIFY_CENTER):
            chosen = ui.speed_dial("add", actions, tooltip="Add")
        if chosen >= 0:
            ui.toast(f"New {actions[chosen].label}")


cui.App("Speed dial", 360, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/speed-dial)

### <a id="speed_dial"></a>`speed_dial`

```python
ui.speed_dial(id: str, actions: Sequence[SpeedAction], *, ...) -> int
```

A round floating button that fans out a few related actions.

Records: [`SpeedAction`](../reference/records.md#speedaction)

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |
| `tooltip` | `str` | Text shown when the pointer rests on it. |

## <a id="split-button"></a>Split button

A main action with a menu of related actions behind a chevron.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/split-button-dark.png"><img src="img/split-button-light.png" alt="Split button" width="360"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        chosen = ui.split_button(
            "Save", ["Save as...", "Save a copy"], icon=cui.ICON_SAVE
        )
        if chosen == 0:
            ui.toast("Saved")
        elif chosen > 0:
            ui.toast("Saved under another name")


cui.App("Split button", 360, 210).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/split-button)

### <a id="split_button"></a>`split_button`

```python
ui.split_button(label: str, items: Sequence[str], *, ...) -> int
```

Split button: a main action with a menu of related actions on the chevron. Returns 0 when the main part is clicked, 1 + i when menu item i is chosen and -1 otherwise.

| Option | Type | Description |
|---|---|---|
| `variant` | `int` | Default primary |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `item_icons` | `Sequence[str]` | One icon per menu item, in the order of the items; `None` for none |
| `disabled` | `bool` | Greyed out, and takes no input. |

## <a id="status-button"></a>Status button

A button that shows the progress of the work it started: a spinner while busy, then a check or an error.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/status-button-dark.png"><img src="img/status-button-light.png" alt="Status button" width="420"></picture>

```python
import cui

status = cui.STATUS_IDLE


def build(ui: cui.Context) -> None:
    global status
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            if ui.status_button("Deploy", status, busy_label="Deploying"):
                status = cui.STATUS_BUSY  # set STATUS_SUCCESS or STATUS_ERROR when done
            ui.status_button("Sync", cui.STATUS_BUSY, busy_label="Syncing")
            ui.status_button("Send", cui.STATUS_SUCCESS, success_label="Sent")


cui.App("Status button", 420, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/status-button)

### <a id="status_button"></a>`status_button`

```python
ui.status_button(label: str, status: int, *, ...) -> bool
```

A button that shows the progress of the work it started: a spinner while busy, then a check or an error.

| Option | Type | Description |
|---|---|---|
| `busy_label` | `str` | Default label + "..." |
| `success_label` | `str` | Default "Done" |
| `error_label` | `str` | Default "Failed" |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `variant` | `int` | Default primary |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |

## <a id="swipe-actions"></a>Swipe actions

A row that slides sideways to reveal actions such as archive or delete.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/swipe-actions-dark.png"><img src="img/swipe-actions-light.png" alt="Swipe actions" width="420"></picture>

```python
import cui

left = [cui.SwipeAction(cui.ICON_CHECK, "Done", cui.TONE_SUCCESS)]
right = [cui.SwipeAction(cui.ICON_TRASH_2, "Delete", cui.TONE_DANGER)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.swipe_item("mail", left, right) as item:
            ui.list_item(
                "Drag this row sideways", subtitle="Or scroll it", icon=cui.ICON_MAIL
            )
        if item.result is not None and item.result >= 0:
            ui.toast(f"Action {item.result}")


cui.App("Swipe actions", 420, 110).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/swipe-actions)

### <a id="swipe_item"></a>`swipe_item`

```python
ui.swipe_item(
    id: str,
    left: Sequence[SwipeAction],
    right: Sequence[SwipeAction],
) -> SwipeItemScope
```

A row that slides aside to show action buttons.

Use it in a `with` statement. Its attributes: `result: int | None`.

Records: [`SwipeAction`](../reference/records.md#swipeaction)

## <a id="theme-switcher-and-toggle"></a>Theme switcher and toggle

Controls that switch the app between light, dark and the system theme.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/theme-switcher-and-toggle-dark.png"><img src="img/theme-switcher-and-toggle-light.png" alt="Theme switcher and toggle" width="360"></picture>

```python
import cui

mode = 0


def build(ui: cui.Context) -> None:
    global mode
    with ui.column(pad=20, gap=12):
        with ui.row(gap=16):
            changed, mode = ui.theme_switcher(mode, False)
            if changed:
                ui.set_theme(cui.THEME_DARK if mode else cui.THEME_LIGHT)
            ui.theme_toggle()


cui.App("Theme switcher and toggle", 360, 110).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/theme-switcher-and-toggle)

### <a id="theme_switcher"></a>`theme_switcher`

```python
ui.theme_switcher(mode: int, with_system: bool) -> tuple[bool, int]
```

Theme switcher: light, dark and (optionally) system, as a compact icon segmented control. mode is 0 light, 1 dark, 2 system. Light and dark are applied for you; for system call `ui.set_theme` with the OS setting. Returns true when mode changed.

Returns `(changed, mode)`.

### <a id="theme_toggle"></a>`theme_toggle`

```python
ui.theme_toggle() -> bool
```

Sun and moon icon button that toggles the theme with a morph.

## <a id="toggle-group"></a>Toggle group

A row of joined toggle buttons, each on or off, or exactly one on at a time.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/toggle-group-dark.png"><img src="img/toggle-group-light.png" alt="Toggle group" width="360"></picture>

```python
import cui

style = [True, False, False]


def build(ui: cui.Context) -> None:
    global style
    with ui.column(pad=20, gap=12):
        _, style = ui.toggle_group(
            "style",
            ["Bold", "Italic", "Underline"],
            style,
            icons=[cui.ICON_BOLD, cui.ICON_ITALIC, cui.ICON_UNDERLINE],
            icon_only=True,
        )


cui.App("Toggle group", 360, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/toggle-group)

### <a id="toggle_group"></a>`toggle_group`

```python
ui.toggle_group(
    id: str,
    labels: Sequence[str],
    values: Sequence[bool],
    *,
    ...,
) -> tuple[bool, list[bool]]
```

Toggle group: a row of toggles (bold, italic...). values\[i\] is toggled when item i is clicked; with exclusive set exactly one stays on. Labels become tooltips when icon\_only is set. Left and Right move focus one item. Returns true when a value changed.

Returns `(changed, values)`.

| Option | Type | Description |
|---|---|---|
| `icons` | `Sequence[str]` | One icon per item, in the same order as the items. |
| `exclusive` | `bool` | Clicking an item turns it on and every other one off, like radio buttons |
| `icon_only` | `bool` | Items that have an icon show only the icon, with their label as the tooltip |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |

## <a id="user-menu"></a>User menu

An avatar, a name and a detail line that open an account menu with a header.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/user-menu-dark.png"><img src="img/user-menu-light.png" alt="User menu" width="360"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.user_menu("Ada Lovelace", detail="ada@example.com") as menu:
            if menu:
                ui.menu_item("Profile", icon=cui.ICON_USER)
                ui.menu_item("Settings", icon=cui.ICON_SETTINGS)
                ui.menu_separator()
                if ui.menu_item("Sign out", icon=cui.ICON_LOG_OUT):
                    ui.toast("Signed out")


cui.App("User menu", 360, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/user-menu)

### <a id="user_menu"></a>`user_menu`

```python
ui.user_menu(name: str, *, ...) -> UserMenuScope
```

User menu: an avatar, a name and a line of detail that opens a menu of account actions. Put menu items between begin and end.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `detail` | `str` | Second line under the name, e.g. an email address; also in the menu's header |
| `status` | `str` | Status dot on the avatar: "online", "busy", "away" or anything else (gray) |
| `avatar` | `int` | Picture for the avatar instead of the name's initials |
| `compact` | `bool` | Only the avatar as the button, as wide as it needs; the menu then opens below it |
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |
| `width` | `float` | Width in points; 0 uses the component's own. |
