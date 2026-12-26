# Selection

## <a id="aspect-ratio-picker"></a>Aspect ratio picker

A row of aspect ratios, each drawn as a rectangle of its own proportions with the ratio under it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/aspect-ratio-picker-dark.png"><img src="img/aspect-ratio-picker-light.png" alt="Aspect ratio picker" width="460"></picture>

```python
import cui

ratios = [cui.Aspect(1, 1), cui.Aspect(4, 3), cui.Aspect(16, 9), cui.Aspect(9, 16)]
picked = 2


def build(ui: cui.Context) -> None:
    global picked
    with ui.column(pad=20, gap=12):
        _, picked = ui.aspect_picker("Aspect ratio", picked, ratios=ratios)


cui.App("Aspect ratio picker", 460, 150).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/aspect-ratio-picker)

### <a id="aspect_picker"></a>`aspect_picker`

```python
ui.aspect_picker(label: str, index: int, *, ...) -> tuple[bool, int]
```

Aspect ratio picker: each choice drawn as a rectangle of its own proportions with its ratio under it, and an optional dashed "Custom". The value at the right of the label is the size in pixels. Tab reaches the choices, Left and Right move between them.

typedef struct Aspect { int w, h; const char label; } Aspect; /\* label None shows "w:h"

Returns `(changed, index)`.

Records: [`Aspect`](../reference/records.md#aspect)

| Option | Type | Description |
|---|---|---|
| `ratios` | `Sequence[Aspect]` | Your choices; None: 1:1, 4:5, 3:2, 16:9, 9:16 and 21:9 |
| `custom` | `bool` | Adds a "Custom" choice after a divider; index == the count of choices selects it |
| `custom_label` | `str` | Default "Custom" |
| `base` | `int` | The short side in pixels, for the size at the right of the label; default 1080, negative hides the size |
| `value` | `str` | Text at the right of the label instead of the size |
| `plain` | `bool` | No panel around it. |

## <a id="checkbox-switch-and-radio"></a>Checkbox, switch and radio

The three basic choices: a checkbox for an option, a switch for a setting that applies at once, and radio buttons for one of several.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/checkbox-switch-and-radio-dark.png"><img src="img/checkbox-switch-and-radio-light.png" alt="Checkbox, switch and radio" width="420"></picture>

```python
import cui

remember, wifi, size = True, True, 1


def build(ui: cui.Context) -> None:
    global remember, wifi, size
    with ui.column(pad=20, gap=12):
        _, remember = ui.checkbox(
            "Remember me", remember, description="On this computer"
        )
        _, wifi = ui.switch("Wi-Fi", wifi)
        _, size = ui.radio_group("size", ["Small", "Medium", "Large"], size)


cui.App("Checkbox, switch and radio", 420, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/checkbox-switch-and-radio)

### <a id="checkbox"></a>`checkbox`

```python
ui.checkbox(label: str, value: bool, *, ...) -> tuple[bool, bool]
```

A box to tick.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `indeterminate` | `bool` | An animation with no amount, for work of unknown length. |

### <a id="switch"></a>`switch`

```python
ui.switch(label: str, value: bool, *, ...) -> tuple[bool, bool]
```

An on/off switch.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `indeterminate` | `bool` | An animation with no amount, for work of unknown length. |

### <a id="radio"></a>`radio`

```python
ui.radio(label: str, value: int, option: int, *, ...) -> tuple[bool, int]
```

One choice of several. Give each its own `option` and all the same `value`.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `indeterminate` | `bool` | An animation with no amount, for work of unknown length. |

### <a id="radio_group"></a>`radio_group`

```python
ui.radio_group(id: str, items: Sequence[str], index: int) -> tuple[bool, int]
```

A column of radio buttons.

Returns `(changed, index)`.

## <a id="chips-and-rating"></a>Chips and rating

A chip is a small toggle for filters and tags. A rating picks a number of stars.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chips-and-rating-dark.png"><img src="img/chips-and-rating-light.png" alt="Chips and rating" width="420"></picture>

