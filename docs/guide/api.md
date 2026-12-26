# How the API works

The Python names follow the C ones, so CUI's own [guides](https://github.com/yappologistic/CUI/tree/master/docs) apply too.

## Names and options

`cui_button_ex` is `ui.button`, and `CUI_BUTTON_PRIMARY` is `cui.BUTTON_PRIMARY`. Icons are strings: `cui.ICON_PLUS`.

The fields of a C options struct are keyword arguments. One you leave out keeps CUI's default.

```python
import cui

def build(ui: cui.Context) -> None:
    ui.button("Save", variant=cui.BUTTON_PRIMARY, icon=cui.ICON_CHECK)
```

## Values come back

A component that changes a value takes the current one and returns the new one, after its own result:

```python
remember, fruit = True, 0

def build(ui: cui.Context) -> None:
    global remember, fruit
    changed, remember = ui.checkbox("Remember me", remember)
    changed, fruit = ui.select("fruit", ["Apple", "Pear"], fruit)
```

`changed` is true in the frame the user changed it.

## Ref

Some values are options, such as the selected item of a treemap. Pass a [`cui.Ref`](../reference/buffers.md#ref):

```python
picked = cui.Ref(-1)

def build(ui: cui.Context) -> None:
    ui.treemap("disk", [("Photos", 64), ("Music", 21)], selected=picked)
```

Read `picked.value` after the frame, since some components write it when their scope ends.

## Text fields

A field edits a [`cui.TextBuffer`](../reference/buffers.md#textbuffer) in place. Its capacity counts UTF-8 bytes and includes a final zero byte, so 64 holds up to 63 bytes.

## Containers

A container is a `with` block:

```python
def build(ui: cui.Context) -> None:
    with ui.card(pad=16, gap=8):
        ui.text("Inside the card")
```

One that can be closed gives a scope that is false when closed. Skip the content then, and read the state from the scope afterwards:

```python
show = True

def build(ui: cui.Context) -> None:
    global show
    with ui.dialog("Settings", show) as d:
        if d:
            ui.text("Inside the dialog")
    show = d.open
```

## Ids

CUI keeps the state of a component, such as focus or an animation, under an id made from its label or `id`. Two components with one id share that state, so give each row of a list its own scope:

```python
def build(ui: cui.Context) -> None:
    for i, name in enumerate(["Ada", "Ada"]):
        with ui.id_scope(str(i)):
            ui.checkbox(name, False)
```

## Records, colors, sizes and dates

- A list of [records](../reference/records.md) replaces a C array. Each item is a named tuple, a plain tuple or a dict: `cui.VizItem("Music", 21)`, `("Music", 21)` or `{"label": "Music", "value": 21}`.

- A color is `0xRRGGBB`, `(r, g, b)`, `(r, g, b, a)`, or a theme color such as `cui.COLOR_ACCENT`.

- A size is a number of points, `cui.FILL`, `cui.pct(50)` or `cui.grow(2)`. See [Layout](layout.md#sizes).

- A date is a `datetime.date`, or `None` for no date.

## Errors

Misuse that would be undefined behavior in C raises an exception:

- building outside a frame, or inside a paint callback

- drawing outside a paint callback

- ending a frame while a scope is open

- using a closed context

- passing a string that contains a NUL character

- passing arrays of different lengths, or shorter than CUI reads

- building UI or sending input from an input hook

- updating an image outside its bounds

- passing a color channel outside 0 to 255

- writing more text than a buffer holds
