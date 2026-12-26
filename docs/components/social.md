# Conversation and media

## <a id="carousel"></a>Carousel

A strip of slides the user drags or steps through, one at a time.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/carousel-dark.png"><img src="img/carousel-light.png" alt="Carousel" width="520"></picture>

```python
import cui

slide = 0


def build(ui: cui.Context) -> None:
    global slide
    with ui.column(pad=20, gap=12):
        with ui.carousel("tips", 3, slide, height=180) as c:
            for i in range(3):
                with ui.carousel_slide(), ui.card(pad=24, height=cui.FILL):
                    ui.heading(f"Tip {i + 1}", 3)
                    ui.text("Drag, or use the arrows.")
        slide = c.index


cui.App("Carousel", 520, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/carousel)

### <a id="carousel"></a>`carousel`

```python
ui.carousel(id: str, count: int, index: int, *, ...) -> CarouselScope
```

Slides the user swipes, drags, scrolls or pages with the arrows and dots. Build every slide in it with `carousel_slide`.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `index: int`.

| Option | Type | Description |
|---|---|---|
| `height` | `float` | Height in points; 0 uses the component's own. |
| `auto_advance` | `float` | Seconds on a slide before it moves to the next, paused while hovered; 0 turns it off |
| `gap` | `float` | Space between the items, in points. |
| `no_arrows` | `bool` | Hides the previous and next arrows that show on hover |
| `no_dots` | `bool` | Hides the row of page dots under the slides |
| `loop` | `bool` | Past the last slide comes the first again, and back from the first the last |

### <a id="carousel_slide"></a>`carousel_slide`

```python
ui.carousel_slide() -> CarouselSlideScope
```

One slide of a `carousel`.

Use it in a `with` statement.

## <a id="chat"></a>Chat

Message bubbles for a conversation, with grouping, dividers and a typing indicator.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chat-dark.png"><img src="img/chat-light.png" alt="Chat" width="520"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.chat_divider("Today")
        ui.chat_message("Is the build green?", author="Ada", time="09:12")
        ui.chat_message("Yes, all tests pass.", mine=True, status="Read")
        ui.typing_indicator("Ada")


cui.App("Chat", 520, 300).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/chat)

### <a id="chat_message"></a>`chat_message`

```python
ui.chat_message(text: str, *, ...) -> None
```

Chat message bubble. Consecutive messages from one person set grouped so they stack tightly and show the avatar once.

| Option | Type | Description |
|---|---|---|
| `mine` | `bool` | Right aligned, accent bubble |
| `author` | `str` | Name above the first bubble of a group |
| `time` | `str` | Shown after the author's name; on your own messages after `status` |
| `status` | `str` | Under your own last message, e.g. "Read" |
| `grouped` | `bool` | Continues the previous message |
| `last_in_group` | `bool` | Shows the avatar (others) and status (mine) |
| `avatar` | `int` | Picture for the sender's avatar instead of initials (other people's messages) |
| `markdown` | `bool` | Render the text with `ui.markdown` (compact, as wide as it needs) |

### <a id="chat_divider"></a>`chat_divider`

```python
ui.chat_divider(label: str) -> None
```

A line with a label between messages, such as a date.

### <a id="typing_indicator"></a>`typing_indicator`

```python
ui.typing_indicator(name: str) -> None
```

Moving dots that show `name` is typing.

## <a id="comments"></a>Comments

A comment with its author, time, replies indented under it and a like button.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/comments-dark.png"><img src="img/comments-light.png" alt="Comments" width="520"></picture>

```python
import cui

likes, liked = cui.Ref(3), cui.Ref(False)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        action = ui.comment(
            "c1", "Ada", "This is much faster.", time="2 h", likes=likes, liked=liked
        )
        ui.comment("c2", "Grace", "Agreed.", time="1 h", depth=1)
        if action & cui.COMMENT_REPLY:
            ui.toast("Reply to Ada")


cui.App("Comments", 520, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/comments)

### <a id="comment"></a>`comment`

```python
ui.comment(id: str, author: str, text: str, *, ...) -> int
```

A comment with its author, time, replies indented under it and a like button.

| Option | Type | Description |
|---|---|---|
| `time` | `str` | Muted text after the author's name, e.g. "2h ago" |
| `depth` | `int` | 0 for a top level comment; each level indents a reply 44 points under a connector line |
| `likes` | `Ref[int]` | The like count, shown beside the heart; changed with `*liked`. May be `None` |
| `liked` | `Ref[bool]` | Whether you liked it: tints the heart and flips on a click. `None`: the click is only reported |
| `edited` | `bool` | Adds "edited" after the time |
| `badge` | `str` | Small badge after the author's name, e.g. "Author" |

## <a id="image-compare-and-card-stack"></a>Image compare and card stack

A divider that reveals one picture over another, and a stack of cards the user swipes through.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/image-compare-and-card-stack-dark.png"><img src="img/image-compare-and-card-stack-light.png" alt="Image compare and card stack" width="640"></picture>

