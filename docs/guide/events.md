# Events and state

There are no callbacks to register. A component reports what happened as its return value, in the frame it happened.

## Clicks and changes

```python
import cui

volume, muted = 40.0, False
note = cui.TextBuffer(200)

def build(ui: cui.Context) -> None:
    global volume, muted
    if ui.button("Reset"):
        volume = 40.0
    changed, volume = ui.slider("Volume", volume, 0, 100)
    if changed:
        muted = volume == 0
    flags = ui.input("note", note, placeholder="Press Enter to send")
    if flags & cui.SUBMITTED:
        note.value = ""
```

A text field returns flags: `cui.CHANGED`, `cui.SUBMITTED`, `cui.FOCUSED` and `cui.BLURRED`.

To use callbacks anyway, call them yourself: `if ui.button("Save"): on_save()`.

## Keyboard shortcuts

`ui.shortcut` is true in the frame the keys go down. `cui.MOD_PRIMARY` is Command on macOS and Ctrl elsewhere:

```python
def build(ui: cui.Context) -> None:
    if ui.shortcut(cui.MOD_PRIMARY, cui.KEY_S):
        ui.toast("Saved")
    if ui.key_pressed(cui.KEY_ESCAPE) and not ui.wants_keyboard():
        ui.toast("Escape")
```

`ui.wants_keyboard()` is true while a text field has the focus. Check it before you use a key without a modifier.

## Menus and dialogs

A menu item returns `True` when chosen. A dialog is open for as long as your variable says so:

```python
asking = False

def build(ui: cui.Context) -> None:
    global asking
    with ui.menu("File") as m:
        if m and ui.menu_item("Delete", icon=cui.ICON_TRASH_2, danger=True):
            asking = True
    close = False
    with ui.dialog("Delete the file?", asking, width=360) as d:
        if d:
            with ui.dialog_footer():
                close = ui.button("Cancel")
                if ui.button("Delete", variant=cui.BUTTON_DANGER):
                    close = True
    asking = d.open and not close
```

Dialogs, menus, toasts and popovers draw above the rest, wherever you build them.

## Timers

The window sleeps until input arrives. Ask for a frame when your content changes with time:

```python
import datetime

def build(ui: cui.Context) -> None:
    ui.text(f"{datetime.datetime.now():%H:%M:%S}")
    ui.request_wakeup(1.0)
```

`App(continuous=True)` draws every frame of the display instead.

## Threads

Build the UI on the thread that made the `App`. A worker may only call `app.wake()`, and write to a `LogBuffer` or `TerminalBuffer`:

```python
import queue
import threading

results: queue.SimpleQueue[str] = queue.SimpleQueue()
done: list[str] = []

def work(app: cui.App) -> None:
    for i in range(3):
        results.put(f"Result {i}")
        app.wake()

def build(ui: cui.Context) -> None:
    while not results.empty():
        done.append(results.get())
    for text in done:
        ui.text(text)

app = cui.App("Worker", 400, 240)
thread = threading.Thread(target=work, args=(app,))
thread.start()
app.run(build)
thread.join()
app.close()
```

Join the thread before you close the app, since `wake` raises after that.

## Dropped files

```python
def build(ui: cui.Context) -> None:
    dropped = ui.dropzone("files", title="Drop images here", accept="png;jpg")
    for i in range(dropped):
        print(ui.dropped_file(i))
```

`dropped` is the number of files, or -1 when the user clicked the zone. Open a file dialog then: `app.file_dialog(cui.FILE_OPEN)`.

## Closing the window

`app.intercept_close()` keeps the window open when the user closes it. Test `app.close_requested()` in your frame, ask, then call `app.quit()`. `examples/notepad.py` does this for unsaved text.
