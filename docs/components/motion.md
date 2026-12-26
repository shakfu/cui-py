# Motion

## <a id="control-tiles"></a>Control tiles

Large toggle tiles for quick settings such as Wi-Fi or Do not disturb.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/control-tiles-dark.png"><img src="img/control-tiles-light.png" alt="Control tiles" width="460"></picture>

```python
import cui

wifi, focus = True, False


def build(ui: cui.Context) -> None:
    global wifi, focus
    with ui.column(pad=20, gap=12):
        with ui.row(gap=12):
            _, wifi = ui.control_tile(
                "Wi-Fi", wifi, icon=cui.ICON_WIFI, detail="Home", wide=True
            )
            _, focus = ui.control_tile("Focus", focus, icon=cui.ICON_MOON)


cui.App("Control tiles", 460, 150).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/control-tiles)

### <a id="control_tile"></a>`control_tile`

```python
ui.control_tile(label: str, on: bool, *, ...) -> tuple[bool, bool]
```

Control tile: a large toggle with an icon, a label and a state line.

Returns `(changed, on)`.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `detail` | `str` | The state line under the label, default "On" or "Off" |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `wide` | `bool` | Icon beside the text in a lower tile, instead of above it |

## <a id="dock"></a>Dock

A row of icons that grow under the pointer, as in a desktop dock.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dock-dark.png"><img src="img/dock-light.png" alt="Dock" width="480"></picture>

```python
import cui

apps = [("Files", cui.ICON_FOLDER), ("Mail", cui.ICON_MAIL), ("Music", cui.ICON_MUSIC)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.dock("apps"):
            for name, icon in apps:
                if ui.dock_item(icon, name, running=name == "Mail"):
                    ui.toast(f"Open {name}")
            ui.dock_separator()
            ui.dock_item(cui.ICON_SETTINGS, "Settings", badge=2)


cui.App("Dock", 480, 140).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dock)

### <a id="dock"></a>`dock`

```python
ui.dock(id: str, *, ...) -> DockScope
```

Dock: a row of icons that grow as the pointer passes, with labels and a dot under the running ones. Each item returns true when clicked.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Size in points; 0 uses the component's own. |
| `magnify` | `float` | How much the icon under the pointer grows, default 1.55 |

### <a id="dock_item"></a>`dock_item`

```python
ui.dock_item(icon: str, label: str, *, ...) -> bool
```

One icon of a `dock`. True when clicked.

| Option | Type | Description |
|---|---|---|
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `running` | `bool` | A small dot under the icon |
| `badge` | `int` | A count badge on the icon ("99+" above 99); 0 for none |

### <a id="dock_separator"></a>`dock_separator`

```python
ui.dock_separator() -> None
```

A line between dock items.

## <a id="gradient-text-and-spotlight-cards"></a>Gradient text and spotlight cards

Text filled with a gradient, and a card with a glow that follows the pointer.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/gradient-text-and-spotlight-cards-dark.png"><img src="img/gradient-text-and-spotlight-cards-light.png" alt="Gradient text and spotlight cards" width="480"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.gradient_text("Built with cui-py", size=32)
        with ui.spotlight("card", width=cui.FILL, pad=20, gap=8):
            ui.heading("Move the pointer here", 4)
            ui.secondary("A light follows it.")


cui.App("Gradient text and spotlight cards", 480, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/gradient-text-and-spotlight-cards)

### <a id="spotlight"></a>`spotlight`

```python
ui.spotlight(id: str, *, ...) -> SpotlightScope
```

Spotlight card: a soft light follows the pointer across the card and lights the nearest stretch of its border. beam sends a light around the edge.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `SizeLike` | Height: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `pad` | `float` | Padding inside, in points. |
| `gap` | `float` | Space between the items, in points. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `beam` | `bool` | A light travels around the card's edge all the time |

### <a id="gradient_text"></a>`gradient_text`

