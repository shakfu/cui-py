# Charts

## <a id="bar-list-and-activity-rings"></a>Bar list and activity rings

A ranked list with a bar behind each row, and concentric rings that fill toward a goal.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/bar-list-and-activity-rings-dark.png"><img src="img/bar-list-and-activity-rings-light.png" alt="Bar list and activity rings" width="560"></picture>

```python
import cui

channels = [
    cui.VizItem("Search", 52),
    cui.VizItem("Direct", 31),
    cui.VizItem("Social", 17),
]
rings = [
    cui.VizItem("Move", 0.8),
    cui.VizItem("Exercise", 0.6),
    cui.VizItem("Stand", 0.9),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.bar_list("channels", channels)
        ui.activity_rings("today", rings, size=110, legend=True)


cui.App("Bar list and activity rings", 560, 280).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/bar-list-and-activity-rings)

### <a id="bar_list"></a>`bar_list`

```python
ui.bar_list(id: str, items: Sequence[VizItem], *, ...) -> int
```

Bar list: ranked horizontal bars. Rows are keyed by label, so when the values change the bars grow and the rows slide to their new rank.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `max_rows` | `int` | Shows only this many rows from the top; 0 shows all |
| `keep_order` | `bool` | Keeps the items in the order given instead of sorting them largest first |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

### <a id="activity_rings"></a>`activity_rings`

```python
ui.activity_rings(id: str, rings: Sequence[VizItem], *, ...) -> int
```

Activity rings: concentric progress rings; values past 1 keep winding.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Size in points; 0 uses the component's own. |
| `thickness` | `float` | Width of each ring in points; 0 uses a tenth of `size`, at least 8 |
| `center` | `str` | Large text in the middle of the rings, e.g. a total |
| `caption` | `str` | Small muted text under `center`; shown only with `center` |
| `legend` | `bool` | Names and shares beside the rings |

## <a id="calendar-heatmap"></a>Calendar heatmap

A year of days as small squares colored by activity.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/calendar-heatmap-dark.png"><img src="img/calendar-heatmap-light.png" alt="Calendar heatmap" width="760"></picture>

```python
import datetime

import cui

start = datetime.date(2026, 1, 1)
commits = [float(i * 7 % 11 if i % 7 < 5 else 0) for i in range(300)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.calendar_heatmap("commits", start, commits, unit="commits")


cui.App("Calendar heatmap", 760, 210).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/calendar-heatmap)

### <a id="calendar_heatmap"></a>`calendar_heatmap`

```python
ui.calendar_heatmap(id: str, start: DateLike, values: Sequence[float], *, ...) -> int
```

Calendar heatmap: one cell per day from start, weeks as columns, in five levels, with month and weekday labels and a Less / More legend.

| Option | Type | Description |
|---|---|---|
| `cell` | `float` | Size of a day's square in points, default 11 |
| `color` | `ColorLike` | The top step, default the accent |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `unit` | `str` | A unit shown after the value. |

## <a id="candlestick-chart"></a>Candlestick chart

Open, high, low and close per period, for prices.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/candlestick-chart-dark.png"><img src="img/candlestick-chart-light.png" alt="Candlestick chart" width="640"></picture>

