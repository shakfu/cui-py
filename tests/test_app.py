"""The native app layer. Opens a hidden window, so it runs only with CUI_WINDOW_TESTS=1."""

import os
import threading
import time

import pytest

import cui

pytestmark = pytest.mark.skipif(
    os.environ.get("CUI_WINDOW_TESTS") != "1",
    reason="opens a window; set CUI_WINDOW_TESTS=1",
)


def test_frames_paint_and_screenshot() -> None:
    painted: list[cui.Rect] = []
    with cui.App("test", 320, 200, hidden=True) as app:
        assert app.backend() in ("cocoa", "win32", "x11", "sdl2", "glfw")
        n = 0
        for ui in app.frames():
            ui.request_redraw()  # an idle window draws no third frame on X11
            with ui.column(pad=16):
                ui.button("Hello")
                ui.canvas(
                    "c", 40, 40, painted.append
                )  # runs inside cui_app_frame, without the GIL held
            n += 1
            if n == 3:
                app.quit()
        assert n == 3
        assert len(painted) >= 2
        w, h, pixels = app.screenshot()
        assert w >= 320 and h >= 200  # pixels, so larger on a HiDPI display
        assert len(pixels) == w * h * 4
        with pytest.raises(RuntimeError):
            app.ui.begin_frame()  # an App owns its frames
    with pytest.raises(RuntimeError, match="closed"):
        app.frame()


def test_paint_error_from_app_frame() -> None:
    def paint(r: cui.Rect) -> None:
        raise LookupError("in paint")

    with cui.App("test", 200, 100, hidden=True) as app:
        assert app.frame()
        app.ui.canvas("c", 10, 10, paint)
        with pytest.raises(LookupError):
            app.frame()


def test_window_state_and_placement() -> None:
    with cui.App("test", 480, 320, hidden=True) as app:
        assert app.frame()
        assert app.window_state() in (
            cui.WINDOW_NORMAL,
            cui.WINDOW_MAXIMIZED,
            cui.WINDOW_MINIMIZED,
        )
        p = app.placement()
        assert isinstance(p, cui.WindowPlacement)
        assert (p.width, p.height) == (480, 320)
        app.set_position(40, 50)
        app.follow_system_theme(True)
        app.follow_system_theme(False)
        app.maximize()
        app.restore()
        app.minimize()
        app.restore()
        assert app.frame()
    with cui.App("test", 100, 100, hidden=True, placement=p) as app:
        assert app.placement()[2:4] == (480, 320)  # the placement's size wins
    with pytest.raises(RuntimeError, match="closed"):
        app.placement()


def test_wake_ends_the_wait() -> None:
    with cui.App("test", 200, 100, hidden=True) as app:
        assert app.frame()
        for _ in range(5):  # until the window settles
            app.ui.request_wakeup(0.01)
            assert app.frame()
        worker = threading.Timer(0.3, app.wake)
        worker.start()
        t = time.monotonic()
        while worker.is_alive():  # a frame for another event may come first
            app.ui.request_wakeup(10)
            assert app.frame()
        worker.join()
        assert time.monotonic() - t < 5
    with pytest.raises(RuntimeError, match="closed"):
        app.wake()


def test_window_options() -> None:
    with cui.App("test", 200, 100, hidden=True, backdrop=cui.BACKDROP_NONE) as app:
        assert app.frame()
        assert app.backdrop() == cui.BACKDROP_NONE
        assert not app.set_backdrop(99)
        app.set_backdrop_opacity(128)
        assert app.backdrop_opacity() == 128
        with pytest.raises(OverflowError):
            app.set_backdrop_opacity(256)
        assert not app.custom_title_bar()
        app.intercept_close()
        assert not app.close_requested()
        app.set_sw_threads(1)
        assert app.frame()


def test_run_calls_the_function_until_quit() -> None:
    n = 0
    with cui.App("test", 200, 100, hidden=True) as app:

        def build(ui: cui.Context) -> None:
            nonlocal n
            ui.request_redraw()
            n += 1
            if n == 3:
                app.quit()

        app.run(build)
        assert n == 3


def test_app_cannot_be_closed_or_reentered_from_its_paint() -> None:
    errors: list[str] = []

    with cui.App("test", 200, 100, hidden=True) as app:

        def paint(r: cui.Rect) -> None:
            for fn in (app.close, app.frame):
                try:
                    fn()
                except RuntimeError as e:
                    errors.append(str(e))

        assert app.frame()
        app.ui.canvas("c", 10, 10, paint)
        assert app.frame()
    assert errors == ["the app is inside App.frame()"] * 2