```python
ui.gradient_text(text: str, *, ...) -> None
```

Text painted with a gradient from one color to another; animate makes it drift.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `from_` | `ColorLike` | Color at the left edge; default the accent, or the text color under the neutral accent |
| `to` | `ColorLike` | Color at the right edge, default `from` blended toward the foreground color |
| `animate` | `bool` | The gradient drifts along the text |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="loaders"></a>Loaders

Animated indicators for work in progress, in five styles.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/loaders-dark.png"><img src="img/loaders-light.png" alt="Loaders" width="460"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=32):
            ui.loader(style=cui.LOADER_DOTS)
            ui.loader(style=cui.LOADER_BARS)
            ui.loader(style=cui.LOADER_GRID)
            ui.loader(style=cui.LOADER_ORBIT)


cui.App("Loaders", 460, 100).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/loaders)

### <a id="loader"></a>`loader`

```python
ui.loader(*, ...) -> None
```

Animated indicators for work in progress, in five styles.

| Option | Type | Description |
|---|---|---|
| `style` | `int` | One of `cui.LOADER_DOTS`, `cui.LOADER_BARS`, `cui.LOADER_PULSE`, `cui.LOADER_ORBIT` or `cui.LOADER_GRID`. |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

## <a id="now-playing-waveform-and-tab-bar"></a>Now playing, waveform and tab bar

A media player card, an audio waveform to scrub through, and a bottom tab bar for phone layouts.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/now-playing-waveform-and-tab-bar-dark.png"><img src="img/now-playing-waveform-and-tab-bar-light.png" alt="Now playing, waveform and tab bar" width="480"></picture>

```python
import math

import cui

peaks = [abs(math.sin(i / 5) * math.cos(i / 13)) for i in range(120)]
song = cui.NowPlaying("Analog", "The Knobs", position=42, duration=187, playing=True)
tabs = [
    cui.TabBarItem(cui.ICON_HOUSE, "Home"),
    cui.TabBarItem(cui.ICON_SEARCH, "Search", 3),
]
progress, tab = 0.3, 0


def build(ui: cui.Context) -> None:
    global song, progress, tab
    with ui.column(pad=20, gap=12):
        action, song = ui.now_playing("song", song)
        if action & cui.PLAYER_NEXT:
            ui.toast("Next song")
        _, progress = ui.waveform("wave", peaks, progress)
        _, tab = ui.tab_bar("tabs", tabs, tab)


cui.App("Now playing, waveform and tab bar", 480, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/now-playing-waveform-and-tab-bar)

### <a id="tab_bar"></a>`tab_bar`

```python
ui.tab_bar(
    id: str,
    items: Sequence[TabBarItem],
    selected: int,
    *,
    ...,
) -> tuple[bool, int]
```

A floating bar of icon tabs, as at the bottom of a phone app.

Returns `(changed, selected)`.

Records: [`TabBarItem`](../reference/records.md#tabbaritem)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `labels_on_selected_only` | `bool` | Only the selected tab shows its label; the others show just their icon |

### <a id="waveform"></a>`waveform`

```python
ui.waveform(
    id: str,
    peaks: Sequence[float],
    progress: float,
    *,
    ...,
) -> tuple[bool, float]
```

Waveform: bars from peaks (0..1). With progress, the played part is colored and clicking or dragging seeks; returns true when it did.

Returns `(changed, progress)`.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `bar` | `float` | Width of each bar in points, default 3 |
| `gap` | `float` | Space between the items, in points. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

### <a id="now_playing"></a>`now_playing`

```python
ui.now_playing(id: str, np: NowPlaying, *, ...) -> tuple[int, NowPlaying]
```

A media player card. Returns `PLAYER_*` flags and the new state.

Returns `(changed, np)`.

Records: [`NowPlaying`](../reference/records.md#nowplaying)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `compact` | `bool` | Smaller artwork and padding, and no previous button |

## <a id="rolling-numbers"></a>Rolling numbers

A number whose changed digits roll into place.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/rolling-numbers-dark.png"><img src="img/rolling-numbers-light.png" alt="Rolling numbers" width="420"></picture>

```python
import cui

