# Drawing and images

## Canvas

`ui.canvas` reserves a box and calls your function to paint it, after layout. The `draw_*` methods work only there:

```python
import math

import cui

def build(ui: cui.Context) -> None:
    def paint(r: cui.Rect) -> None:
        ui.draw_rect(r, 8, cui.COLOR_SURFACE_MUTED)
        points = [
            (r.x + r.w * i / 60, r.y + r.h / 2 - math.sin(i / 6) * r.h / 3)
            for i in range(61)
        ]
        ui.draw_polyline(points, 2, cui.COLOR_ACCENT, False)

    result = ui.canvas("wave", cui.FILL, 120, paint)
    if result.clicked:
        print(result.mouse)

cui.App("Wave", 480, 160).run(build)
```

- `r` is in window points. Add `r.x` and `r.y` to your coordinates.

- The result says whether the pointer is over the canvas, presses it or clicked it, and where it is.

- `focusable=True` lets Tab reach the canvas.

- `ui.push_clip(r)` and `ui.pop_clip()` limit drawing to a rectangle.

The [drawing methods](../reference/context.md#drawing) are lines, polygons, circles, arcs, rectangles, gradients, shadows, text, icons, emoji and images.

## Animation

`ui.animate` moves a value towards a target and asks for frames while it moves:

```python
open_ = False

def build(ui: cui.Context) -> None:
    global open_
    if ui.button("Toggle"):
        open_ = not open_
    width = ui.animate(ui.make_id("bar"), 300 if open_ else 60)
    with ui.box(width=width, height=12, radius=6, bg=cui.COLOR_ACCENT):
        pass
```

For motion that never ends, call `ui.request_wakeup(1 / 30)` in each frame and use `ui.time()`.

## Images

Load an image once and keep its number:

```python
pixels = bytes([200, 80, 40, 255]) * (64 * 64)

app = cui.App("Image", 200, 160)
picture = app.ui.image_create(64, 64, pixels)

def build(ui: cui.Context) -> None:
    ui.image(picture, width=64, height=64, radius=8)

app.run(build)
```

- `image_load(path)` reads a PNG or JPEG file and returns the image, its width and its height.

- `image_create` takes any buffer of RGBA bytes, including a NumPy array of shape `(height, width, 4)` and type `uint8`.

- `image_update` replaces part of an image, for video or a plot that changes.

- `image_destroy` frees it.
