# Getting started

## Install

cui-py needs CPython 3.11 or later. One wheel per platform covers every later version, except free-threaded builds. The macOS wheels need macOS 13 or later.

```bash
pip install cui-py
```

To build from source on Linux, install the X11 headers first (`libx11-dev` on Debian and Ubuntu).

## A first window

```python
import cui

name = cui.TextBuffer(64)

def build(ui: cui.Context) -> None:
    with ui.column(pad=24, gap=12):
        ui.heading("Greeter", 3)
        ui.input("name", name, label="Name", placeholder="Ada")
        if ui.button("Greet", variant=cui.BUTTON_PRIMARY, disabled=not name.value):
            ui.toast(f"Hello, {name.value}")

cui.App("Greeter", 420, 260).run(build)
```

- `App` opens the window. `run` calls `build` once for each frame, until the window closes.

- `build` describes the whole window each time. There are no widget objects to create, update or delete.

- `ui.button` draws the button and returns `True` in the frame it is clicked.

- Your data stays in your variables. Here a `TextBuffer` holds the text, and the field edits it in place.

An idle window builds no frames. It waits for input.

## Your own loop

`frames` gives you the loop. Use it to do work between frames:

```python
app = cui.App("Loop", 420, 200)
for ui in app.frames():
    with ui.column(pad=24):
        ui.text("One frame")
```

`run` also draws while the user resizes the window. With your own loop, pass the build function to `app.set_live_frame` for that.

## Larger programs

Put the state in a class, and pass its method to `run`:

```python
class Counter:
    def __init__(self) -> None:
        self.n = 0

    def build(self, ui: cui.Context) -> None:
        with ui.row(pad=24, gap=12):
            if ui.button("Add"):
                self.n += 1
            ui.text(str(self.n))

cui.App("Counter", 300, 120).run(Counter().build)
```

The [examples](https://github.com/shakfu/cui-py/tree/main/examples) folder has complete programs:

| File | Shows |
|---|---|
| `todo.py` | A list, a filter, a dialog and saving to a file |
| `dashboard.py` | Tabs, charts and a data grid of 2,000 rows |
| `notepad.py` | A menu bar, file dialogs and unsaved changes |
| `mindmap.py` | Notes and lines on a board |
| `dupes.py` | A worker thread that wakes the window |
| `tictactoe.py` | Menus and shortcuts from one table of actions |
| `ide.py` | Docked panels, editors and a terminal |
| `showcase.py` | Forms, charts, a node graph and a console |
