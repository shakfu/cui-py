"""Right-to-left text, with CUI_TEXT_SHAPING. The embedded fonts have no Arabic letters."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

import cui
from tests.conftest import center, click, key, run

FONTS = [
    Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
    Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "arial.ttf",
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
]
SALAM = "\u0633\u0644\u0627\u0645"  # seen, lam, alef, meem
SPLIT = "\u200c".join(SALAM)  # ZWNJ between letters stops them joining


@pytest.fixture
def arabic(ctx: cui.Context) -> cui.Context:
    path = next((p for p in FONTS if p.exists()), None)
    if path is None:
        pytest.skip("no font with Arabic letters")
    font = ctx.font_load_file(str(path))
    assert font >= 0
    ctx.font_add_fallback(cui.FONT_BODY, font)
    return ctx


def test_arabic_letters_join(arabic: cui.Context) -> None:
    def width(text: str) -> float:
        return arabic.measure_text(cui.FONT_BODY, 32, text).width

    assert width(SALAM) < width(SPLIT)


def test_left_moves_forward_in_a_right_to_left_field(arabic: cui.Context) -> None:
    buf = cui.TextBuffer(64, SALAM)
    rect: list[cui.Rect] = []

    def build(ui: cui.Context) -> None:
        ui.input("i", buf)
        rect.append(ui.last_rect())

    run(arabic, build, 2)
    click(arabic, build, *center(rect[-1]))
    key(arabic, build, cui.KEY_HOME)
    key(arabic, build, cui.KEY_LEFT)
    arabic.input_text("x")
    run(arabic, build)
    assert buf.value == SALAM[0] + "x" + SALAM[1:]
