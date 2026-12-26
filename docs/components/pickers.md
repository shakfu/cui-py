# Pickers

## <a id="color-picker"></a>Color picker

A swatch that opens a saturation and brightness square, a hue bar and preset swatches.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/color-picker-dark.png"><img src="img/color-picker-light.png" alt="Color picker" width="420"></picture>

```python
import cui

color = cui.rgb(0x2A9D8F)


def build(ui: cui.Context) -> None:
    global color
    with ui.column(pad=20, gap=12):
        _, color = ui.color_picker("color", color)


cui.App("Color picker", 420, 380).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/color-picker)

### <a id="color_picker"></a>`color_picker`

```python
ui.color_picker(id: str, value: ColorLike) -> tuple[bool, Color]
```

A swatch that opens a saturation and brightness square, a hue bar and preset swatches.

Returns `(changed, value)`.

Records: [`Color`](../reference/records.md#color)

## <a id="date-picker-and-calendar"></a>Date picker and calendar

Picks a date from a month grid, as a field that opens a calendar or as a calendar shown inline.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/date-picker-and-calendar-dark.png"><img src="img/date-picker-and-calendar-light.png" alt="Date picker and calendar" width="420"></picture>

```python
import datetime

import cui

day: datetime.date | None = datetime.date(2026, 3, 14)


def build(ui: cui.Context) -> None:
    global day
    with ui.column(pad=20, gap=12):
        _, day = ui.date_picker("due", day, label="Due date", width=220)
        _, day = ui.calendar("month", day)


cui.App("Date picker and calendar", 420, 460).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/date-picker-and-calendar)

### <a id="calendar"></a>`calendar`

```python
ui.calendar(id: str, value: DateLike) -> tuple[bool, datetime.date | None]
```

A month to pick a day from.

Returns `(changed, value)`.

### <a id="date_picker"></a>`date_picker`

```python
ui.date_picker(id: str, value: DateLike, *, ...) -> tuple[bool, datetime.date | None]
```

A field that opens a calendar.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="date-range-picker"></a>Date range picker

Picks a start and an end date, with presets such as the last 7 days.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/date-range-picker-dark.png"><img src="img/date-range-picker-light.png" alt="Date range picker" width="640"></picture>

```python
import datetime

import cui

week = cui.DateRange(datetime.date(2026, 3, 9), datetime.date(2026, 3, 20))


def build(ui: cui.Context) -> None:
    global week
    with ui.column(pad=20, gap=12):
        _, week = ui.date_range_picker("range", week, label="Period", width=280)
        _, week = ui.range_calendar("calendar", week, 2)


cui.App("Date range picker", 640, 400).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/date-range-picker)

### <a id="range_calendar"></a>`range_calendar`

```python
ui.range_calendar(id: str, range: DateRange, months: int) -> tuple[bool, DateRange]
```

One or two months side by side; click a start and an end.

Returns `(changed, range)`.

Records: [`DateRange`](../reference/records.md#daterange)

### <a id="date_range_picker"></a>`date_range_picker`

```python
ui.date_range_picker(id: str, range: DateRange, *, ...) -> tuple[bool, DateRange]
```

A field that opens a calendar to pick the first and last day.

Returns `(changed, range)`.

Records: [`DateRange`](../reference/records.md#daterange)

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `no_presets` | `bool` | Hides the list of preset ranges beside (or above) the calendar |

## <a id="emoji-picker"></a>Emoji picker

A searchable grid of every emoji in nine groups, with the recently used ones first.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/emoji-picker-dark.png"><img src="img/emoji-picker-light.png" alt="Emoji picker" width="420"></picture>

```python
import cui

picked = ""


def build(ui: cui.Context) -> None:
    global picked
    with ui.column(pad=20, gap=12):
        choice = ui.emoji_picker("emoji", height=330)
        if choice:
            picked = choice


cui.App("Emoji picker", 420, 400).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/emoji-picker)

### <a id="emoji_font_load_file"></a>`emoji_font_load_file`

```python
ui.emoji_font_load_file(path: str) -> bool
```

