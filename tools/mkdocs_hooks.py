"""Turn the Markdown GitHub renders in the generated pages into Material's.

`tools/gen_docs.py` writes pages that read well on GitHub. The site can do more: it
gives headings their own ids, switches screenshots with its theme button and lays the
gallery out as cards.
"""

from __future__ import annotations

import re
from typing import Any

HEADING = re.compile(r'(?m)^(#+) <a id="([^"]+)"></a>(.+)$')
PICTURE = re.compile(
    r'<picture><source [^>]*srcset="([^"]+)"><img src="([^"]+)" alt="([^"]*)"[^>]*></picture>'
)
CARDS = re.compile(r"(?m)^\|(?:  \|){3}\n\|(?:---\|){3}\n((?:\| \[<picture>.*\n?)+)")
CARD = re.compile(r"\[(<picture>.*?</picture>)<br>(.*?)\]\((.*?)\)")


def _cards(m: re.Match[str]) -> str:
    cards = [f"- [{p}<span>{t}</span>]({to})" for p, t, to in CARD.findall(m[1])]
    return '<div class="gallery" markdown>\n\n' + "\n".join(cards) + "\n\n</div>\n"


def convert(text: str) -> str:
    text = HEADING.sub(r"\1 \3 { #\2 }", text)
    text = CARDS.sub(_cards, text)
    return PICTURE.sub(
        r"![\3](\2#only-light){ loading=lazy }![\3](\1#only-dark){ loading=lazy }", text
    )


def on_page_markdown(markdown: str, **_: Any) -> str:
    return convert(markdown)