```python
import cui

fresh, sale, stars = True, False, 4


def build(ui: cui.Context) -> None:
    global fresh, sale, stars
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            _, fresh = ui.chip("New", fresh)
            _, sale = ui.chip("On sale", sale, icon=cui.ICON_TAG)
        _, stars = ui.rating("stars", stars, 5)


cui.App("Chips and rating", 420, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/chips-and-rating)

### <a id="rating"></a>`rating`

```python
ui.rating(id: str, value: int, max: int) -> tuple[bool, int]
```

A row of `max` stars.

Returns `(changed, value)`.

### <a id="chip"></a>`chip`

```python
ui.chip(label: str, selected: bool, *, ...) -> tuple[bool, bool]
```

A small toggle, for filters and tags.

Returns `(changed, selected)`.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `disabled` | `bool` | Greyed out, and takes no input. |

## <a id="gradient-slider"></a>Gradient slider

A slider whose track is the value itself, with a thumb filled with the color under it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/gradient-slider-dark.png"><img src="img/gradient-slider-light.png" alt="Gradient slider" width="420"></picture>

```python
import cui

hue, warmth = 200.0, 5200.0


def build(ui: cui.Context) -> None:
    global hue, warmth
    with ui.column(pad=20, gap=12):
        _, hue = ui.gradient_slider("Hue", hue, 0, 360, track=cui.GRADIENT_HUE)
        _, warmth = ui.gradient_slider(
            "Warmth",
            warmth,
            2000,
            9000,
            track=cui.GRADIENT_TEMPERATURE,
            format="%.0f K",
        )


cui.App("Gradient slider", 420, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/gradient-slider)

### <a id="gradient_slider"></a>`gradient_slider`

```python
ui.gradient_slider(
    label: str,
    value: float,
    min: float,
    max: float,
    *,
    ...,
) -> tuple[int, float]
```

A slider whose track is the value itself, with a thumb filled with the color under it.

Returns `(changed, value)`.

Records: [`Color`](../reference/records.md#color), [`GradientStop`](../reference/records.md#gradientstop)

| Option | Type | Description |
|---|---|---|
| `track` | `int` | The built-in track, default the hue wheel; ignored when `stops` is set |
| `stops` | `Sequence[GradientStop]` | Your own track, positions 0..1 |
| `color` | `ColorLike` | `cui.GRADIENT_OPACITY`: the color it fades in; unset: the accent |
| `color_out` | `Ref[Color]` | Receives the color under the thumb |
| `step` | `float` | Snap to multiples of step from min; 0 = continuous |
| `format` | `str` | Printf format for the value; default "%.0f°" for hue, "%.0f K" for temperature, a percent of the range for opacity, "%.0f" for stops |
| `value_` | `str` | Text at the right of the label instead of the formatted value |
| `swatch` | `bool` | A dot in the color under the thumb after the track |
| `tool` | `str` | Icon of a button after the track, e.g. a picker; a click returns `cui.WELL_ACTION` |
| `tool_tooltip` | `str` | Names the tool button |
| `tool_on` | `bool` | Shows the tool button pressed, e.g. while picking |
| `plain` | `bool` | No well around it |
| `disabled` | `bool` | Greyed out, and takes no input. |

## <a id="option-field-with-action"></a>Option field with action

A compact segmented choice and the icon button of the action it feeds.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/option-field-with-action-dark.png"><img src="img/option-field-with-action-light.png" alt="Option field with action" width="420"></picture>

```python
import cui

formats = ["PNG", "JPEG", "WebP"]
chosen = 0


def build(ui: cui.Context) -> None:
    global chosen
    with ui.column(pad=20, gap=12):
        flags, chosen = ui.option_action("Save as", formats, chosen, cui.ICON_DOWNLOAD)
        if flags & cui.WELL_ACTION:
            ui.toast(f"Saved as {formats[chosen]}")


cui.App("Option field with action", 420, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/option-field-with-action)

### <a id="option_action"></a>`option_action`

```python
ui.option_action(
    label: str,
    items: Sequence[str],
    index: int,
    icon: str,
    *,
    ...,
) -> tuple[int, int]
```

Option field with action: a compact segmented choice and the icon button of the action it feeds (save as png, jpg or webp, then download). Returns `cui.WELL`\_\* flags.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `tooltip` | `str` | Names the action button |
| `action_on` | `bool` | Shows the action button pressed |
| `action_disabled` | `bool` | Greys out the action button. |
| `value` | `str` | Text at the right of the label |
| `plain` | `bool` | No panel around it. |

## <a id="palette-strip"></a>Palette strip

A joined row of color swatches with a lock on each and a shuffle button for the rest.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/palette-strip-dark.png"><img src="img/palette-strip-light.png" alt="Palette strip" width="420"></picture>

```python
import cui

colors = [cui.rgb(c) for c in (0x264653, 0x2A9D8F, 0xE9C46A, 0xF4A261, 0xE76F51)]
locked = [False, True, False, False, False]


def build(ui: cui.Context) -> None:
    global colors, locked
    with ui.column(pad=20, gap=12):
        _, colors, locked = ui.palette_strip("Palette", colors, locked)


cui.App("Palette strip", 420, 170).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/palette-strip)