```python
import cui


def picture(red: int) -> bytes:
    return bytes(
        v for y in range(64) for x in range(96) for v in (red, x * 2, y * 3, 255)
    )


images: list[int] = []
position = 0.5


def build(ui: cui.Context) -> None:
    global position
    with ui.column(pad=20, gap=12):
        if not images:
            images.extend(ui.image_create(96, 64, picture(red)) for red in (40, 220))
        with ui.row(gap=32):
            _, position = ui.image_compare(
                "edit", images[0], images[1], position, width=300, height=200
            )
            with ui.card_stack("cards", 3, width=220, height=170):
                for depth in reversed(range(3)):
                    with ui.card_stack_item(depth), ui.column(pad=16):
                        ui.heading(f"Card {depth + 1}", 4)


cui.App("Image compare and card stack", 640, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/image-compare-and-card-stack)

### <a id="card_stack"></a>`card_stack`

```python
ui.card_stack(id: str, count: int, *, ...) -> CardStackScope
```

Card stack: a deck where the top card can be flicked away left or right. Build `count` cards; card 0 is the top. end returns -1 or 1 on the frame the top card leaves (to the left or right), else 0.

Use it in a `with` statement. Its attributes: `result: int | None`.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `visible` | `int` | Cards of the deck that show at once, default 3 |

### <a id="card_stack_item"></a>`card_stack_item`

```python
ui.card_stack_item(depth: int) -> CardStackItemScope
```

One card of a `card_stack`; `depth` 0 is the top.

Use it in a `with` statement.

### <a id="image_compare"></a>`image_compare`

```python
ui.image_compare(
    id: str,
    before: int,
    after: int,
    pos: float,
    *,
    ...,
) -> tuple[bool, float]
```

Before and after: drag the divider to compare two images. pos is 0..1.

Returns `(changed, pos)`.

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `before_label` | `str` | Caption in the top left corner, default "Before" |
| `after_label` | `str` | Caption in the top right corner, default "After" |
| `aspect` | `float` | The images' width / height: they are cropped to fill, never stretched |

## <a id="image-viewer-and-cropper"></a>Image viewer and cropper

A picture you can zoom and pan, and a crop tool with a frame you drag.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/image-viewer-and-cropper-dark.png"><img src="img/image-viewer-and-cropper-light.png" alt="Image viewer and cropper" width="720"></picture>

```python
import cui

pixels = bytes(
    v for y in range(64) for x in range(96) for v in (x * 2, 120, y * 3, 255)
)
image = 0
view = cui.ImageView()
crop = cui.Rect(16, 8, 48, 40)


def build(ui: cui.Context) -> None:
    global image, view, crop
    with ui.column(pad=20, gap=12):
        if not image:
            image = ui.image_create(96, 64, pixels)
        with ui.row(gap=24):
            _, view = ui.image_viewer(
                "photo", image, 96, 64, view, width=320, height=280
            )
            _, crop = ui.cropper("crop", image, 96, 64, crop, width=320, height=280)


cui.App("Image viewer and cropper", 720, 340).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/image-viewer-and-cropper)

### <a id="image_viewer"></a>`image_viewer`

```python
ui.image_viewer(
    id: str,
    tex: int,
    image_w: int,
    image_h: int,
    view: ImageView,
    *,
    ...,
) -> tuple[bool, ImageView]
```

Returns true when the view changed.

Returns `(changed, view)`.

Records: [`ImageView`](../reference/records.md#imageview)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default the width it gets and 360 |
| `height` | `SizeLike` | Default the width it gets and 360 |
| `max_zoom` | `float` | Default 16 (1600%) |
| `no_toolbar` | `bool` | The zoom buttons and percentage in the corner |
| `checkerboard` | `bool` | A grid behind transparent images |

### <a id="cropper"></a>`cropper`

```python
ui.cropper(
    id: str,
    tex: int,
    image_w: int,
    image_h: int,
    crop: RectLike,
    *,
    ...,
) -> tuple[bool, Rect]
```

Returns true when the crop changed.

Returns `(changed, crop)`.

Records: [`Rect`](../reference/records.md#rect)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Default the width it gets and 360 |
| `height` | `SizeLike` | Default the width it gets and 360 |
| `aspect` | `float` | Width / height to keep, 0 for free |
| `round` | `bool` | A round mask, for avatars (keeps a 1:1 aspect) |
| `min_size` | `float` | Smallest side, image pixels; default 16 |

## <a id="presence-counter-and-ticker"></a>Presence, counter and ticker

Small live pieces: who is here now, a number that rolls when it changes, and a line of text that scrolls past.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/presence-counter-and-ticker-dark.png"><img src="img/presence-counter-and-ticker-light.png" alt="Presence, counter and ticker" width="520"></picture>

```python
import cui

people = [cui.PresenceUser("Ada"), cui.PresenceUser("Grace", idle=True)]
stocks = [
    cui.TickerItem("ACME", "104.20", 1.8),
    cui.TickerItem("GLOBEX", "88.10", -0.6),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.presence("here", people, 4, 32)
        ui.counter("visits", 12874, size=32, group_thousands=True)
        ui.ticker("stocks", stocks)


cui.App("Presence, counter and ticker", 520, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/presence-counter-and-ticker)

### <a id="presence"></a>`presence`

```python
ui.presence(
    id: str,
    users: Sequence[PresenceUser],
    max_visible: int,
    size: float,
) -> None
```

Avatars of the people who are here, with a status ring.

Records: [`PresenceUser`](../reference/records.md#presenceuser)

### <a id="counter"></a>`counter`

```python
ui.counter(id: str, value: float, *, ...) -> None
```

Odometer: a number whose digits roll to their new values.

| Option | Type | Description |
|---|---|---|
| `format` | `str` | A printf format for the values, such as `"%.0f ms"`. |
| `size` | `float` | Size in points; 0 uses the component's own. |
| `font` | `int` | Default `cui.FONT_DISPLAY` |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |
| `group_thousands` | `bool` | Commas between thousands: 48210 shows as 48,210 |

### <a id="ticker"></a>`ticker`

```python
ui.ticker(id: str, items: Sequence[TickerItem], *, ...) -> None
```

Items that scroll past.

Records: [`TickerItem`](../reference/records.md#tickeritem)

| Option | Type | Description |
|---|---|---|
| `speed` | `float` | Points per second, default 40 |
| `height` | `float` | Height in points; 0 uses the component's own. |