Color emoji come from an emoji font: the system's (`ui.emoji_font_load_system`, which the picker calls by itself when nothing is loaded) or one the app ships. Bitmap color fonts (sbix as on macOS, CBDT as on Linux and Android) and layered ones (COLR version 0, as on Windows) are read, as is a plain outline font for one-color emoji. Sequences with skin tones, joined people and flags are looked up through the font's ligatures. Big fonts are read from the file as needed rather than loaded whole. Drawn emoji are kept in one texture and reused.

### <a id="emoji_font_load_system"></a>`emoji_font_load_system`

```python
ui.emoji_font_load_system() -> bool
```

Loads the system's color emoji font. True if it has one CUI can read.

### <a id="emoji"></a>`emoji`

```python
ui.emoji(utf8: str, size: float) -> None
```

one emoji as a component

### <a id="emoji_picker"></a>`emoji_picker`

```python
ui.emoji_picker(id: str, *, ...) -> str | None
```

Emoji picker: search, groups with tabs, recent emoji, skin tones and a preview with the name. Returns the emoji picked this frame (UTF-8, valid until the next frame) or None. Put it in a popover to open it from a button.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default up to 360 |
| `height` | `float` | The grid; default 280 |
| `size` | `float` | Emoji size; default 26 |
| `recent_cap` | `int` | Size of the `recent` buffer in bytes; it holds the recent emoji newest first, space separated |
| `tone` | `Ref[int]` | Skin tone, 0 (none) to 5 (dark), kept by the app |
| `placeholder` | `str` | "Search emoji" |
| `empty_text` | `str` | "No emoji found" |
| `hint` | `str` | The preview with nothing to show: "Pick an emoji" |
| `group_names` | `Sequence[str]` | 10 names: recent, then Unicode's nine groups |
| `no_search` | `bool` | Hides the search field |
| `no_preview` | `bool` | Hides the row at the bottom that shows the hovered emoji and its name |
| `no_tone` | `bool` | Hides the skin tone button |

## <a id="knob-fader-and-level-meter"></a>Knob, fader and level meter

A rotary knob, a vertical fader and a level meter: the controls of audio, synth and mixer panels.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/knob-fader-and-level-meter-dark.png"><img src="img/knob-fader-and-level-meter-light.png" alt="Knob, fader and level meter" width="460"></picture>

```python
import cui

cutoff, gain = 1200.0, -6.0


def build(ui: cui.Context) -> None:
    global cutoff, gain
    with ui.column(pad=20, gap=12):
        with ui.row(gap=32):
            _, cutoff = ui.knob(
                "cutoff",
                cutoff,
                20,
                20000,
                label="Cutoff",
                unit="Hz",
                format="%.0f",
                log_scale=True,
            )
            _, gain = ui.fader("gain", gain, -60, 6, label="Gain", unit="dB")
            ui.level_meter("level", [0.5, 0.4], scale=True)


cui.App("Knob, fader and level meter", 460, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/knob-fader-and-level-meter)

### <a id="knob"></a>`knob`

```python
ui.knob(id: str, value: float, min: float, max: float, *, ...) -> tuple[bool, float]
```

Knob, fader and level meter: the controls of audio, synth and mixer panels.

Knobs turn by dragging up and down (Shift for fine steps); the wheel turns a focused knob or fader. Double-click, Delete or Backspace go back to `reset` (0 unless set, kept within the range: 0 dB, the middle of -1..1, or the minimum of 20..20000). Arrows step, Shift+arrows and Page Up/Down step ten times as far, Home and End go to the ends.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Under the knob; the id when None |
| `format` | `str` | Printf format for the value, default "%.0f" |
| `unit` | `str` | After the value, e.g. "Hz" or "dB" |
| `size` | `float` | Diameter, default 48 |
| `step` | `float` | 0 = continuous (keys move 1% of the range) |
| `reset` | `float` | Double-click value, default 0 (clamped to the range) |
| `bipolar` | `bool` | The arc grows from the middle: pan, EQ gain |
| `log_scale` | `bool` | Equal turns multiply the value: frequency, time (min &gt; 0) |
| `hide_value` | `bool` | Hides the value's text. |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `color` | `ColorLike` | The value arc, default the control color |

### <a id="fader"></a>`fader`

```python
ui.fader(id: str, value: float, min: float, max: float, *, ...) -> tuple[bool, float]
```

A vertical slider, as on a mixing desk.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Under a vertical fader, before a horizontal one; the id when None |
| `format` | `str` | Default "%.1f" |
| `unit` | `str` | A unit shown after the value. |
| `length` | `float` | Track length, default 160 |
| `horizontal` | `bool` | The track runs left to right, with the label before it, instead of bottom to top |
| `step` | `float` | The amount one step changes the value by. |
| `reset` | `float` | Double-click value, default 0 (clamped to the range) |
| `ticks` | `Sequence[float]` | Values to mark and label beside the track, e.g. dB marks; at most 32 |
| `meter` | `Sequence[float]` | Linear sample peaks, one per channel, for a level meter beside the track; `None` for none |
| `hide_value` | `bool` | Hides the value's text. |
| `disabled` | `bool` | Greyed out, and takes no input. |

### <a id="level_meter"></a>`level_meter`

```python
ui.level_meter(id: str, levels: Sequence[float], *, ...) -> bool
```

Returns true when the clip light was clicked to clear it.

| Option | Type | Description |
|---|---|---|
| `min_db` | `float` | Default -60 and +6 |
| `max_db` | `float` | Default -60 and +6 |
| `length` | `float` | Default 160 |
| `thickness` | `float` | Each channel's bar, default 6 |
| `horizontal` | `bool` | Bars run left to right instead of bottom to top |
| `scale` | `bool` | DB labels beside the bars |
| `segmented` | `bool` | LED segments instead of a solid bar |
| `hold` | `float` | Peak hold, seconds; default 1.5, &lt; 0 none |
| `decay` | `float` | Fall rate, dB per second; default 20 |

## <a id="multi-select"></a>Multi-select

Picks several items from a list and shows them as chips in the field.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/multi-select-dark.png"><img src="img/multi-select-light.png" alt="Multi-select" width="420"></picture>

```python
import cui

