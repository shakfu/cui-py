# Instruments

## <a id="chart-annotations"></a>Chart annotations

Lines, thresholds and points drawn over a chart, each with a two-line label that moves out of the way of the others.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-annotations-dark.png"><img src="img/chart-annotations-light.png" alt="Chart annotations" width="640"></picture>

```python
import cui

load = cui.Series("Load", [12, 18, 31, 64, 42, 38, 25])
notes = [
    cui.ChartAnnotation(cui.ANNOTATION_POINT, 3, 64, "Peak 64", "13:06", accent=True),
    cui.ChartAnnotation(cui.ANNOTATION_Y, y=50, label="Limit"),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.line_chart("load", [load], annotations=notes, area=True, height=250)


cui.App("Chart annotations", 640, 300).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/chart-annotations)

### <a id="line_chart"></a>`line_chart`

```python
ui.line_chart(id: str, series: Sequence[Series], *, ...) -> None
```

Lines, thresholds and points drawn over a chart, each with a two-line label that moves out of the way of the others.

Records: [`ChartAnnotation`](../reference/records.md#chartannotation), [`Series`](../reference/records.md#series)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 220 |
| `labels` | `Sequence[str]` | X axis labels |
| `area` | `bool` | Fill under lines |
| `no_grid` | `bool` | Hides the grid lines. |
| `no_legend` | `bool` | Hides the legend. |
| `stacked` | `bool` | Bars stack in one column; lines stack on the series before them |
| `smooth` | `bool` | Curved lines |
| `format` | `str` | Value format for axis and tooltip, default "%.0f" |
| `min` | `float` | Fixed y range when min != max |
| `max` | `float` | Fixed y range when min != max |
| `annotations` | `Sequence[ChartAnnotation]` | Lines and points drawn over the chart (line and bar charts) |
| `dither` | `bool` | Line chart: every series filled with dots that thin out from its line to the bottom of its band (implies `area`); with `stacked`, bands never mix colors |
| `x_min` | `float` | Line and bar charts: what the first and last point stand for, in annotation x units; equal: annotation x is the point's index |
| `x_max` | `float` | Line and bar charts: what the first and last point stand for, in annotation x units; equal: annotation x is the point's index |

## <a id="dot-matrix-chart"></a>Dot-matrix chart

A chart that draws values as a grid of dots, lit up to each column's value and dim above it, with a readout under the pointer.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dot-matrix-chart-dark.png"><img src="img/dot-matrix-chart-light.png" alt="Dot-matrix chart" width="640"></picture>

```python
import math

import cui

steps = cui.DotSeries(
    [50 + 40 * math.sin(i / 9) for i in range(72)], "Steps", accent=True
)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.dot_chart("steps", [steps], 72, min=0, max=100, height=230)


cui.App("Dot-matrix chart", 640, 280).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dot-matrix-chart)

### <a id="dot_chart"></a>`dot_chart`

```python
ui.dot_chart(id: str, series: Sequence[DotSeries], count: int, *, ...) -> DotChartResult
```

A chart that draws values as a grid of dots, lit up to each column's value and dim above it, with a readout under the pointer.