total = 1280


def build(ui: cui.Context) -> None:
    global total
    with ui.column(pad=20, gap=12):
        ui.number_roll("total", f"${total:,}", size=36)
        if ui.button("Add 250"):
            total += 250


cui.App("Rolling numbers", 420, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/rolling-numbers)

### <a id="number_roll"></a>`number_roll`

```python
ui.number_roll(id: str, text: str, *, ...) -> None
```

A figure whose changed digits roll into place: up when the value rises, down when it falls, a beat apart from the left; unchanged characters stay still. Pass the formatted text ("$64,210", "1.2k"); digits are tabular.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `nowrap` | `bool` | Keeps the text on one line instead of wrapping it |
| `speed` | `float` | Shimmer: sweeps per second; typewriter: characters per second |
| `delay` | `float` | Seconds before it starts |
| `caret` | `bool` | Typewriter: a blinking caret while typing |

## <a id="text-effects"></a>Text effects

Animated text: a shimmer, a typewriter, words that rotate in place and text that reveals itself.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/text-effects-dark.png"><img src="img/text-effects-light.png" alt="Text effects" width="480"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.shimmer_text("Thinking about it", size=18)
        ui.typewriter("type", "Typed one letter at a time.", speed=1000)
        ui.text_reveal("reveal", "Words appear one after another.")
        with ui.row(gap=6):
            ui.text("Made for")
            ui.word_rotate("words", ["tools", "games", "editors"], 2)


cui.App("Text effects", 480, 220).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/text-effects)

### <a id="shimmer_text"></a>`shimmer_text`

```python
ui.shimmer_text(text: str, *, ...) -> None
```

Text with a highlight sweeping across it, for "Thinking..." states.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `nowrap` | `bool` | Keeps the text on one line instead of wrapping it |
| `speed` | `float` | Shimmer: sweeps per second; typewriter: characters per second |
| `delay` | `float` | Seconds before it starts |
| `caret` | `bool` | Typewriter: a blinking caret while typing |

### <a id="typewriter"></a>`typewriter`

```python
ui.typewriter(id: str, text: str, *, ...) -> bool
```

Types the text out. When the text grows (streamed tokens) it carries on from where it was; other changes start over. Returns true once complete.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `nowrap` | `bool` | Keeps the text on one line instead of wrapping it |
| `speed` | `float` | Shimmer: sweeps per second; typewriter: characters per second |
| `delay` | `float` | Seconds before it starts |
| `caret` | `bool` | Typewriter: a blinking caret while typing |

### <a id="text_reveal"></a>`text_reveal`

```python
ui.text_reveal(id: str, text: str, *, ...) -> None
```

Words fade and rise into place one after another, when first shown and again whenever the text changes.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `nowrap` | `bool` | Keeps the text on one line instead of wrapping it |
| `speed` | `float` | Shimmer: sweeps per second; typewriter: characters per second |
| `delay` | `float` | Seconds before it starts |
| `caret` | `bool` | Typewriter: a blinking caret while typing |

### <a id="word_rotate"></a>`word_rotate`

```python
ui.word_rotate(id: str, words: Sequence[str], interval: float, *, ...) -> None
```

One word at a time; the next one rolls up into place and the width follows.

| Option | Type | Description |
|---|---|---|
| `font` | `int` | Default `cui.FONT_BODY` (0) |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `nowrap` | `bool` | Keeps the text on one line instead of wrapping it |
| `speed` | `float` | Shimmer: sweeps per second; typewriter: characters per second |
| `delay` | `float` | Seconds before it starts |
| `caret` | `bool` | Typewriter: a blinking caret while typing |