toppings = ["Cheese", "Olives", "Onion", "Basil"]
chosen = [True, False, False, True]


def build(ui: cui.Context) -> None:
    global chosen
    with ui.column(pad=20, gap=12):
        _, chosen = ui.multi_select("toppings", toppings, chosen, label="Toppings")


cui.App("Multi-select", 420, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/multi-select)

### <a id="multi_select"></a>`multi_select`

```python
ui.multi_select(
    id: str,
    items: Sequence[str],
    selected: Sequence[bool],
    *,
    ...,
) -> tuple[bool, list[bool]]
```

A disabled or closing list ignores Enter and Space.

Returns `(changed, selected)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `icons` | `Sequence[str]` | One icon per item, in the same order as the items. |
| `searchable` | `bool` | A search field at the top of the list that filters the items as you type |
| `max_chips` | `int` | Chips before "+N", default 3 |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="ruler-and-histogram-sliders"></a>Ruler and histogram sliders

Two sliders that show context: a ruler that slides under a fixed marker, and a range slider drawn over the distribution of the data.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/ruler-and-histogram-sliders-dark.png"><img src="img/ruler-and-histogram-sliders-light.png" alt="Ruler and histogram sliders" width="460"></picture>

```python
import cui

weight, low, high = 72.0, 20.0, 60.0
prices = [2, 5, 9, 14, 18, 15, 11, 7, 6, 4, 2, 1]


def build(ui: cui.Context) -> None:
    global weight, low, high
    with ui.column(pad=20, gap=12):
        _, weight = ui.ruler_slider("Weight", weight, 40, 120, unit="kg")
        _, low, high = ui.histogram_slider(
            "Price", prices, low, high, 0, 100, format="$%.0f"
        )


cui.App("Ruler and histogram sliders", 460, 280).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/ruler-and-histogram-sliders)

### <a id="ruler_slider"></a>`ruler_slider`

```python
ui.ruler_slider(
    label: str,
    value: float,
    min: float,
    max: float,
    *,
    ...,
) -> tuple[bool, float]
```

Ruler slider: a tape measure that slides under a fixed marker, with momentum and snapping to step.

Returns `(changed, value)`.

| Option | Type | Description |
|---|---|---|
| `step` | `float` | The amount one step changes the value by. |
| `major_every` | `int` | Every Nth tick is long and labelled, default 10; Shift+arrows move this many steps |
| `spacing` | `float` | Points between two ticks (one `step` apart), default 9 |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `unit` | `str` | A unit shown after the value. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

