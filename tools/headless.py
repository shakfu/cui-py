"""Run programs that open a `cui.App` without a window, for the docs and their tests."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from types import CodeType
from typing import Any, Self
from unittest import mock

import cui

FRAMES = 4


class HeadlessApp:
    """Stands in for `cui.App`: a few frames on a context in memory."""

    last: HeadlessApp | None = None

    def __init__(
        self, title: str = "CUI", width: int = 1080, height: int = 720, **options: Any
    ) -> None:
        # a misspelt option fails here as it would in App
        unknown = set(options) - set(APP_OPTIONS)
        if unknown:
            raise TypeError(f"App has no option {sorted(unknown)}")
        self.width, self.height = width, height
        self.ui = cui.Context(
            width,
            height,
            2.0,
            accent=options.get("accent", 0),
            theme=THEME[0],
            reduced_motion=True,
        )
        self.build: Callable[[cui.Context], object] | None = None
        HeadlessApp.last = self

    def frames(self) -> Iterator[cui.Context]:
        for _ in range(FRAMES):
            with self.ui.frame():
                yield self.ui

    def run(self, fn: Callable[[cui.Context], object]) -> None:
        self.build = fn
        for ui in self.frames():
            fn(ui)

    def close(self) -> None:
        pass  # the caller still reads the pixels

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc: object) -> None:
        pass

    def wake(self) -> None:
        pass


APP_OPTIONS = [
    "min_width",
    "min_height",
    "fixed_size",
    "continuous",
    "no_vsync",
    "hidden",
    "renderer",
    "theme",
    "accent",
    "follow_system_theme",
    "app_id",
    "placement",
    "custom_title_bar",
    "fullscreen",
    "backdrop",
    "backdrop_opacity",
]
THEME = [cui.THEME_LIGHT]


def run(code: CodeType, names: dict[str, Any], theme: int = cui.THEME_LIGHT) -> None:
    """Execute a program with `cui.App` replaced; `HeadlessApp.last` is its window."""
    HeadlessApp.last = None
    THEME[0] = theme
    with mock.patch.object(cui, "App", HeadlessApp):
        exec(code, names)  # noqa: S102 (our own examples)