### <a id="palette_strip"></a>`palette_strip`

```python
ui.palette_strip(
    label: str,
    colors: Sequence[ColorLike],
    locked: Sequence[bool],
    *,
    ...,
) -> tuple[int, list[Color], list[bool]]
```

Palette strip: a joined row of color swatches (up to 16). A click on a swatch locks or unlocks it, and the shuffle button after the row recolors the unlocked ones. The swatch under the pointer widens and shows its hex code. Tab reaches the swatches, Left and Right move between them, Space or Enter locks. Returns `cui.WELL_CHANGED` when a lock or a color changed and `cui.WELL_ACTION` when shuffle was pressed.

Returns `(changed, colors, locked)`.

Records: [`Color`](../reference/records.md#color)

| Option | Type | Description |
|---|---|---|
| `value` | `str` | Text at the right of the label, e.g. "Click a swatch to lock it" |
| `no_shuffle` | `bool` | No shuffle button |
| `height` | `float` | Default 32 |
| `plain` | `bool` | No panel around it. |

## <a id="radio-cards"></a>Radio cards

One choice out of a few, shown as cards with a title and a line of explanation each.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/radio-cards-dark.png"><img src="img/radio-cards-light.png" alt="Radio cards" width="520"></picture>

```python
import cui

plans = [
    cui.Choice("Free", "One project", cui.ICON_USER),
    cui.Choice("Team", "Ten projects", cui.ICON_USERS, "Popular"),
]
plan = 1


def build(ui: cui.Context) -> None:
    global plan
    with ui.column(pad=20, gap=12):
        _, plan = ui.radio_cards("plan", plans, plan, columns=2)


cui.App("Radio cards", 520, 190).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/radio-cards)

### <a id="radio_cards"></a>`radio_cards`

```python
ui.radio_cards(
    id: str,
    choices: Sequence[Choice],
    index: int,
    *,
    ...,
) -> tuple[bool, int]
```

One choice out of a few, shown as cards with a title and a line of explanation each.

Returns `(changed, index)`.

Records: [`Choice`](../reference/records.md#choice)

| Option | Type | Description |
|---|---|---|
| `columns` | `int` | Cards per row; 0 puts up to 3 choices in one row and more in 2 columns |

## <a id="ratio-slider"></a>Ratio slider

A whole split into two named parts, with a bar between them to drag.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/ratio-slider-dark.png"><img src="img/ratio-slider-light.png" alt="Ratio slider" width="420"></picture>

```python
import cui

coffee = 0.6


def build(ui: cui.Context) -> None:
    global coffee
    with ui.column(pad=20, gap=12):
        _, coffee = ui.ratio_slider("Coffee", "Milk", coffee)


cui.App("Ratio slider", 420, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/ratio-slider)

### <a id="ratio_slider"></a>`ratio_slider`

```python
ui.ratio_slider(first: str, second: str, ratio: float, *, ...) -> tuple[bool, float]
```

Ratio slider: a whole split into two named parts, with a bar between them to drag. ratio is the first part's share, 0..1. Both names and percentages stay readable: the split stops where a part would get too narrow for them. Arrows move one step (Shift: ten), Home and End go to the limits.

Returns `(changed, ratio)`.

| Option | Type | Description |
|---|---|---|
| `tone` | `int` | Color of the first part; 0 uses the accent |
| `step` | `float` | Arrow key step as a share, default 0.01 (one percent) |
| `height` | `float` | Default 52 |
| `width` | `SizeLike` | Default fill |
| `disabled` | `bool` | Greyed out, and takes no input. |

## <a id="seed-field"></a>Seed field

A random seed in the monospaced font, with a dice that rolls a new one and a lock that keeps it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/seed-field-dark.png"><img src="img/seed-field-light.png" alt="Seed field" width="420"></picture>

```python
import cui

seed, locked = 48213, False


def build(ui: cui.Context) -> None:
    global seed, locked
    with ui.column(pad=20, gap=12):
        _, seed, locked = ui.seed_field("Seed", seed, locked)


cui.App("Seed field", 420, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/seed-field)

### <a id="seed_field"></a>`seed_field`

```python
ui.seed_field(label: str, seed: int, locked: bool, *, ...) -> tuple[int, int, bool]
```

Seed field: a random seed in the monospaced font. The dice rolls a new one, its digits rolling into place, and the lock keeps it fixed (the dice is off while locked). Returns `cui.WELL_CHANGED` when the seed or the lock changed and `cui.WELL_ACTION` on a roll.

Returns `(changed, seed, locked)`.

| Option | Type | Description |
|---|---|---|
| `value` | `str` | Text at the right of the label |
| `random_text` | `str` | The mode word in the field while unlocked, default "random" |
| `fixed_text` | `str` | And while locked, default "fixed" |
| `plain` | `bool` | No panel around it. |

## <a id="segmented-control"></a>Segmented control

A compact set of two to five choices where one is always selected, for switching between views of the same content.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/segmented-control-dark.png"><img src="img/segmented-control-light.png" alt="Segmented control" width="420"></picture>

```python
import cui

view = 1


def build(ui: cui.Context) -> None:
    global view
    with ui.column(pad=20, gap=12):
        _, view = ui.segmented("view", ["Day", "Week", "Month"], view)


cui.App("Segmented control", 420, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/segmented-control)

### <a id="segmented"></a>`segmented`

```python
ui.segmented(id: str, items: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

Segmented control: a row of options with a gliding highlight.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `size` | `int` | One of `cui.SIZE_MD`, `cui.SIZE_SM` or `cui.SIZE_LG`. |
| `full_width` | `bool` | Stretches to the width of its container. |
| `icons` | `Sequence[str]` | One icon per item, in the same order as the items. |

## <a id="slider"></a>Slider

Picks a number, or a range with two thumbs, by dragging along a track.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/slider-dark.png"><img src="img/slider-light.png" alt="Slider" width="420"></picture>

```python
import cui

volume, low, high = 40.0, 20.0, 70.0


def build(ui: cui.Context) -> None:
    global volume, low, high
    with ui.column(pad=20, gap=12):
        _, volume = ui.slider("Volume", volume, 0, 100, show_value=True)
        _, low, high = ui.range_slider("Price", low, high, 0, 100)


cui.App("Slider", 420, 170).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/slider)