```python
import random

import cui

rng = random.Random(4)
price = 100.0
candles = []
for _ in range(40):
    close = price + rng.uniform(-4, 4.4)
    high, low = max(price, close) + 2, min(price, close) - 2
    candles.append(cui.Candle(price, high, low, close, rng.uniform(1e3, 9e3)))
    price = close


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.candlestick("price", candles, height=270)


cui.App("Candlestick chart", 640, 320).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/candlestick-chart)

### <a id="candlestick"></a>`candlestick`

```python
ui.candlestick(id: str, candles: Sequence[Candle], *, ...) -> int
```

Returns the candle under the crosshair (pointer or keys), or -1.

Records: [`Candle`](../reference/records.md#candle), [`Series`](../reference/records.md#series)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 320 |
| `labels` | `Sequence[str]` | One per candle (dates or times): the time axis and the tooltip |
| `format` | `str` | Prices, default "%.2f" |
| `overlays` | `Sequence[Series]` | Series drawn as lines over the candles; at most 4 |
| `no_volume` | `bool` | Volume bars show when any candle has volume |
| `ohlc` | `bool` | OHLC bars instead of candle bodies |
| `up` | `ColorLike` | Default the success and danger colors |
| `down` | `ColorLike` | Default the success and danger colors |

## <a id="charts"></a>Charts

Line, bar and donut charts and sparklines, with axes, a crosshair and a tooltip on hover.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/charts-dark.png"><img src="img/charts-light.png" alt="Charts" width="640"></picture>

```python
import cui

orders = cui.Series("Orders", [32, 41, 38, 55, 61, 58])
returns = cui.Series("Returns", [4, 6, 3, 8, 7, 5])
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.bar_chart("orders", [orders, returns], labels=months, height=200)
        with ui.row(gap=24):
            ui.donut_chart(
                "share", [52, 31, 17], ["Search", "Direct", "Social"], height=180
            )
            ui.sparkline([3, 5, 4, 7, 6, 9], 140, 40, cui.COLOR_ACCENT)


cui.App("Charts", 640, 470).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/charts)

### <a id="bar_chart"></a>`bar_chart`

```python
ui.bar_chart(id: str, series: Sequence[Series], *, ...) -> None
```

Vertical bars, grouped by category.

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

### <a id="donut_chart"></a>`donut_chart`

```python
ui.donut_chart(id: str, values: Sequence[float], labels: Sequence[str], *, ...) -> None
```

A ring divided by value, with a legend.

