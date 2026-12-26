# Feedback

## <a id="alert"></a>Alert

An inline message in a tone of information, success, warning or danger, which can be dismissed.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/alert-dark.png"><img src="img/alert-light.png" alt="Alert" width="520"></picture>

```python
import cui

failed = True


def build(ui: cui.Context) -> None:
    global failed
    with ui.column(pad=20, gap=12):
        ui.alert(
            "Saved", description="Your changes are on disk.", tone=cui.TONE_SUCCESS
        )
        ui.alert("Low disk space", description="2 GB left.", tone=cui.TONE_WARNING)
        if failed:
            failed = ui.alert("Upload failed", tone=cui.TONE_DANGER, dismissible=True)


cui.App("Alert", 520, 270).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/alert)

### <a id="alert"></a>`alert`

```python
ui.alert(title: str, *, ...) -> bool
```

Inline alert. Returns false once dismissed (when dismissible).

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `dismissible` | `bool` | Shows a close button. |

## <a id="banner-and-countdown"></a>Banner and countdown

A full-width announcement that can be dismissed, and a countdown to a moment in time.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/banner-and-countdown-dark.png"><img src="img/banner-and-countdown-light.png" alt="Banner and countdown" width="620"></picture>

```python
import cui

showing = True


def build(ui: cui.Context) -> None:
    global showing
    with ui.column(pad=20, gap=12):
        _, showing = ui.banner(
            "Version 2 is out", showing, action="Read more", dismissible=True
        )
        ui.countdown("sale", 93784)


cui.App("Banner and countdown", 620, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/banner-and-countdown)

### <a id="banner"></a>`banner`

```python
ui.banner(text: str, open: bool, *, ...) -> tuple[bool, bool]
```

Announcement banner across the top of a view. Collapses smoothly when dismissed (open becomes false). Returns true when the action is clicked.

Returns `(changed, open)`.

| Option | Type | Description |
|---|---|---|
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `action` | `str` | Label of a button in the banner; the call returns true when it is clicked |
| `dismissible` | `bool` | Shows a close button. |

### <a id="countdown"></a>`countdown`

```python
ui.countdown(id: str, seconds_left: float, *, ...) -> None
```

Countdown: days, hours, minutes and seconds as tiles whose digits roll.

| Option | Type | Description |
|---|---|---|
| `hide_days` | `bool` | No days tile; the hours tile counts the days in (49 hours, not 2 days and 1 hour) |
| `compact` | `bool` | Small tiles joined by colons, without the unit names under them |

## <a id="dither-spinners"></a>Dither spinners

Spinners drawn in dots on an 8×8 ordered dither, each shaped for a kind of wait: a ring for anything, a radar for searching, chevrons for transfers, a page being read for an import. They take the theme's text color on whatever is behind them, so they sit as well in a primary button or a status chip as on a page.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dither-spinners-dark.png"><img src="img/dither-spinners-light.png" alt="Dither spinners" width="460"></picture>

```python
import cui

styles = [cui.SPINNER_ARC, cui.SPINNER_ORBIT, cui.SPINNER_RADAR, cui.SPINNER_PLASMA]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=24):
            for style in styles:
                ui.spinner(48, style=style)


cui.App("Dither spinners", 460, 130).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dither-spinners)

### <a id="spinner"></a>`spinner`

```python
ui.spinner(size: float, *, ...) -> None
```

most styles are square; upload and download are 25/32 as wide as tall, transfer 50/32, bounce 40/28, scan 28/32

| Option | Type | Description |
|---|---|---|
| `style` | `int` | One of the `cui.SPINNER_*` constants. |
| `color` | `ColorLike` | Default the secondary text color for the ring, the text color for dots |
| `track` | `ColorLike` | The dots' base (a comet's ring, a dot matrix's dots), default `color` at 12% |

## <a id="empty-state"></a>Empty state

What to show where there is nothing yet: an icon, a title, a line of help and an action.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/empty-state-dark.png"><img src="img/empty-state-light.png" alt="Empty state" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        if ui.empty_state(
            "No projects",
            icon=cui.ICON_FOLDER,
            description="Projects you create appear here.",
            action="New project",
        ):
            ui.toast("Created")


cui.App("Empty state", 420, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/empty-state)

### <a id="empty_state"></a>`empty_state`

```python
ui.empty_state(title: str, *, ...) -> bool
```

Empty state. Returns true when its action button is clicked.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `description` | `str` | A second line of smaller text. |
| `action` | `str` | Label of a button under the text; the call returns true when it is clicked |

## <a id="onboarding-checklist"></a>Onboarding checklist

A card with a progress ring and steps; the first unfinished step opens to show its description and action button.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/onboarding-checklist-dark.png"><img src="img/onboarding-checklist-light.png" alt="Onboarding checklist" width="460"></picture>

```python
import cui

steps = [
    cui.CheckStep("Create an account", done=True),
    cui.CheckStep("Invite your team", "They get an email.", "Invite"),
    cui.CheckStep("Connect a calendar", action="Connect"),
]


