# Headless use and tests

`cui.Context()` has no window. It renders in memory and takes input from your code, so tests need no display.

## Render to a file

```python
import tempfile
from pathlib import Path

import cui

with cui.Context(400, 200, scale=2.0) as ctx:
    for _ in range(2):
        with ctx.frame():
            with ctx.column(pad=24):
                ctx.heading("Report", 2)
    ctx.save_png(Path(tempfile.gettempdir(), "report.png"))
```

Build two frames or more. Components use the layout of the previous frame, so the first one is incomplete. `ctx.render()` returns the pixels as RGBA bytes.

## Test a build function

Keep the state in a class, and pass the context to its `build`:

```python
class Counter:
    def __init__(self) -> None:
        self.n = 0
        self.button = cui.Rect(0, 0, 0, 0)

    def build(self, ui: cui.Context) -> None:
        if ui.button("Add"):
            self.n += 1
        self.button = ui.last_rect()

def test_counter() -> None:
    counter = Counter()
    with cui.Context(300, 100, reduced_motion=True) as ctx:
        def frame() -> None:
            with ctx.frame():
                counter.build(ctx)

        frame()
        frame()
        ctx.input_mouse_move(counter.button.x + 5, counter.button.y + 5)
        frame()
        ctx.input_mouse_button(cui.MOUSE_LEFT, True)
        frame()
        ctx.input_mouse_button(cui.MOUSE_LEFT, False)
        frame()
    assert counter.n == 1

test_counter()
```

- Give each input its own frame, as a user would.

- `reduced_motion=True` skips animations, so results do not depend on time.

- `ctx.input_text("abc")` types, and `ctx.input_key(cui.KEY_ENTER, True, 0)` presses a key.

- `ctx.clipboard` is the text for copy and paste.

- `ctx.frame(dt)` sets the seconds that pass. The default is 1/60.
