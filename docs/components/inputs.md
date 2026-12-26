# Inputs

## <a id="avatar-upload"></a>Avatar upload

A profile picture you replace by dropping an image on it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/avatar-upload-dark.png"><img src="img/avatar-upload-light.png" alt="Avatar upload" width="360"></picture>

```python
import cui

image = 0


def build(ui: cui.Context) -> None:
    global image
    with ui.column(pad=20, gap=12):
        _, image = ui.avatar_upload("photo", "Ada Lovelace", image, 80)


cui.App("Avatar upload", 360, 140).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/avatar-upload)

### <a id="avatar_upload"></a>`avatar_upload`

```python
ui.avatar_upload(id: str, name: str, image: int, size: float) -> tuple[int, int]
```

Avatar upload: a round avatar that takes a dropped image, with a camera badge on hover. Returns 1 when image changed, -1 when clicked (browse), 0 otherwise. A dropped image is loaded with `ui.image_load`.

Returns `(changed, image)`.

## <a id="dropzone"></a>Dropzone

An area that takes files dropped from the desktop, and can open the system file dialog on a click.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dropzone-dark.png"><img src="img/dropzone-light.png" alt="Dropzone" width="460"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        dropped = ui.dropzone("files", title="Drop images here", accept="png;jpg")
        for i in range(dropped):
            ui.toast(ui.dropped_file(i) or "")


cui.App("Dropzone", 460, 220).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dropzone)

### <a id="dropzone"></a>`dropzone`

```python
ui.dropzone(id: str, *, ...) -> int
```

Dropzone: drop files from the OS, or click to browse. Returns the number of files dropped on it this frame (read them with `ui.dropped_file`), -1 when clicked (open a file dialog), 0 otherwise. accept filters by extension, e.g. "png;jpg;pdf".

| Option | Type | Description |
|---|---|---|
| `title` | `str` | Default "Drop files here" |
| `description` | `str` | Default "or click to browse" |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `accept` | `str` | Extensions it takes, separated by semicolons, e.g. "png;jpg;pdf"; `None` takes any file |
| `height` | `float` | Default 160 |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `compact` | `bool` | One row instead of a tall area |

## <a id="inline-edit"></a>Inline edit

Text that turns into a field when clicked, for renaming things in place.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/inline-edit-dark.png"><img src="img/inline-edit-light.png" alt="Inline edit" width="360"></picture>

```python
import cui

title = cui.TextBuffer(80, "Click to rename me")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.inline_edit("title", title, size=18) & cui.SUBMITTED:
            ui.toast(f"Renamed to {title.value}")


cui.App("Inline edit", 360, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/inline-edit)

### <a id="inline_edit"></a>`inline_edit`

```python
ui.inline_edit(id: str, buf: TextBuffer, *, ...) -> int
```

Inline edit: text that turns into a field in place. Click (or Enter when focused) to edit, Enter or clicking away saves, Esc cancels. Returns `cui.CHANGED` when an edit is committed.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Font of the text and of the field, default `cui.FONT_MEDIUM` |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="money-field"></a>Money field

A field for an amount of money, with a currency symbol and grouped digits.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/money-field-dark.png"><img src="img/money-field-light.png" alt="Money field" width="360"></picture>

```python
import cui

amount = 1249.5


def build(ui: cui.Context) -> None:
    global amount
    with ui.column(pad=20, gap=12):
        _, amount = ui.money_input(
            "price", amount, label="Price", symbol="$", code="USD"
        )


cui.App("Money field", 360, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/money-field)

### <a id="money_input"></a>`money_input`

```python
ui.money_input(id: str, value: float, *, ...) -> tuple[bool, float]
```

Money field: shows the amount with thousands separators, edits as plain digits, keeps a fixed number of decimals.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `symbol` | `str` | Currency symbol before the amount, default "$" |
| `code` | `str` | Currency code after the amount, e.g. "USD" |
| `decimals` | `int` | Digits after the decimal point. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `hint` | `str` | Helper text below the field |

## <a id="number-field"></a>Number field

A field for a number in a range, typed or stepped with its buttons and the arrow keys.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/number-field-dark.png"><img src="img/number-field-light.png" alt="Number field" width="360"></picture>

```python
import cui

seats = 5.0


def build(ui: cui.Context) -> None:
    global seats
    with ui.column(pad=20, gap=12):
        _, seats = ui.number("seats", seats, 1, 100, label="Seats", step=1)


cui.App("Number field", 360, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/number-field)

### <a id="number"></a>`number`

```python
ui.number(id: str, value: float, min: float, max: float, *, ...) -> tuple[bool, float]
```

A bounded number field. Only complete finite drafts update the value. Enter or loss of focus shows the accepted value using opts.decimals.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `step` | `float` | The amount one step changes the value by. |
| `decimals` | `int` | Digits after the decimal point. |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `suffix` | `str` | Muted text after the value, before the - and + buttons, e.g. "kg" |