### <a id="slider"></a>`slider`

```python
ui.slider(
    label: str,
    value: float,
    min: float,
    max: float,
    *,
    ...,
) -> tuple[bool, float]
```

Elastic slider: the track stretches like rubber when dragged past its ends.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `step` | `float` | 0 = continuous |
| `show_value` | `bool` | Shows the value as text. |
| `format` | `str` | Printf format for the value, default "%.0f" |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

### <a id="range_slider"></a>`range_slider`

```python
ui.range_slider(
    label: str,
    lo: float,
    hi: float,
    min: float,
    max: float,
) -> tuple[bool, float, float]
```

Range slider with two non-crossing thumbs. Tab focuses the range, Space selects the other thumb, and the slider keys adjust the focused thumb.

Returns `(changed, lo, hi)`.

## <a id="step-slider"></a>Step slider

A slider with a few discrete stops marked with dots; the thumb snaps to each and glides between them.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/step-slider-dark.png"><img src="img/step-slider-light.png" alt="Step slider" width="420"></picture>

```python
import cui

quality = 2


def build(ui: cui.Context) -> None:
    global quality
    with ui.column(pad=20, gap=12):
        _, quality = ui.step_slider(
            "Quality", quality, 0, 3, labels=["Low", "Medium", "High", "Best"]
        )


cui.App("Step slider", 420, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/step-slider)

### <a id="step_slider"></a>`step_slider`

```python
ui.step_slider(label: str, value: int, min: int, max: int, *, ...) -> tuple[int, int]
```

Step slider: a few discrete stops marked with dots; the thumb snaps to each and glides between them. Arrows move one stop, Home and End go to the ends. Returns `cui.WELL`\_\* flags.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `labels` | `Sequence[str]` | A name for each stop, shown as the value: labels\[value - min\] |
| `format` | `str` | Printf format for the value, default "%d" |
| `value_` | `str` | Text at the right of the label instead |
| `tool` | `str` | Icon of a button after the track; a click returns `cui.WELL_ACTION` |
| `tool_tooltip` | `str` | Names the tool button. |
| `tool_on` | `bool` | Shows the tool button pressed, e.g. while picking. |
| `plain` | `bool` | No panel around it. |
| `disabled` | `bool` | Greyed out, and takes no input. |