Records: [`DotChartResult`](../reference/records.md#dotchartresult), [`DotSeries`](../reference/records.md#dotseries)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | The plot and its labels, default 200 |
| `x_min` | `float` | What the first and last sample stand for; equal: 0 to count - 1 |
| `x_max` | `float` | What the first and last sample stand for; equal: 0 to count - 1 |
| `x_units` | `int` | One of `cui.AXIS_NUMBER` or `cui.AXIS_HOURS`. |
| `x_format` | `str` | X labels with `cui.AXIS_NUMBER`, default "%g" |
| `x_step` | `float` | Spacing of the x labels in x units; 0 picks one that fits |
| `min` | `float` | Value range when min != max; otherwise 0 to the largest stacked value |
| `max` | `float` | Value range when min != max; otherwise 0 to the largest stacked value |
| `format` | `str` | Values in the readout, default "%.0f" |
| `unit` | `str` | After values in the readout, e.g. "MG" |
| `pitch` | `float` | Distance between dot centers in points, default 6 |
| `no_grid` | `bool` | Hides the dim dots of the empty grid |
| `no_axis` | `bool` | Hides the x labels, e.g. when an event track under the chart has them |
| `no_readout` | `bool` | No value label under the pointer |

## <a id="dot-matrix-display"></a>Dot-matrix display

Text drawn with a 5 by 7 dot font, for clocks, counters and status lines.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dot-matrix-display-dark.png"><img src="img/dot-matrix-display-light.png" alt="Dot-matrix display" width="260"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.dot_display("12:45", pitch=6, accent=True)


cui.App("Dot-matrix display", 260, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dot-matrix-display)

### <a id="dot_display"></a>`dot_display`

```python
ui.dot_display(text: str, *, ...) -> None
```

Dot-matrix display: text drawn with a 5 by 7 dot font, for clocks, counters and status lines. Printable ASCII, the degree sign and the middle dot have glyphs; anything else is a box. Unlit dots show dimly unless `no_dim` is set. In a box narrower than the text, the dots shrink to fit, or with `marquee` the text scrolls.

| Option | Type | Description |
|---|---|---|
| `pitch` | `float` | Distance between dot centers in points, default 4 |
| `color` | `ColorLike` | Lit dots; unset: the foreground |
| `accent` | `bool` | Lit dots in the accent color |
| `no_dim` | `bool` | Hides the unlit dots |
| `marquee` | `bool` | Scrolls text that is wider than the box instead of shrinking it |
| `align` | `int` | Where the text sits in a wider box, default start |
| `width` | `SizeLike` | Default fit to the text |

## <a id="event-track"></a>Event track

A time axis with moments on it as dots, which people drag, add with a click and remove with a double-click.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/event-track-dark.png"><img src="img/event-track-light.png" alt="Event track" width="600"></picture>

```python
import cui

cups = [8.0, 11.0, 12.25]
selected = cui.Ref(-1)


def build(ui: cui.Context) -> None:
    global cups
    with ui.column(pad=20, gap=12):
        _, cups = ui.event_track(
            "cups", cups, 8, 6, 24, step=0.25, units=cui.AXIS_HOURS, selected=selected
        )


cui.App("Event track", 600, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/event-track)

### <a id="event_track"></a>`event_track`

```python
ui.event_track(
    id: str,
    times: Sequence[float],
    capacity: int,
    min: float,
    max: float,
    *,
    ...,
) -> tuple[EventTrackResult, list[float]]
```

Event track: moments on a time axis, as dots you drag along it. A click on an empty spot adds an event there and a double-click on one removes it. You own the array: the track keeps it sorted, edits it in place and never grows it past `capacity`.

Keys, once it is focused: Left and Right move the selected event a step (Shift: ten), Up and Down select the previous and next event, Enter adds one a step after the selected one, Delete or Backspace removes it, and Esc clears the selection.

Records: [`EventTrackResult`](../reference/records.md#eventtrackresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `step` | `float` | Events snap to multiples of this from `min`; 0 does not snap |
| `units` | `int` | One of `cui.AXIS_NUMBER` or `cui.AXIS_HOURS`. |
| `format` | `str` | Labels with `cui.AXIS_NUMBER`, default "%g" |
| `label_step` | `float` | Spacing of the axis labels; 0 picks one that fits |
| `selected` | `Ref[int]` | The selected event or -1, kept by you; `None` keeps it in the track |
| `no_add` | `bool` | Clicks and Enter do not add events |
| `no_remove` | `bool` | Double-clicks and Delete do not remove events |
| `no_axis` | `bool` | Hides the axis labels under the dots |

## <a id="readout"></a>Readout

One figure as an instrument shows it: a small label, the value in the monospaced font with its unit, and a line of context.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/readout-dark.png"><img src="img/readout-light.png" alt="Readout" width="480"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=40):
            ui.readout("Speed", "88", unit="km/h", detail="Limit 100")
            ui.readout("Battery", "64", unit="%", accent=True)


cui.App("Readout", 480, 140).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/readout)

### <a id="readout"></a>`readout`

```python
ui.readout(label: str, value: str, *, ...) -> None
```

Readout: one figure as an instrument shows it. A small label, the value in the monospaced font with its unit, and a muted line of context under it.

| Option | Type | Description |
|---|---|---|
| `unit` | `str` | After the value, smaller and muted, e.g. "MG" |
| `detail` | `str` | A muted line under the value; `None` for none |
| `size` | `int` | The value's size: `cui.SIZE_SM` 17, `cui.SIZE_MD` 28 (default), `cui.SIZE_LG` 44 points |
| `tone` | `int` | The value's color; 0 is the foreground |
| `accent` | `bool` | The value in the accent color |
| `align` | `int` | Default start |
| `width` | `SizeLike` | Default fit |