Records: [`ChartAnnotation`](../reference/records.md#chartannotation)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 220 |
| `labels_` | `Sequence[str]` | X axis labels |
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

### <a id="sparkline"></a>`sparkline`

```python
ui.sparkline(
    values: Sequence[float],
    width: SizeLike,
    height: float,
    color: ColorLike,
) -> None
```

A small line chart without axes.

## <a id="funnel-split-bar-and-waffle"></a>Funnel, split bar and waffle

Three charts for shares: a funnel for the steps of a conversion, a single bar split into parts, and a waffle of 100 squares.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/funnel-split-bar-and-waffle-dark.png"><img src="img/funnel-split-bar-and-waffle-light.png" alt="Funnel, split bar and waffle" width="640"></picture>

```python
import cui

stages = [
    cui.VizItem("Visits", 1200),
    cui.VizItem("Trials", 420),
    cui.VizItem("Sales", 130),
]
share = [cui.VizItem("Rent", 48), cui.VizItem("Food", 32), cui.VizItem("Fun", 20)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.funnel("sales", stages, height=160)
        ui.split_bar("budget", share)
        ui.waffle("budget-grid", share)


cui.App("Funnel, split bar and waffle", 640, 470).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/funnel-split-bar-and-waffle)

### <a id="funnel"></a>`funnel`

```python
ui.funnel(id: str, stages: Sequence[VizItem], *, ...) -> int
```

Funnel: stages narrowing by value, with the conversion between them.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

### <a id="waffle"></a>`waffle`

```python
ui.waffle(id: str, items: Sequence[VizItem], *, ...) -> int
```

Waffle: a 10 x 10 grid of squares split by share, with a legend.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `cell` | `float` | Size of a square in points, default 18 |
| `columns` | `int` | Squares per row, at most 60; default 10 |
| `rows` | `int` | Rows of squares, at most 60; default 10 |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |

### <a id="split_bar"></a>`split_bar`

```python
ui.split_bar(id: str, items: Sequence[VizItem], *, ...) -> int
```

Split bar: one bar split into parts, with a legend of values and shares.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `no_legend` | `bool` | Hides the legend. |

## <a id="heatmap"></a>Heatmap

A grid of cells colored by value, for one category against another.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/heatmap-dark.png"><img src="img/heatmap-light.png" alt="Heatmap" width="520"></picture>

```python
import cui

load = [float((r * 5 + c * 3) % 17) for r in range(5) for c in range(14)]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.heatmap("load", load, 5, 14)


cui.App("Heatmap", 520, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/heatmap)

### <a id="heatmap"></a>`heatmap`

```python
ui.heatmap(id: str, values: Sequence[float], rows: int, cols: int, *, ...) -> int
```

Heatmap: a rows x cols matrix (values\[row \* cols + col\]) in five steps from the empty surface to the accent, with the range and a Less / More key below.

| Option | Type | Description |
|---|---|---|
| `cell` | `float` | Cell size, default fits the width |
| `min` | `float` | Value range, default the data's |
| `max` | `float` | Value range, default the data's |
| `color` | `ColorLike` | The top step, default the accent; the steps mix toward it from the empty surface |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |

## <a id="radial-gauge"></a>Radial gauge

One value on an arc, for dashboards: load, speed, temperature, a score against a goal. The number is the hero; the arc around it says how full.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/radial-gauge-dark.png"><img src="img/radial-gauge-light.png" alt="Radial gauge" width="360"></picture>

```python
import cui

bands = [
    cui.GaugeBand(60, cui.TONE_SUCCESS, "Good"),
    cui.GaugeBand(85, cui.TONE_WARNING, "Warm"),
    cui.GaugeBand(100, cui.TONE_DANGER, "Hot"),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.radial_gauge("cpu", 72, 0, 100, label="CPU", unit="C", bands=bands, size=200)


cui.App("Radial gauge", 360, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/radial-gauge)

### <a id="radial_gauge"></a>`radial_gauge`

```python
ui.radial_gauge(id: str, value: float, min: float, max: float, *, ...) -> None
```

One value on an arc, for dashboards: load, speed, temperature, a score against a goal. The number is the hero; the arc around it says how full.

Records: [`GaugeBand`](../reference/records.md#gaugeband)

| Option | Type | Description |
|---|---|---|
| `label` | `str` | Under the value |
| `format` | `str` | The value, the ends and the target, default whole numbers with large ones shortened (1.8k) |
| `unit` | `str` | After the value, smaller and muted |
| `size` | `float` | Width, default 200; the height follows the sweep |
| `sweep` | `float` | Degrees of arc, default 270 (90 to 300); the ring is always a full turn |
| `bands` | `Sequence[GaugeBand]` | Colored stretches of the arc, each from the one before up to its `to`; at most 16 |
| `ticks` | `int` | -1 hides the min and max labels at the ends of the arc |
| `target` | `float` | A marker on the arc, when show\_target is set |
| `show_target` | `bool` | Draws the marker at `target`, labelled with its value (arc style) |
| `no_needle` | `bool` | Kept for older code; no style has a needle |
| `style` | `int` | `cui.GAUGE_AUTO` picks segments with `bands`, else the arc |
| `detail` | `str` | A muted line under the gauge, e.g. "190 of 500 GB"; `None` for none |
| `color` | `ColorLike` | The value's color; unset: the band the value is in, else the accent (the ring: the first series color) |

## <a id="sankey"></a>Sankey

Flows between stages, drawn as ribbons whose width follows the amount.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/sankey-dark.png"><img src="img/sankey-light.png" alt="Sankey" width="640"></picture>

```python
import cui

nodes = ["Salary", "Budget", "Rent", "Food", "Savings"]
links = [
    cui.SankeyLink(0, 1, 100),
    cui.SankeyLink(1, 2, 45),
    cui.SankeyLink(1, 3, 25),
    cui.SankeyLink(1, 4, 30),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.sankey("money", nodes, links, height=260)


cui.App("Sankey", 640, 320).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/sankey)

### <a id="sankey"></a>`sankey`

```python
ui.sankey(id: str, nodes: Sequence[str], links: Sequence[SankeyLink], *, ...) -> int
```

Returns the clicked node index, node\_count + the clicked input link index, or -1.

Records: [`SankeyLink`](../reference/records.md#sankeylink)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `node_width` | `float` | Width of the node bars in points, default 6 |
| `node_colors` | `Sequence[ColorLike]` | One per node, colored by meaning; `None`, or an unset entry, falls back to the palette for outcomes and neutral gray for sources and steps |

## <a id="scatter-and-bubble"></a>Scatter and bubble

Points on two axes, with an optional third value as the size of each bubble.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/scatter-and-bubble-dark.png"><img src="img/scatter-and-bubble-light.png" alt="Scatter and bubble" width="600"></picture>

```python
import cui

cities = cui.ScatterSeries("Cities", [(1, 3), (2, 5), (4, 4), (6, 8)], [3, 8, 4, 12])
towns = cui.ScatterSeries("Towns", [(1, 1), (3, 2), (5, 3)])


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.scatter_chart(
            "places", [cities, towns], x_label="Area", y_label="People", height=280
        )


cui.App("Scatter and bubble", 600, 340).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/scatter-and-bubble)

### <a id="scatter_chart"></a>`scatter_chart`

```python
ui.scatter_chart(id: str, series: Sequence[ScatterSeries], *, ...) -> int
```

Points on two axes, with an optional third value as the size of each bubble.

Records: [`ScatterSeries`](../reference/records.md#scatterseries)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `x_label` | `str` | Title under the x axis; also names the x value in the tooltip |
| `y_label` | `str` | Title above the y axis; also names the y value in the tooltip |
| `x_format` | `str` | Printf format for the x axis labels and the tooltip |
| `y_format` | `str` | Printf format for the y axis labels and the tooltip |
| `no_legend` | `bool` | Hides the legend. |

## <a id="treemap-and-radar"></a>Treemap and radar

A treemap shows the parts of a whole as rectangles sized by value. A radar chart compares items across several axes.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/treemap-and-radar-dark.png"><img src="img/treemap-and-radar-light.png" alt="Treemap and radar" width="720"></picture>

```python
import cui

disk = [
    cui.VizItem("Photos", 64),
    cui.VizItem("Apps", 31),
    cui.VizItem("Music", 21),
    cui.VizItem("Mail", 8),
]
skills = [cui.Series("Ada", [9, 7, 6, 8, 5]), cui.Series("Grace", [6, 9, 8, 5, 7])]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=24):
            ui.treemap("disk", disk, width=340, height=280)
            ui.radar_chart(
                "skills", skills, ["Math", "Code", "Design", "Write", "Speak"], size=260
            )


cui.App("Treemap and radar", 720, 340).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/treemap-and-radar)

### <a id="treemap"></a>`treemap`

```python
ui.treemap(id: str, items: Sequence[VizItem], *, ...) -> int
```

Rectangles sized by value. Returns the index of the one clicked, or -1.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 300 |
| `format` | `str` | The values, e.g. "%.0f KB" |
| `selected` | `Ref[int]` | The selected item or -1, kept by you; a click selects, a second click clears. `None`: no selection |

### <a id="radar_chart"></a>`radar_chart`

```python
ui.radar_chart(id: str, series: Sequence[Series], axes: Sequence[str], *, ...) -> int
```

Radar chart: series over shared axes (series\[i\].values\[axis\]), light fills with crisp outlines on hairline rings. The last series shows its points, or the one nearest the pointer, with a chip of the hovered value.

Records: [`Series`](../reference/records.md#series)

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Size in points; 0 uses the component's own. |
| `max` | `float` | Value at the outer ring; 0 picks a round number above the largest value |
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `no_legend` | `bool` | Hides the legend. |
