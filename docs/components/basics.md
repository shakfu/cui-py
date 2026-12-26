# Basics

## <a id="badge-avatar-and-keycap"></a>Badge, avatar and keycap

Small labels: a badge for a status or a count, an avatar for a person, and a keycap for a keyboard key.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/badge-avatar-and-keycap-dark.png"><img src="img/badge-avatar-and-keycap-light.png" alt="Badge, avatar and keycap" width="440"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            ui.badge("Draft")
            ui.badge("Live", tone=cui.TONE_SUCCESS, dot=True)
            ui.badge("Failed", tone=cui.TONE_DANGER, icon=cui.ICON_X)
        with ui.row(gap=8):
            ui.avatar("Ada Lovelace")
            ui.avatar("Grace Hopper", status="online")
            ui.avatar_group(["Ada", "Grace", "Edsger", "Barbara"], 3, 32)
        with ui.row(gap=8):
            ui.text("Press")
            ui.kbd("Ctrl K")


cui.App("Badge, avatar and keycap", 440, 170).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/badge-avatar-and-keycap)

### <a id="kbd"></a>`kbd`

```python
ui.kbd(keys: str) -> None
```

A key or key combination, drawn as keycaps.

### <a id="badge"></a>`badge`

```python
ui.badge(text: str, *, ...) -> None
```

A small colored label.

| Option | Type | Description |
|---|---|---|
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `dot` | `bool` | A small dot before the text, in the tone's color |
| `solid` | `bool` | Filled with the tone's color instead of a light tint of it |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |

### <a id="avatar"></a>`avatar`

```python
ui.avatar(name: str, *, ...) -> None
```

A round picture, or the initials of `name`.

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Size in points; 0 uses the component's own. |
| `image` | `int` | Picture to show instead of the initials of the name |
| `status` | `str` | A dot at the bottom right: "online" green, "busy" red, "away" amber, anything else gray |
| `square` | `bool` | Rounded square instead of a circle |

### <a id="avatar_group"></a>`avatar_group`

```python
ui.avatar_group(names: Sequence[str], max_visible: int, size: float) -> None
```

Overlapping avatars; those past `max_visible` become a count.

## <a id="card-and-metric"></a>Card and metric

A card is a surface that groups content. A metric shows one number with its change and an optional sparkline.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/card-and-metric-dark.png"><img src="img/card-and-metric-light.png" alt="Card and metric" width="520"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12, align=cui.ALIGN_STRETCH):
            ui.metric(
                "Revenue",
                "$48.2k",
                delta=12.5,
                spark=[3, 5, 4, 7, 6, 9],
                width=cui.FILL,
            )
            with ui.card(width=cui.FILL, pad=16, gap=8):
                ui.label("Any content")
                ui.secondary("A card is a column with a surface and a border.")


cui.App("Card and metric", 520, 210).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/card-and-metric)

### <a id="card"></a>`card`

```python
ui.card(*, ...) -> CardScope
```

returns true when clicked (hoverable)

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `id` | `str` | Identity of the card, for its hover state (defaults to an automatic id) |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `min_width` | `float` | E.g. `cui.FILL` up to max\_width: fills narrow screens, stops on wide ones |
| `max_width` | `float` | E.g. `cui.FILL` up to max\_width: fills narrow screens, stops on wide ones |
| `pad` | `float` | Padding inside, in points. |
| `pad_x` | `float` | Left and right padding in points; 0 uses `pad` |
| `pad_y` | `float` | Top and bottom padding in points; 0 uses `pad` |
| `gap` | `float` | Space between the items, in points. |
| `dir` | `int` | One of `cui.COLUMN`, `cui.ROW`, `cui.STACK` or `cui.GRID`. |
| `align` | `int` | One of `cui.ALIGN_DEFAULT`, `cui.ALIGN_START`, `cui.ALIGN_CENTER`, `cui.ALIGN_END` or `cui.ALIGN_STRETCH`. |
| `wrap` | `bool` | `cui.ROW` cards: children that do not fit move to a new line |
| `hoverable` | `bool` | Lifts slightly on hover and returns clicks |
| `muted` | `bool` | Muted surface, no border |
| `selected` | `bool` | Accent border |

### <a id="metric"></a>`metric`

```python
ui.metric(label: str, value: str, *, ...) -> None
```

A number with its label and, as an option, its change.

| Option | Type | Description |
|---|---|---|
| `delta` | `float` | Change shown beside the value with a trend arrow, as a percentage (4.2 shows +4.2%); 0 hides it |
| `delta_label` | `str` | Text shown instead of the percentage, e.g. "+12 this week"; `delta` still sets arrow and color |
| `spark` | `Sequence[float]` | Values for a sparkline under the value; needs at least 2 |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `lower_is_better` | `bool` | Build times, errors, latency: a fall is good news, shown in green |
| `color` | `ColorLike` | The value's color, e.g. `cui.COLOR_DANGER` while a count needs attention; unset: the text color |

## <a id="icons"></a>Icons

The Lucide icon set embedded as a font, used by name through `cui.ICON`\_\* constants.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/icons-dark.png"><img src="img/icons-light.png" alt="Icons" width="460"></picture>

