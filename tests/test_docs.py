"""The code in the documentation runs, and the generated pages are complete."""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pytest

import cui

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import gen_docs
import headless
import mkdocs_hooks

GUIDES = [ROOT / "README.md", ROOT / "docs" / "index.md"]
GUIDES += sorted((ROOT / "docs" / "guide").glob("*.md"))


@pytest.mark.parametrize("page", GUIDES, ids=lambda p: p.stem)
def test_guide_code_runs(page: Path) -> None:
    """The blocks of a page run in order and share their names."""
    names: dict[str, Any] = {"__name__": "docs"}
    text = page.read_text(encoding="utf-8")
    for m in re.finditer(r"^```python\n(.*?)^```", text, re.MULTILINE | re.DOTALL):
        line = text[: m.start()].count("\n") + 2
        names.pop("build", None)
        code = compile("\n" * (line - 1) + m.group(1), str(page), "exec")
        headless.run(code, names)
        if "build" in names and headless.HeadlessApp.last is None:
            app = headless.HeadlessApp("block", 480, 360)
            app.run(names["build"])
            app.ui.close()


EXAMPLES = sorted((ROOT / "examples" / "components").glob("*.py"))


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.stem)
def test_component_example_runs(path: Path) -> None:
    gen_docs.screenshot(path, cui.THEME_LIGHT)


def test_every_component_page_has_an_example() -> None:
    assert {p.stem for p in EXAMPLES} == {
        gen_docs.example(p).stem for p in gen_docs.API["pages"]
    }


def test_every_method_is_documented() -> None:
    text = "\n".join(gen_docs.build().values())
    names = [n for n in dir(cui.Context) if not n.startswith("_")]
    assert [n for n in names if not re.search(rf"\b{n}\b", text)] == []


def test_generated_pages_are_current() -> None:
    """They are in git; `make docs` rewrites them."""
    docs = ROOT / "docs"
    stale = [
        path
        for path, text in gen_docs.build().items()
        if (docs / path).read_text(encoding="utf-8") != text + "\n"
    ]
    assert stale == []


def test_site_hook_converts_every_page() -> None:
    """No GitHub-only markup is left, and no card is lost."""
    pages = {p: mkdocs_hooks.convert(t) for p, t in gen_docs.build().items()}
    assert [p for p, t in pages.items() if "<picture>" in t or "<a id=" in t] == []
    assert pages["components/index.md"].count("<span>") == len(EXAMPLES)


def test_gallery_shows_every_page() -> None:
    spec = importlib.util.spec_from_file_location(
        "gallery", ROOT / "examples" / "gallery.py"
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    app = mod.Gallery()
    with cui.Context(1240, 820) as ctx:
        for pages in app.pages.values():
            for app.page in pages:
                with ctx.frame():
                    app.build(ctx)
    assert len(app.examples) == len(EXAMPLES)