## <a id="one-time-code"></a>One time code

A row of boxes for a verification code, filled by typing or pasting.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/one-time-code-dark.png"><img src="img/one-time-code-light.png" alt="One time code" width="360"></picture>

```python
import cui

code = cui.TextBuffer(7, "482")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.otp_input("code", code, 6):
            ui.toast(f"Entered {code.value}")


cui.App("One time code", 360, 100).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/one-time-code)

### <a id="otp_input"></a>`otp_input`

```python
ui.otp_input(id: str, code: TextBuffer, length: int) -> bool
```

One time code input: `length` boxes; code must hold length + 1 bytes. Returns true when all boxes are filled, including when a paste replaces one complete code with a different complete code.

## <a id="password-strength"></a>Password strength

A meter under a password field that scores the password from too short to strong.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/password-strength-dark.png"><img src="img/password-strength-light.png" alt="Password strength" width="380"></picture>

```python
import cui

password = cui.TextBuffer(64, "correct-horse-7")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.input("password", password, label="Password", password=True)
        ui.password_strength(password.value)


cui.App("Password strength", 380, 170).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/password-strength)

### <a id="password_strength"></a>`password_strength`

```python
ui.password_strength(password: str) -> int
```

Password strength meter (0 weak .. 4 strong). Returns the score.

## <a id="prefix-and-suffix"></a>Prefix and suffix

Fixed text before or after a field's value, such as https:// or a unit.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/prefix-and-suffix-dark.png"><img src="img/prefix-and-suffix-light.png" alt="Prefix and suffix" width="380"></picture>

```python
import cui

site = cui.TextBuffer(64, "example.com")
weight = cui.TextBuffer(16, "72")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.input("site", site, prefix="https://")
        ui.input("weight", weight, suffix="kg", width=140)


cui.App("Prefix and suffix", 380, 150).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/prefix-and-suffix)

## <a id="scrub-field"></a>Scrub field

A number you change by dragging sideways on it, as in design and 3D tools.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/scrub-field-dark.png"><img src="img/scrub-field-light.png" alt="Scrub field" width="360"></picture>

```python
import cui

x, angle = 12.0, 45.0


def build(ui: cui.Context) -> None:
    global x, angle
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12):
            _, x = ui.scrub("X", x, 0, 100, step=0.5, width=120)
            _, angle = ui.scrub("Angle", angle, 0, 360, suffix="deg", width=150)
        ui.muted("Drag a label, or click a number to type.")


cui.App("Scrub field", 360, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/scrub-field)

### <a id="scrub"></a>`scrub`

```python
ui.scrub(label: str, value: float, min: float, max: float, *, ...) -> tuple[bool, float]
```

Scrub field: drag sideways anywhere on it to change the value (Shift for fine steps), or click to type a number. Arrow keys step when focused.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `step` | `float` | Default (max - min) / 100 |
| `format` | `str` | Default "%.0f" |
| `suffix` | `str` | E.g. "px" or "%" |
| `icon` | `str` | Shown instead of the label |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="shortcut-recorder"></a>Shortcut recorder

A field that records a key combination, for settings where people choose their own shortcuts.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/shortcut-recorder-dark.png"><img src="img/shortcut-recorder-light.png" alt="Shortcut recorder" width="360"></picture>

```python
import cui

combo = cui.KeyCombo(cui.MOD_CTRL | cui.MOD_SHIFT, cui.KEY_K)


def build(ui: cui.Context) -> None:
    global combo
    with ui.column(pad=20, gap=12):
        _, combo = ui.shortcut_recorder("palette", combo)
        ui.muted(f"Recorded: {ui.shortcut_label(combo)}")


cui.App("Shortcut recorder", 360, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/shortcut-recorder)

### <a id="shortcut_recorder"></a>`shortcut_recorder`

```python
ui.shortcut_recorder(id: str, combo: KeyCombo, *, ...) -> tuple[bool, KeyCombo]
```

Click it and press keys to record a combination. Backspace clears, Escape cancels.

Returns `(changed, combo)`.

Records: [`KeyCombo`](../reference/records.md#keycombo)

| Option | Type | Description |
|---|---|---|
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

### <a id="shortcut_label"></a>`shortcut_label`

```python
ui.shortcut_label(combo: KeyCombo) -> str | None
```

The combination as text, such as `Ctrl Shift K`.

Records: [`KeyCombo`](../reference/records.md#keycombo)

## <a id="signature-pad"></a>Signature pad

A box to sign in with the pointer or a finger, with strokes you can read back.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/signature-pad-dark.png"><img src="img/signature-pad-light.png" alt="Signature pad" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.signature_pad("name", height=140, placeholder="Sign here")
        if ui.button("Clear", variant=cui.BUTTON_GHOST):
            ui.signature_clear("name")


cui.App("Signature pad", 420, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/signature-pad)

### <a id="signature_pad"></a>`signature_pad`

```python
ui.signature_pad(id: str, *, ...) -> bool
```

Signature pad: draw with the mouse or a pen. The strokes are kept for you; read them with `ui.signature_points` (stroke\_ends\[i\] is one past the last point of stroke i).

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `ink` | `ColorLike` | Color of the strokes, default the foreground color |

### <a id="signature_points"></a>`signature_points`

```python
ui.signature_points(id: str) -> tuple[int, list[Vec2], list[int]]
```

The strokes: the number of points, the points, and how many belong to each stroke.

Records: [`Vec2`](../reference/records.md#vec2)

### <a id="signature_clear"></a>`signature_clear`

```python
ui.signature_clear(id: str) -> None
```

Clears the pad.

## <a id="tag-input"></a>Tag input

A field that turns typed words into removable chips, kept as a comma separated list.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/tag-input-dark.png"><img src="img/tag-input-light.png" alt="Tag input" width="420"></picture>

```python
import cui