def build(ui: cui.Context) -> None:
    global steps
    with ui.column(pad=20, gap=12):
        _, steps = ui.checklist("start", steps, title="Get started")


cui.App("Onboarding checklist", 460, 340).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/onboarding-checklist)

### <a id="checklist"></a>`checklist`

```python
ui.checklist(id: str, steps: Sequence[CheckStep], *, ...) -> tuple[int, list[CheckStep]]
```

A card with a progress ring and steps; the first unfinished step opens to show its description and action button.

Returns `(changed, steps)`.

Records: [`CheckStep`](../reference/records.md#checkstep)

| Option | Type | Description |
|---|---|---|
| `title` | `str` | Heading of the card, default "Get started" |
| `description` | `str` | A second line of smaller text. |

## <a id="pattern-meter"></a>Pattern meter

A stacked usage bar for storage, budgets and quotas. Every part has a color and its own density of dots, so the bar still reads in grayscale, in print and for people who cannot tell the hues apart.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/pattern-meter-dark.png"><img src="img/pattern-meter-light.png" alt="Pattern meter" width="520"></picture>

```python
import cui

parts = [
    cui.MeterPart("Photos", 64),
    cui.MeterPart("Apps", 31),
    cui.MeterPart("System", 18),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.pattern_meter("disk", parts, total=256, label="Storage", unit="GB")


cui.App("Pattern meter", 520, 170).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/pattern-meter)

### <a id="pattern_meter"></a>`pattern_meter`

```python
ui.pattern_meter(id: str, parts: Sequence[MeterPart], *, ...) -> int
```

A stacked usage bar for storage, budgets and quotas. Every part has a color and its own density of dots, so the bar still reads in grayscale, in print and for people who cannot tell the hues apart.

Records: [`MeterPart`](../reference/records.md#meterpart)

| Option | Type | Description |
|---|---|---|
| `total` | `float` | The whole bar; 0 means the sum of the parts (no free space) |
| `label` | `str` | The title over the bar, e.g. "Storage" |
| `unit` | `str` | After every value, e.g. "GB" |
| `format` | `str` | Printf format of a value, default "%g" |
| `free_label` | `str` | The legend entry of the free space, default "Free"; "" leaves it out |
| `grayscale` | `bool` | Every part in the foreground color, told apart by density alone |
| `no_legend` | `bool` | Hides the legend. |
| `height` | `float` | Points, default 18 |
| `width` | `SizeLike` | Default: fill |

## <a id="progress-meter-spinner-and-skeleton"></a>Progress, meter, spinner and skeleton

Ways to show waiting and amounts: a progress bar, a meter against a limit, a spinner, a gauge and placeholder shapes for content that is loading.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/progress-meter-spinner-and-skeleton-dark.png"><img src="img/progress-meter-spinner-and-skeleton-light.png" alt="Progress, meter, spinner and skeleton" width="460"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.progress(0.6, label="Uploading", show_value=True)
        ui.progress(0, indeterminate=True)
        ui.meter("Storage", 82, 128, "GB")
        ui.gauge("CPU", 0.42, 120)
        ui.skeleton(cui.pct(70), 14)


cui.App("Progress, meter, spinner and skeleton", 460, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/progress-meter-spinner-and-skeleton)

### <a id="progress"></a>`progress`

```python
ui.progress(value: float, *, ...) -> None
```

A bar filled from 0 to 1.

| Option | Type | Description |
|---|---|---|
| `indeterminate` | `bool` | No value: a segment (or with `dither`, a soft band of dots) travels the track |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `height` | `float` | Points, default 6 (8 with `dither`) |
| `label` | `str` | A row above the bar with this name |
| `show_value` | `bool` | A whole percentage at the end of that row |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `dither` | `bool` | Drawn in dots: the fill dissolves over 60 points past its edge, and the pattern drifts forward while the bar is not full; reduced motion holds it still |

### <a id="skeleton"></a>`skeleton`

```python
ui.skeleton(width: SizeLike, height: float) -> None
```

A gray shape that stands in for content still loading.

### <a id="meter"></a>`meter`

```python
ui.meter(label: str, used: float, total: float, unit: str) -> None
```

A bar of `used` out of `total`, with both as text.

### <a id="gauge"></a>`gauge`

```python
ui.gauge(label: str, value: float, size: float) -> None
```

A dial that shows a value from 0 to 1. `size` 0 is 140 points.

## <a id="skeleton-group"></a>Skeleton group

Placeholders for content that is loading, sharing one shine that passes over them together; with dither they are drawn in dots under a passing band of brighter dots.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/skeleton-group-dark.png"><img src="img/skeleton-group-light.png" alt="Skeleton group" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.skeleton_group():
            with ui.row(gap=12):
                ui.skeleton(40, 40)
                with ui.column(gap=8, width=cui.FILL):
                    ui.skeleton(cui.pct(60), 12)
                    ui.skeleton(cui.FILL, 12)


cui.App("Skeleton group", 420, 150).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/skeleton-group)

### <a id="skeleton_group"></a>`skeleton_group`

```python
ui.skeleton_group(*, ...) -> SkeletonGroupScope
```

Skeleton group: placeholders for content that is loading, built inside it with `ui.skeleton` (in rows and columns as the content will be), share one shine that passes over them together. With `dither` they are drawn in dots and a band of brighter dots travels over them, asking for 20 frames a second while on screen; reduced motion holds the band still. Groups nest.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `dither` | `bool` | In dots, with a band of brighter dots passing over them |
| `width` | `SizeLike` | Default: fill |
| `gap` | `float` | Between what is built inside, default 8 |

## <a id="status-spinner"></a>Status spinner

A dither spinner for work that ends: a ring while it runs, then a disc with a check or a cross that holds for a moment and dissolves away.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/status-spinner-dark.png"><img src="img/status-spinner-light.png" alt="Status spinner" width="360"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=24):
            ui.status_spinner("sync", cui.STATUS_BUSY)
            ui.text("Syncing")


cui.App("Status spinner", 360, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/status-spinner)

### <a id="status_spinner"></a>`status_spinner`

```python
ui.status_spinner(id: str, status: int, *, ...) -> bool
```

Status spinner: a dither ring while the status is busy that resolves when the work ends: it fills to a disc in the success color with a check, or the danger color with a cross, holds it for a moment and dissolves away. It keeps its space throughout. Returns true while it shows something, so an app can stop calling it after a result.

Idle shows nothing. Reduced motion shows the ring still and the result at once.

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Points, default 20 |
| `color` | `ColorLike` | The ring while busy, default the text color |
| `keep` | `bool` | The check or cross stays instead of dissolving away |

## <a id="status-tag"></a>Status tag

A tag with an icon, a label and a fill tinted by its state, for a table cell, a card header or a group of tags.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/status-tag-dark.png"><img src="img/status-tag-light.png" alt="Status tag" width="520"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=8):
            ui.status_tag("Pending", cui.TAG_PENDING)
            ui.status_tag("In review", cui.TAG_IN_REVIEW)
            ui.status_tag("Passed", cui.TAG_SUCCESS)
            ui.status_tag("Failed", cui.TAG_FAILED)


cui.App("Status tag", 520, 100).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/status-tag)

### <a id="status_tag"></a>`status_tag`

```python
ui.status_tag(label: str, status: int, *, ...) -> bool
```

A tag with an icon, a label and a fill tinted by its state, for a table cell, a card header or a group of tags.

| Option | Type | Description |
|---|---|---|
| `size` | `int` | `cui.SIZE_SM` is 24 points high, for tables and tag groups; default 30 |
| `removable` | `bool` | The tag becomes a button that shows an x on hover: the call returns true when it is clicked, or on Enter, Delete or Backspace |
| `icon` | `str` | Instead of the state's icon |
| `tone` | `int` | Instead of the state's color; 0 keeps it (gray for `cui.TAG_CUSTOM`) |
| `id` | `str` | Identity of a removable tag when two share a label |

## <a id="toast"></a>Toast

A short message that appears in a corner and goes away by itself, with an optional action.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/toast-dark.png"><img src="img/toast-light.png" alt="Toast" width="460"></picture>

```python
import cui

shown = False


def build(ui: cui.Context) -> None:
    global shown
    with ui.column(pad=20, gap=12):
        if ui.button("Save") or not shown:
            shown = True
            ui.toast("Saved", description="notes.txt", tone=cui.TONE_SUCCESS)


cui.App("Toast", 460, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/toast)

### <a id="toast"></a>`toast`

```python
ui.toast(title: str, *, ...) -> int
```

Queue a toast. Returns a handle; `ui.toast_action_clicked`(handle) tells whether its action button was pressed before the toast started closing.

| Option | Type | Description |
|---|---|---|
| `description` | `str` | A second line of smaller text. |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `duration` | `float` | Seconds, default 4; negative = until dismissed |
| `action` | `str` | Optional action button label |
| `show_timer` | `bool` | A draining line shows how long the action stays (undo) |

### <a id="toast_action_clicked"></a>`toast_action_clicked`

```python
ui.toast_action_clicked(handle: int) -> bool
```

True once after the user pressed the toast's action button.

### <a id="toast_dismiss"></a>`toast_dismiss`

```python
ui.toast_dismiss(handle: int) -> None
```

Closes a toast before its time is up.

## <a id="undo-toast"></a>Undo toast

A toast with an Undo action and a visible timer, for actions that can be taken back.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/undo-toast-dark.png"><img src="img/undo-toast-light.png" alt="Undo toast" width="460"></picture>

```python
import cui

handle = 0
mails = ["Invoice", "Newsletter"]


def build(ui: cui.Context) -> None:
    global handle
    with ui.column(pad=20, gap=12):
        if not handle:
            handle = ui.toast(
                "Mail deleted", action="Undo", duration=8, show_timer=True
            )
        if ui.toast_action_clicked(handle):
            mails.append("Restored")
        for mail in mails:
            ui.list_item(mail, icon=cui.ICON_MAIL)


cui.App("Undo toast", 460, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/undo-toast)
