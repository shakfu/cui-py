# App

```python
cui.App(
    title: str = 'CUI',
    width: int = 1080,
    height: int = 720,
    *,
    min_width: int = 0,
    min_height: int = 0,
    fixed_size: bool = False,
    continuous: bool = False,
    no_vsync: bool = False,
    hidden: bool = False,
    renderer: int = 0,
    theme: int = 0,
    accent: int = 0,
    follow_system_theme: bool = False,
    app_id: str | None = None,
    placement: WindowPlacement | None = None,
    custom_title_bar: bool = False,
    fullscreen: bool = False,
    backdrop: int | None = None,
    backdrop_opacity: int = 0,
)
```

A native window with an event loop.

```python
app = cui.App("Hello")
for ui in app.frames():
    ui.button("Click")
```

## <a id="app-ui"></a>`ui`

```python
ui: Context
```

## <a id="app-frame"></a>`frame`

```python
frame() -> bool
```

Presents the last frame, waits for input, and begins the next.

Returns False once the window is closed.

## <a id="app-frames"></a>`frames`

```python
frames() -> Iterator[Context]
```

Yields the context once per frame until the window closes.

## <a id="app-run"></a>`run`

```python
run(fn: Callable[[Context], object]) -> None
```

Calls `fn(ui)` once per frame until the window closes, also while it is resized.

## <a id="app-set_live_frame"></a>`set_live_frame`

```python
set_live_frame(fn: Callable[[Context], object] | None) -> None
```

Calls `fn(ui)` for each new size while the user drags the window's edge; None stops.

For a loop over `frames()` on Windows and macOS, where the system holds the loop meanwhile. Pass the function that builds the loop's components. An exception in it is raised by `frame()` when the drag ends.

## <a id="app-wake"></a>`wake`

```python
wake() -> None
```

Ends the wait in `frame()`. The one App method another thread may call.

Join the thread before closing the app: `wake` raises once it is closed.

## <a id="app-quit"></a>`quit`

```python
quit() -> None
```

Ends the loop after this frame.

## <a id="app-intercept_close"></a>`intercept_close`

```python
intercept_close(intercept: bool = True) -> None
```

Keeps the loop running when the user closes the window; see `close_requested`.

## <a id="app-close_requested"></a>`close_requested`

```python
close_requested() -> bool
```

True once after the user asked to close an intercepted window. `quit` closes it.

## <a id="app-set_title"></a>`set_title`

```python
set_title(title: str) -> None
```

## <a id="app-set_size"></a>`set_size`

```python
set_size(width: int, height: int) -> None
```

## <a id="app-size"></a>`size`

```python
size() -> Vec2
```

## <a id="app-maximize"></a>`maximize`

```python
maximize() -> None
```

## <a id="app-minimize"></a>`minimize`

```python
minimize() -> None
```

## <a id="app-fullscreen"></a>`fullscreen`

```python
fullscreen() -> None
```

Fills the display with the window's content; `restore` goes back.

## <a id="app-restore"></a>`restore`

```python
restore() -> None
```

Undoes a maximize, a minimize or a fullscreen.

## <a id="app-window_state"></a>`window_state`

```python
window_state() -> int
```

A WINDOW\_\* constant, such as WINDOW\_FULLSCREEN, as the system reports it now.

## <a id="app-set_position"></a>`set_position`

```python
set_position(x: int, y: int) -> None
```

Moves the content's top-left corner to x, y in desktop coordinates.

## <a id="app-placement"></a>`placement`

```python
placement() -> WindowPlacement
```

The normal size and place as a `WindowPlacement`, to pass back as `App(placement=...)`.

## <a id="app-follow_system_theme"></a>`follow_system_theme`

```python
follow_system_theme(follow: bool) -> None
```

Starts or stops following the OS light/dark setting.

## <a id="app-set_custom_title_bar"></a>`set_custom_title_bar`

```python
set_custom_title_bar(custom: bool) -> bool
```

Switches between the system's title bar and `ui.title_bar`. False where unsupported.

Windows only.

## <a id="app-custom_title_bar"></a>`custom_title_bar`

```python
custom_title_bar() -> bool
```

True if the app draws the window's title bar.

## <a id="app-set_backdrop"></a>`set_backdrop`

```python
set_backdrop(backdrop: int) -> bool
```

Puts a BACKDROP\_\* material behind the window. True if it is applied now.

## <a id="app-backdrop"></a>`backdrop`

```python
backdrop() -> int
```

The BACKDROP\_\* in use after any fallback; BACKDROP\_NONE where unsupported.

## <a id="app-set_backdrop_opacity"></a>`set_backdrop_opacity`

```python
set_backdrop_opacity(opacity: int) -> None
```

Opacity of BACKDROP\_TRANSLUCENT, 0 (transparent) to 255.

## <a id="app-backdrop_opacity"></a>`backdrop_opacity`

```python
backdrop_opacity() -> int
```

## <a id="app-is_software"></a>`is_software`

```python
is_software() -> bool
```

## <a id="app-set_sw_threads"></a>`set_sw_threads`

```python
set_sw_threads(threads: int) -> None
```

Threads the software renderer draws with, 1 to 32. No effect on a GPU renderer.

## <a id="app-backend"></a>`backend`

```python
backend() -> str
```

## <a id="app-screenshot"></a>`screenshot`

```python
screenshot() -> tuple[int, int, bytes]
```

(width\_px, height\_px, RGBA pixels) of the current UI, at the framebuffer's size.

## <a id="app-file_dialog"></a>`file_dialog`

```python
file_dialog(
    kind: int = 0,
    title: str | None = None,
    filter_name: str | None = None,
    filter: str | None = None,
    default_name: str | None = None,
) -> str | None
```

A native open, save or folder dialog. Blocks; returns the path or None.

## <a id="app-close"></a>`close`

```python
close() -> None
```

Destroys the window.

## WindowPlacement

| Field | Type | Description |
|---|---|---|
| `x` | `int` |  |
| `y` | `int` |  |
| `width` | `int` |  |
| `height` | `int` |  |
| `state` | `int` | One of `cui.WINDOW_NORMAL`, `cui.WINDOW_MAXIMIZED`, `cui.WINDOW_MINIMIZED` or `cui.WINDOW_FULLSCREEN`. |
| `has_position` | `bool` | False: the system picks the place (Wayland tells a window nothing about it) |
