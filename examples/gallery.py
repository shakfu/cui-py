"""Every program of examples/components in one window, each with its code.

Run from a checkout: the titles and categories come from thirdparty/cui-api.json.
"""

from __future__ import annotations

import json
import re
import runpy
from collections.abc import Callable
from pathlib import Path
from typing import NamedTuple
from unittest import mock

import cui

HERE = Path(__file__).resolve().parent
API = HERE.parent / "thirdparty" / "cui-api.json"


class Page(NamedTuple):
    title: str
    summary: str
    path: Path


class Example(NamedTuple):
    build: Callable[[cui.Context], object]
    width: int
    height: int
    code: str


def load_pages() -> dict[str, list[Page]]:
    """The pages of each category, by the category's title."""
    api = json.loads(API.read_text(encoding="utf-8"))
    titles = {c["id"]: c["title"] for c in api["categories"]}
    pages: dict[str, list[Page]] = {title: [] for title in titles.values()}
    for pid, p in api["pages"].items():
        path = HERE / "components" / f"{pid.replace('-', '_')}.py"
        pages[titles[p["category"]]].append(Page(p["title"], p["summary"], path))
    return pages


def load_example(path: Path) -> Example:
    """Run a program with a stand-in for `App` that keeps its build function."""
    found: list[Example] = []
    code = path.read_text(encoding="utf-8")
    shown = re.sub(r"(?m)^# (click|hover): .*\n", "", code).strip() + "\n"

    class Recorder:
        def __init__(
            self, _title: str, width: int, height: int, **_options: object
        ) -> None:
            self.size = width, height

        def run(self, build: Callable[[cui.Context], object]) -> None:
            found.append(Example(build, *self.size, shown))

    with mock.patch.object(cui, "App", Recorder):
        runpy.run_path(str(path), run_name="__main__")
    return found[0]


class Gallery:
    def __init__(self) -> None:
        self.pages = load_pages()
        self.page = next(iter(self.pages.values()))[0]
        self.examples: dict[Path, Example] = {}
        self.query = cui.TextBuffer(64)

    def build(self, ui: cui.Context) -> None:
        with ui.row(width=cui.FILL, height=cui.FILL, align=cui.ALIGN_STRETCH):
            with ui.column(width=250, height=cui.FILL, pad=12, gap=8):
                self.sidebar(ui)
            ui.separator()
            # a new id per page, so each starts at the top with its own state
            with (
                ui.id_scope(self.page.path.stem),
                ui.scroll(id="page", width=cui.FILL, height=cui.FILL, pad=24, gap=16),
            ):
                self.show(ui, self.page)

    def sidebar(self, ui: cui.Context) -> None:
        with ui.row(gap=8):
            ui.search(
                "find", self.query, placeholder="Search", width=cui.FILL, clearable=True
            )
            ui.theme_toggle()
        words = self.query.value.lower().split()
        with ui.scroll(id="list", width=cui.FILL, height=cui.FILL, gap=2):
            for category, pages in self.pages.items():
                hits = [
                    p
                    for p in pages
                    if all(
                        w in f"{category} {p.title} {p.summary}".lower() for w in words
                    )
                ]
                if hits:
                    ui.nav_section(category)
                for page in hits:
                    if ui.nav_item(page.title, selected=page is self.page):
                        self.page = page

    def show(self, ui: cui.Context, page: Page) -> None:
        if page.path not in self.examples:
            self.examples[page.path] = load_example(page.path)
        example = self.examples[page.path]
        ui.heading(page.title, 2)
        ui.secondary(page.summary)
        with ui.column(
            width=example.width,
            height=example.height,
            border=1,
            border_color=cui.COLOR_BORDER,
            radius=12,
            clip=True,
        ):
            example.build(ui)
        ui.code_block("code", example.code, lang="python", title=page.path.name)


def main() -> None:
    cui.App("cui-py gallery", 1240, 820).run(Gallery().build)


if __name__ == "__main__":
    main()