### <a id="histogram_slider"></a>`histogram_slider`

```python
ui.histogram_slider(
    label: str,
    bins: Sequence[float],
    lo: float,
    hi: float,
    min: float,
    max: float,
    *,
    ...,
) -> tuple[bool, float, float]
```

Range slider over a histogram of the data it filters.

Returns `(changed, lo, hi)`.

| Option | Type | Description |
|---|---|---|
| `height` | `float` | Height in points; 0 uses the component's own. |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |

## <a id="select-and-combobox"></a>Select and combobox

Picks one item from a list that opens under the field. With search it becomes a combobox.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/select-and-combobox-dark.png"><img src="img/select-and-combobox-light.png" alt="Select and combobox" width="420"></picture>

```python
import cui

fruits = ["Apple", "Banana", "Cherry", "Pear"]
fruit = 1


def build(ui: cui.Context) -> None:
    global fruit
    with ui.column(pad=20, gap=12):
        _, fruit = ui.select("fruit", fruits, fruit, label="Fruit", width=220)


cui.App("Select and combobox", 420, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/select-and-combobox)

### <a id="select"></a>`select`

```python
ui.select(id: str, items: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

Enter opens the list or picks the highlighted item. A searchable select returns focus to its trigger when its list closes.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `icons` | `Sequence[str]` | One icon per item, in the same order as the items. |
| `searchable` | `bool` | Combobox: filter options by typing |
| `disabled` | `bool` | Greyed out, and takes no input. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="time-picker"></a>Time picker

Picks a time of day from scrolling columns of hours and minutes.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/time-picker-dark.png"><img src="img/time-picker-light.png" alt="Time picker" width="420"></picture>

```python
import cui

hour, minute = 9, 30


def build(ui: cui.Context) -> None:
    global hour, minute
    with ui.column(pad=20, gap=12):
        _, hour, minute = ui.time_picker(
            "start", hour, minute, label="Start", width=160
        )


cui.App("Time picker", 420, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/time-picker)

### <a id="time_picker"></a>`time_picker`

```python
ui.time_picker(id: str, hour: int, minute: int, *, ...) -> tuple[bool, int, int]
```

Time picker: a field that opens hour and minute columns. hour is 0..23.

Returns `(changed, hour, minute)`.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `twelve_hour` | `bool` | Shows 1 to 12 with AM and PM (as in "2:30 PM"); `*hour` stays 0..23 |
| `minute_step` | `int` | Minutes between the entries of the minute column, default 5 |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="wheel-picker-and-time-dial"></a>Wheel picker and time dial

Touch-style pickers: drums of options you spin, and a clock face for setting a time.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/wheel-picker-and-time-dial-dark.png"><img src="img/wheel-picker-and-time-dial-light.png" alt="Wheel picker and time dial" width="460"></picture>

```python
import cui

sizes = ["XS", "S", "M", "L", "XL"]
size, hour, minute = 2, 10, 10


def build(ui: cui.Context) -> None:
    global size, hour, minute
    with ui.column(pad=20, gap=12):
        with ui.row(gap=32):
            _, size = ui.wheel_picker("size", sizes, size, width=100)
            _, hour, minute = ui.time_dial("time", hour, minute, 240)


cui.App("Wheel picker and time dial", 460, 350).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/wheel-picker-and-time-dial)

### <a id="wheel_picker"></a>`wheel_picker`

```python
ui.wheel_picker(id: str, items: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

join\_left / join\_right square off the selection band so wheels placed side by side share one continuous band.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `rows` | `int` | Rows in view, made odd so the selected one sits in the middle; default 5 |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `loop` | `bool` | The items wrap around: after the last comes the first again |
| `join_left` | `bool` | Squares off the left end of the selection band, to join a wheel on that side |
| `join_right` | `bool` | Squares off the right end of the selection band, to join a wheel on that side |

### <a id="time_dial"></a>`time_dial`

```python
ui.time_dial(id: str, hour: int, minute: int, size: float) -> tuple[bool, int, int]
```

Time dial: a clock face. Drag the hand to set hours, then minutes.

Returns `(changed, hour, minute)`.