```python
import cui

names = [cui.ICON_HOUSE, cui.ICON_SEARCH, cui.ICON_BELL, cui.ICON_STAR, cui.ICON_MUSIC]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=16):
            for name in names:
                ui.icon(name, 24, cui.COLOR_FOREGROUND)
            ui.icon(cui.ICON_HEART, 32, cui.COLOR_DANGER)
            ui.icon(cui.ICON_ZAP, 32, cui.COLOR_WARNING)


cui.App("Icons", 460, 110).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/icons)

### <a id="icon"></a>`icon`

```python
ui.icon(icon: str, size: float, color: ColorLike) -> None
```

The Lucide icon set embedded as a font, used by name through `cui.ICON`\_\* constants.

## <a id="image"></a>Image

Shows a picture loaded from a file or made from your own pixels.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/image-dark.png"><img src="img/image-light.png" alt="Image" width="360"></picture>

```python
import cui

pixels = bytes(v for y in range(64) for x in range(64) for v in (x * 4, 90, y * 4, 255))
picture = 0


def build(ui: cui.Context) -> None:
    global picture
    with ui.column(pad=20, gap=12):
        if not picture:
            picture = ui.image_create(64, 64, pixels)
        with ui.row(gap=16):
            ui.image(picture, width=140, height=140, radius=12)
            ui.image(picture, width=64, height=64, radius=32)


cui.App("Image", 360, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/image)

### <a id="image"></a>`image`

```python
ui.image(tex: int, *, ...) -> None
```

Draws an image made by `image_load` or `image_create`.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `radius` | `float` | Corner radius in points |
| `tint` | `ColorLike` | Color the image is multiplied by; unset draws it as it is |

### <a id="image_create"></a>`image_create`

```python
ui.image_create(width: int, height: int, rgba: Buffer) -> int
```

Images

### <a id="image_load"></a>`image_load`

```python
ui.image_load(path: str) -> tuple[int, int, int]
```

UTF-8 path, PNG/JPEG via stb\_image

Returns `(result, w, h)`.

### <a id="image_load_memory"></a>`image_load_memory`

```python
ui.image_load_memory(data: Buffer) -> tuple[int, int, int]
```

The same from the bytes of an image file in memory, such as one that came over the network. Reads the formats `ui.image_load` does and keeps nothing of data after it returns.

Returns `(result, w, h)`.

### <a id="image_destroy"></a>`image_destroy`

```python
ui.image_destroy(tex: int) -> None
```

Frees an image. Do not draw it afterwards.

### <a id="image_update"></a>`image_update`

```python
ui.image_update(
    tex: int,
    x: int,
    y: int,
    width: int,
    height: int,
    rgba: Buffer,
    stride: int = 0,
) -> None
```

Update a rectangle within an existing RGBA8 texture and request a redraw. stride is the byte distance between source rows: at least w \* 4, or 0 for tightly packed.

## <a id="text"></a>Text

Headings, body text, labels, links and inline code, with wrapping that avoids a lone last word.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/text-dark.png"><img src="img/text-light.png" alt="Text" width="460"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.heading("Heading", 2)
        ui.text("Body text wraps to the width it gets.")
        ui.secondary("Supporting text")
        ui.muted("Small, muted text")
        ui.text("A color and a size", size=18, color=cui.COLOR_INFO)
        with ui.row(gap=8):
            ui.text("Run")
            ui.code("pip install cui-py")
        if ui.link("Open the website"):
            cui.open_url("https://github.com/shakfu/cui-py")


cui.App("Text", 460, 270).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/text)

### <a id="text"></a>`text`

```python
ui.text(text: str, *, ...) -> None
```

Text that wraps to the width it gets.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Default theme text\_body |
| `color` | `ColorLike` | Default foreground |
| `align` | `int` | One of `cui.TEXT_START`, `cui.TEXT_CENTER`, `cui.TEXT_RIGHT`, `cui.TEXT_LEFT` or `cui.TEXT_END`. |
| `nowrap` | `bool` | Single line, ellipsis when it does not fit |
| `tabular` | `bool` | Tabular numbers |
| `selectable` | `bool` | Reserved |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `line_height` | `float` | Multiplier, default 1.45 |
| `direction` | `int` | Inherited; AUTO examines this text |

### <a id="heading"></a>`heading`

```python
ui.heading(text: str, level: int) -> None
```

A title. `level` 1 to 4 is 36, 28, 22 or 17 points.

### <a id="label"></a>`label`

```python
ui.label(text: str) -> None
```

Text in medium weight, as above a field.

### <a id="secondary"></a>`secondary`

```python
ui.secondary(text: str) -> None
```

Supporting text in the secondary color.

### <a id="muted"></a>`muted`

```python
ui.muted(text: str) -> None
```

Small text in the muted color.

### <a id="code"></a>`code`

```python
ui.code(text: str) -> None
```

Inline code.

### <a id="link"></a>`link`

```python
ui.link(text: str) -> bool
```

Text that looks and acts as a link. True when clicked; open the page yourself.