tags = cui.TextBuffer(200, "python,cython,ui")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.tag_input("tags", tags, label="Tags", placeholder="Add a tag"):
            ui.toast(tags.value)


cui.App("Tag input", 420, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/tag-input)

### <a id="tag_input"></a>`tag_input`

```python
ui.tag_input(id: str, buf: TextBuffer, *, ...) -> bool
```

max\_tags applies to every tag, including a batch separated by commas.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `max_tags` | `int` | Most tags the field holds; once reached it takes no more typing. 0 means no limit |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="text-area"></a>Text area

A multi-line text field that wraps and scrolls.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/text-area-dark.png"><img src="img/text-area-light.png" alt="Text area" width="420"></picture>

```python
import cui

notes = cui.TextBuffer(1000, "Several lines of text.\nEnter starts a new one.")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.textarea("notes", notes, label="Notes", height=100)


cui.App("Text area", 420, 190).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/text-area)

### <a id="textarea"></a>`textarea`

```python
ui.textarea(id: str, buf: TextBuffer, *, ...) -> int
```

Multi-line text area with word wrap. The wheel scrolls the text first and goes to the enclosing scroll view at the text area's edges.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Label above the field |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `icon` | `str` | Leading icon |
| `hint` | `str` | Helper text below |
| `error` | `str` | Error text below (red) |
| `password` | `bool` | Shows dots instead of the text, with an eye button that reveals it (inactive when disabled) |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `clearable` | `bool` | X button when not empty |
| `autofocus` | `bool` | Takes the keyboard focus when it first appears. |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Textarea: height in points; negative fills the space |
| `prefix` | `str` | Muted text before the value, e.g. "$" or "https://" |
| `suffix` | `str` | Muted text after the value, e.g. "USD" or "kg" |

## <a id="text-field"></a>Text field

A single-line field that edits text in a buffer you own, with a label, an icon, a hint and an error. The search field is a variant.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/text-field-dark.png"><img src="img/text-field-light.png" alt="Text field" width="420"></picture>

```python
import cui

name = cui.TextBuffer(64, "Ada")
email = cui.TextBuffer(128, "ada.example.com")
query = cui.TextBuffer(64)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.input("name", name, label="Name", clearable=True)
        ui.input("email", email, label="Email", error="An address needs an @")
        if ui.search("query", query, placeholder="Search") & cui.SUBMITTED:
            ui.toast(f"Searching for {query.value}")


cui.App("Text field", 420, 240).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/text-field)

### <a id="input"></a>`input`

```python
ui.input(id: str, buf: TextBuffer, *, ...) -> int
```

Single line text field. Returns `cui.CHANGED` / `cui.SUBMITTED` (Enter) flags.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Label above the field |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `icon` | `str` | Leading icon |
| `hint` | `str` | Helper text below |
| `error` | `str` | Error text below (red) |
| `password` | `bool` | Shows dots instead of the text, with an eye button that reveals it (inactive when disabled) |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `clearable` | `bool` | X button when not empty |
| `autofocus` | `bool` | Takes the keyboard focus when it first appears. |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Textarea: height in points; negative fills the space |
| `prefix` | `str` | Muted text before the value, e.g. "$" or "https://" |
| `suffix` | `str` | Muted text after the value, e.g. "USD" or "kg" |

### <a id="search"></a>`search`

```python
ui.search(id: str, buf: TextBuffer, *, ...) -> int
```

Search field with a search icon and a clear button.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Label above the field |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `icon` | `str` | Leading icon |
| `hint` | `str` | Helper text below |
| `error` | `str` | Error text below (red) |
| `password` | `bool` | Shows dots instead of the text, with an eye button that reveals it (inactive when disabled) |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `clearable` | `bool` | X button when not empty |
| `autofocus` | `bool` | Takes the keyboard focus when it first appears. |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Textarea: height in points; negative fills the space |
| `prefix` | `str` | Muted text before the value, e.g. "$" or "https://" |
| `suffix` | `str` | Muted text after the value, e.g. "USD" or "kg" |
