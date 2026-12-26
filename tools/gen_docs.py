"""Write the generated pages of the documentation site.

Reads:
    src/cui/_core.pyi             the Python signatures
    thirdparty/cui-api.json       CUI's own descriptions, a file of each CUI release
    examples/components/*.py      one runnable example per component page

Writes docs/components/, with a light and a dark screenshot of each example, and
docs/reference/. Both are in git, so that they can be read on GitHub: commit them after
`make docs`. tools/mkdocs_hooks.py adapts them to the site.
"""

from __future__ import annotations

import ast
import html
import inspect
import json
import os
import re
import shutil
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import headless
from doc_lines import LINES

import cui

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EXAMPLES = ROOT / "examples" / "components"
STUB = ROOT / "src" / "cui" / "_core.pyi"
API: dict[str, Any] = json.loads(
    (ROOT / "thirdparty" / "cui-api.json").read_text(encoding="utf-8")
)

# Methods CUI's JSON knows by another name, or puts on a page that does not fit Python.
PAGES = {
    "board": "board",
    "board_selected": "board",
    "card_stack": "image-compare-and-card-stack",
    "data_grid": "data-grid-and-filter-bar",
    "data_grid_cell_edit": "data-grid-and-filter-bar",
    "draw_emoji": None,
    "time": None,
    "kanban": "kanban-board",
    "kanban_card": "kanban-board",
    "kanban_column": "kanban-board",
    "node": "node-editor",
    "node_editor": "node-editor",
    "path_bar_menu": "tree-table-and-path-bar",
    "prop_vec": "property-inspector",
    "pty": "terminal",
    "reorder": "reorderable-list",
    "swipe_item": "swipe-actions",
    "toast_dismiss": "toast",
    "tree_table": "tree-table-and-path-bar",
    "tree_table_depth": "tree-table-and-path-bar",
    "voice_orb": "voice-session",
    "color_of": None,
    "dropped_file": None,
    "get_clipboard_text": None,
    "id_scope": None,
    "input_file_drop": None,
    "input_file_hover": None,
    "make_id": None,
    "push_id_int": None,
    "set_clipboard_text": None,
    "shortcut": None,
    "spacer": None,
}

# Sections of the Context page, for methods on no component page. First match wins.
GROUPS = [
    ("Frame and window", r"frame|time$|begin_frame|end_frame|in_frame|request_|next_wakeup|needs_redraw|delta_time|viewport_size|set_viewport|dpi_scale|close$"),
    ("Layout", r"box$|row$|column$|scroll|split|gap$|spacer$|separator$|virtual_list"),
    ("Identity and focus", r"id_scope|push_id|make_id|last_|get_rect|disabled_scope|is_disabled|focus|click_on_press|set_click_on_press|is_click_on_press|window_focused|component_has_input"),
    ("Keyboard and pointer", r"key_|shortcut$|mouse_|wants_|touch_|input_repeated|wheel_|set_cursor|get_cursor"),
    ("Clipboard and dropped files", r"clipboard|get_clipboard|set_clipboard|dropped_|file_drag"),
    ("Drawing", r"canvas$|draw_(?!counts)|push_clip|pop_clip|measure_text|animate"),
    ("Theme, fonts and text", r"theme|set_theme|get_theme|accent|set_accent|get_accent|token_color|color_of|set_reduced|font_|emoji_|set_strings|get_strings"),
    ("Headless input and output", r"input_|set_input_hook|dispatch_input|render|save_png|draw_counts"),
]  # fmt: skip


@dataclass
class Method:
    name: str
    node: ast.FunctionDef
    call: dict[str, Any]
    opts: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------


def snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def camel(name: str) -> str:
    return "".join(p.capitalize() for p in name.split("_"))


def python_name(m: re.Match[str]) -> str:
    """The Python spelling of one C identifier, or the identifier when there is none."""
    word = m.group(0)
    if word.startswith("CUI_"):
        fixed = {"CUI_RGB": "cui.rgb", "CUI_RGBA": "cui.rgba", "CUI_PX": "cui.px"}
        fixed |= {"CUI_PCT": "cui.pct", "CUI_GROW": "cui.grow"}
        if word in fixed:
            return fixed[word]
        return f"cui.{word[4:]}" if hasattr(cui, word[4:]) else word
    base = re.sub(r"(_begin)?(_ex)?$", "", word[4:])
    if hasattr(cui.Context, base):
        return f"ui.{base}"
    if base.startswith("app_") and hasattr(cui.App, base[4:]):
        return f"App.{base[4:]}"
    if hasattr(cui, base):
        return f"cui.{base}"
    return camel(base) if hasattr(cui, camel(base)) else word


def pythonize(text: str) -> str:
    """CUI's prose with C names, NULL and dereferences replaced by the Python ones."""
    text = re.sub(r"\bCUI_(\w+_)\*", r"cui.\1*", text)
    text = re.sub(r"\b(?:CUI|cui)_\w+", python_name, text)
    text = re.sub(r"\bNULL\b", "None", text)
    text = re.sub(r"(?<![\w*/)`])\*(?=[a-z_]+\b)(?!\w+\*)", "", text)
    return text


def inline(text: str) -> str:
    """One line of Markdown, safe in a table cell; code spans stay as they are."""
    parts = re.split(r"(`[^`]*`)", " ".join(pythonize(text).split()))
    for i in range(0, len(parts), 2):
        parts[i] = html.escape(parts[i], quote=False)
        parts[i] = re.sub(r"([*_\[\]])", r"\\\1", parts[i])
        parts[i] = re.sub(r"((?:cui|ui|App)\.\w+(?:\\_\w+)*)", _code, parts[i])
    return "".join(parts).replace("|", "\\|")


def _code(m: re.Match[str]) -> str:
    return "`" + m.group(1).replace("\\", "") + "`"


def block(doc: str) -> str:
    """Paragraphs of a header comment, without its C code, which is indented."""
    out = []
    for para in re.split(r"\n\s*\n", doc.strip("\n")):
        lines = para.splitlines()
        if all(ln.startswith("    ") for ln in lines):
            if "cui_" not in para:
                out.append("```text\n" + "\n".join(ln[4:] for ln in lines) + "\n```")
            elif out:
                out[-1] = re.sub(r":$", ".", out[-1])
        elif all(re.match(r"\s*(- |  )", ln) for ln in lines):
            items = re.split(r"(?m)^\s*- ", para)
            out.append("\n".join(f"- {inline(i)}" for i in items if i.strip()))
        else:
            out.append(inline(para).replace("\\|", "|"))
    return "\n\n".join(out)


def pytype(node: ast.expr | None) -> str:
    text = ast.unparse(node) if node else "None"
    return text.replace(" | Collection[Any]", "")


def table(head: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(lines)


def heading(level: int, text: str, anchor: str) -> str:
    """A heading with its own anchor: GitHub numbers the ones it makes for equal names."""
    return f'{"#" * level} <a id="{anchor}"></a>{text}'


def code(text: str) -> str:
    return "`" + text.replace("|", "\\|") + "`"


# ---------------------------------------------------------------------------
# The API
# ---------------------------------------------------------------------------


def find_call(name: str) -> dict[str, Any]:
    """The JSON entry behind a method. Hand-written methods have none."""
    calls, functions = API["calls"], API["functions"]
    for c in (f"cui_{name}", f"cui_{name}_begin", f"cui_{name}_ex"):
        if c in calls:
            return dict(calls[c])
    for c in (f"cui_{name}_ex", f"cui_{name}_begin_ex", f"cui_{name}_begin"):
        if c in functions:
            e = dict(functions[c])
            last = e["params"][-1]["type"] if e["params"] else ""
            m = re.search(r"cui_\w+_opts", last)
            return e | {"opts_struct": m.group(0) if m else None, "page": None}
    return {}


def load_stub() -> ast.Module:
    return ast.parse(STUB.read_text(encoding="utf-8"))


def classes(tree: ast.Module) -> dict[str, ast.ClassDef]:
    return {n.name: n for n in tree.body if isinstance(n, ast.ClassDef)}


def functions(c: ast.ClassDef) -> list[ast.FunctionDef]:
    """Public methods and properties; a setter repeats its property's name."""
    seen: dict[str, ast.FunctionDef] = {}
    for f in c.body:
        if isinstance(f, ast.FunctionDef) and not f.name.startswith("_"):
            seen.setdefault(f.name, f)
    return list(seen.values())


def methods(cls: dict[str, ast.ClassDef]) -> dict[str, Method]:
    out = {}
    for c in ("_GenContext", "Context"):
        for f in functions(cls[c]):
            call = find_call(f.name)
            struct = API["opts_structs"].get(call.get("opts_struct") or "", {})
            fields = {x["name"]: x for x in struct.get("fields", [])}
            out[f.name] = Method(f.name, f, call, fields)
    return out


def page_of(m: Method) -> str | None:
    if m.name in PAGES:
        return PAGES[m.name]
    page = m.call.get("page")
    return str(page) if page else None


def is_property(f: ast.FunctionDef) -> bool:
    return any(isinstance(d, ast.Name) and d.id == "property" for d in f.decorator_list)


def runtime_doc(obj: object, name: str) -> str:
    """A docstring from the extension, without the signature Cython puts first."""
    doc = getattr(getattr(obj, name, None), "__doc__", None) or ""
    doc = re.sub(rf"\A'?(?:\w+\.)?{re.escape(name)}\(.*\)(?: -> .*)?'?\n?", "", doc)
    return "\n".join(ln.strip() for ln in doc.strip().splitlines())


def outputs(m: Method) -> list[str]:
    """What each item of a returned tuple is: the result, then the values C writes."""
    ret = m.node.returns
    if not (isinstance(ret, ast.Subscript) and ast.unparse(ret.value) == "tuple"):
        return []
    items = ret.slice.elts if isinstance(ret.slice, ast.Tuple) else []
    args = {a.arg for a in m.node.args.args}
    outs = [
        p["name"]
        for p in m.call.get("params", [])
        if re.search(r"\*$|\[\w*\]$", p["type"])
        and not p["type"].startswith("const")
        and p["type"] != "cui_ctx *"
    ]
    if m.call.get("returns", "void") != "void":
        outs.insert(0, "changed" if args & set(outs) else "result")
    return outs if len(outs) == len(items) else []


def defaults(f: ast.FunctionDef) -> dict[str, str]:
    pos = f.args.args[len(f.args.args) - len(f.args.defaults) :]
    out = {a.arg: ast.unparse(d) for a, d in zip(pos, f.args.defaults, strict=True)}
    for a, d in zip(f.args.kwonlyargs, f.args.kw_defaults, strict=True):
        if d is not None:
            out[a.arg] = ast.unparse(d)
    return out


def signature(prefix: str, f: ast.FunctionDef, fold: bool) -> str:
    """The call as you write it. `fold` leaves the options to the table below it."""
    given = defaults(f)

    def show(a: ast.arg) -> str:
        text = f"{a.arg}: {pytype(a.annotation)}"
        d = given.get(a.arg)
        return f"{text} = {d}" if d else text

    args = [show(a) for a in f.args.args if a.arg != "self"]
    if f.args.kwonlyargs:
        args += ["*"] + (["..."] if fold else [show(a) for a in f.args.kwonlyargs])
    ret = pytype(f.returns)
    one = f"{prefix}{f.name}({', '.join(args)}) -> {ret}"
    if len(one) <= 88:
        return one
    return f"{prefix}{f.name}(\n    " + ",\n    ".join(args) + f",\n) -> {ret}"


def option_rows(m: Method) -> list[list[str]]:
    rows = []
    for a in m.node.args.kwonlyargs:
        x = m.opts.get(a.arg) or m.opts.get(a.arg.rstrip("_")) or {}
        kind = pytype(a.annotation).removesuffix(" | None")
        rows.append([code(a.arg), code(kind), describe(x, a.arg)])
    return rows


# Options that CUI's JSON leaves without a description.
OPTION_DOCS = {
    "action_disabled": "Greys out the action button.",
    "plain": "No panel around it.",
    "style": "One of the `CUI_SPINNER_*` constants.",
    "tool_on": "Shows the tool button pressed, e.g. while picking.",
    "tool_tooltip": "Names the tool button.",
    "pad_x": "Left and right padding, instead of `pad`.",
    "pad_y": "Top and bottom padding, instead of `pad`.",
    "min_width": "Smallest width, in points.",
    "max_width": "Largest width, in points.",
    "min_height": "Smallest height, in points.",
    "max_height": "Largest height, in points.",
}


def describe(x: dict[str, Any], name: str) -> str:
    doc = str(x.get("doc") or "")
    if not doc and (m := re.fullmatch(r"pad_(top|right|bottom|left)", name)):
        return f"Padding on the {m.group(1)}, instead of `pad_x` or `pad_y`."
    if not doc and (m := re.fullmatch(r"radius_([tb])([lr])", name)):
        side = {"t": "top", "b": "bottom", "l": "left", "r": "right"}
        return f"Radius of the {side[m[1]]} {side[m[2]]} corner, instead of `radius`."
    if not doc:
        return inline(OPTION_DOCS.get(name, ""))
    text = inline(doc)
    return text[:1].upper() + text[1:] if not text.startswith("`") else text


# ---------------------------------------------------------------------------
# Gallery
# ---------------------------------------------------------------------------


HOVER_RUNS = 20  # enough frames for a tooltip to open


def example(pid: str) -> Path:
    return EXAMPLES / f"{pid.replace('-', '_')}.py"


def pointer(text: str) -> list[tuple[str, float, float]]:
    """What to do before the screenshot, from `# click: x, y` and `# hover: x, y`."""
    found = re.findall(r"(?m)^# (click|hover): ([\d.]+), ([\d.]+)$", text)
    return [(kind, float(x), float(y)) for kind, x, y in found]


def screenshot(path: Path, theme: int, out: Path | None = None) -> None:
    """Run an example without a window and save what it shows."""
    text = path.read_text(encoding="utf-8")
    names = {"__name__": "__main__", "__file__": str(path)}
    headless.run(compile(text, str(path), "exec"), names, theme)
    app = headless.HeadlessApp.last
    if app is None or app.build is None:
        raise RuntimeError(f"{path.name} does not call App(...).run(...)")
    for kind, x, y in pointer(text):
        app.ui.input_mouse_move(x, y)
        for _ in range(1 if kind == "click" else HOVER_RUNS):
            app.run(app.build)
        if kind == "hover":
            continue
        app.ui.input_mouse_button(cui.MOUSE_LEFT, True)
        app.run(app.build)
        app.ui.input_mouse_button(cui.MOUSE_LEFT, False)
        app.run(app.build)
    if out:
        app.ui.save_png(out)
    app.ui.close()


def picture(pid: str, alt: str, width: int) -> str:
    """The screenshot for the reader's theme. Markdown alone cannot choose one."""
    dark = f'<source media="(prefers-color-scheme: dark)" srcset="img/{pid}-dark.png">'
    light = f'<img src="img/{pid}-light.png" alt="{html.escape(alt)}" width="{width}">'
    return f"<picture>{dark}{light}</picture>"


def gallery(pid: str, title: str) -> list[str]:
    path = example(pid)
    if not path.exists():
        return []
    text = re.sub(r"(?m)^# (click|hover): .*\n", "", path.read_text(encoding="utf-8"))
    size = re.search(r'cui\.App\(\s*"[^"]*",\s*(\d+)', text)
    if not size:
        sys.exit(f"gen_docs: {path.name} gives App no literal width")
    return [picture(pid, title, int(size[1])), f"```python\n{text.strip()}\n```"]


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------


@dataclass
class Site:
    cls: dict[str, ast.ClassDef]
    methods: dict[str, Method]
    records: set[str]

    def record_links(self, f: ast.FunctionDef) -> str:
        used = {n.id for n in ast.walk(f) if isinstance(n, ast.Name)} & self.records
        links = [f"[`{r}`](../reference/records.md#{r.lower()})" for r in sorted(used)]
        return f"Records: {', '.join(links)}" if links else ""

    def method(self, m: Method, level: int = 3) -> str:
        """One method: call, description, result, options."""
        f = m.node
        out = [heading(level, f"`{m.name}`", m.name)]
        if is_property(f):
            out.append(f"```python\nui.{m.name}: {pytype(f.returns)}\n```")
        else:
            out.append(f"```python\n{signature('ui.', f, fold=bool(m.opts))}\n```")
        doc = LINES.get(m.name) or m.call.get("doc") or runtime_doc(cui.Context, m.name)
        if doc:
            out.append(block(doc))
        if outs := outputs(m):
            out.append(f"Returns `({', '.join(outs)})`.")
        out += self.scope(f)
        if link := self.record_links(f):
            out.append(link)
        if m.opts and f.args.kwonlyargs:
            out.append(table(["Option", "Type", "Description"], option_rows(m)))
        return "\n\n".join(out)

    def scope(self, f: ast.FunctionDef) -> list[str]:
        name = ast.unparse(f.returns) if f.returns else ""
        if not name.endswith("Scope") or name not in self.cls:
            return []
        c = self.cls[name]
        ann = {
            n.target.id: ast.unparse(n.annotation)
            for n in c.body
            if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)
        }
        text = "Use it in a `with` statement."
        if ann.get("value") == "bool":
            text += " The scope is false when there is nothing to build."
        attrs = [f"`{p.name}: {ast.unparse(p.returns or ast.Name('Any'))}`" for p in functions(c)]  # fmt: skip
        if ann.get("result", "None") != "None":
            attrs.append(f"`result: {pytype(ast.parse(ann['result'], mode='eval').body)}`")  # fmt: skip
        if attrs:
            text += f" Its attributes: {', '.join(attrs)}."
        return [text]


def component_pages(site: Site) -> dict[str, str]:
    by_page: dict[str, list[Method]] = defaultdict(list)
    for m in site.methods.values():
        if page := page_of(m):
            by_page[page].append(m)
    unknown = set(by_page) - set(API["pages"])
    if unknown:
        sys.exit(f"gen_docs: no such page in cui-api.json: {sorted(unknown)}")
    out = {}
    for cat in API["categories"]:
        parts = [f"# {cat['title']}"]
        for pid, page in API["pages"].items():
            if page["category"] != cat["id"]:
                continue
            parts.append(heading(2, page["title"], pid))
            parts.append(inline(page["summary"]).replace("\\|", "|"))
            parts += gallery(pid, page["title"])
            parts.append(f"[Live demo of the C version]({page['url']})")
            parts += [site.method(m) for m in by_page[pid]]
        out[f"components/{cat['id']}.md"] = "\n\n".join(parts)
    return out


def context_page(site: Site) -> str:
    groups: dict[str, list[Method]] = {title: [] for title, _ in GROUPS}
    for m in site.methods.values():
        if page_of(m):
            continue
        for title, pattern in GROUPS:
            if re.match(pattern, m.name):
                groups[title].append(m)
                break
        else:
            sys.exit(f"gen_docs: Context.{m.name} fits no group; add it to GROUPS")
    parts = [
        "# Context",
        (
            "`Context` is the `ui` argument of every build function. The methods that draw "
            "a component are under [Components](../components/index.md)."
        ),
        f"```python\n{init_signature(site.cls['Context'])}\n```",
        block(cui.Context.__doc__ or "").split("\n\n", 1)[1],
    ]
    for title, ms in groups.items():
        parts.append(f"## {title}")
        parts += [site.method(m) for m in ms]
    return "\n\n".join(parts)


def init_signature(c: ast.ClassDef) -> str:
    for f in c.body:
        if isinstance(f, ast.FunctionDef) and f.name == "__init__":
            text = signature("", f, fold=False).replace("__init__", f"cui.{c.name}", 1)
            return text.removesuffix(" -> None")
    return f"cui.{c.name}()"


def class_part(c: ast.ClassDef, level: int) -> list[str]:
    """A hand-written class: constructor, docstring, members."""
    obj = getattr(cui, c.name)
    doc = re.sub(rf"\A{c.name}\(.*\)\n+", "", inspect.cleandoc(obj.__doc__ or ""))
    parts = [f"```python\n{init_signature(c)}\n```", python_doc(doc)]
    for f in functions(c):
        parts.append(heading(level, f"`{f.name}`", f"{c.name.lower()}-{f.name}"))
        if is_property(f):
            parts.append(f"```python\n{f.name}: {pytype(f.returns)}\n```")
        else:
            parts.append(f"```python\n{signature('', f, fold=False)}\n```")
        parts.append(python_doc(runtime_doc(obj, f.name)))
    return [p for p in parts if p]


def python_doc(doc: str) -> str:
    """A docstring of ours: prose, with paragraphs of code recognised by their form."""
    out = []
    for para in re.split(r"\n\s*\n", doc.strip()):
        is_code = re.match(r"\s*(\w+ = |for |with |import )", para)
        out.append(f"```python\n{para}\n```" if is_code else inline(para))
    return "\n\n".join(out).replace("\\|", "|")


def app_page(site: Site) -> str:
    parts = ["# App", *class_part(site.cls["App"], 2)]
    parts.append("## WindowPlacement")
    parts.append(record_table(site.cls["WindowPlacement"]))
    return "\n\n".join(parts)


def buffers_page(site: Site) -> str:
    parts = ["# Buffers, Ref and Pty"]
    for name in ("TextBuffer", "Ref", "LogBuffer", "TerminalBuffer", "Pty"):
        parts += [f"## {name}", *class_part(site.cls[name], 3)]
    return "\n\n".join(parts)


def record_table(c: ast.ClassDef) -> str:
    struct = API["data_structs"].get(f"cui_{snake(c.name)}", {})
    docs = {x["name"]: x for x in struct.get("fields", [])}
    rows = []
    for n in c.body:
        if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
            name = n.target.id
            x = docs.get(name) or docs.get(name.rstrip("_")) or {}
            rows.append([code(name), code(pytype(n.annotation)), describe(x, name)])
    return table(["Field", "Type", "Description"], rows)


def is_record(c: ast.ClassDef) -> bool:
    return any(ast.unparse(b) == "NamedTuple" for b in c.bases)


def records_page(site: Site) -> str:
    parts = [
        "# Records",
        (
            "Named tuples that components take and return. Where a component takes one, a "
            "plain tuple or a dict of fields works too, and a field you leave out is zero."
        ),
    ]
    for name in sorted(site.records):
        parts += [f"## {name}", record_table(site.cls[name])]
    return "\n\n".join(parts)


def functions_page(tree: ast.Module) -> str:
    parts = ["# Functions", "Functions of the `cui` module. They need no window."]
    for f in tree.body:
        if isinstance(f, ast.FunctionDef):
            doc = find_call(f.name).get("doc") or ""
            own = ast.get_docstring(f) or runtime_doc(cui, f.name)
            parts.append(heading(2, f"`{f.name}`", f.name))
            parts.append(f"```python\n{signature('cui.', f, fold=False)}\n```")
            if doc or own:
                parts.append(block(doc or own))
    return "\n\n".join(parts)


def constants_page() -> str:
    parts = ["# Constants", "Every constant is an attribute of the `cui` module."]
    enums = [(n.removeprefix("cui_"), e) for n, e in API["enums"].items()]
    enums += [(prefix(e), e) for e in API["unnamed_enums"]]
    for name, e in enums:
        rows = [
            [code("cui." + v["name"].removeprefix("CUI_")), inline(v["doc"])]
            for v in e["values"]
            if hasattr(cui, v["name"].removeprefix("CUI_"))
        ]
        if not rows:
            continue
        parts.append(f"## {name.replace('_', ' ').capitalize()}")
        if e["doc"]:
            parts.append(block(e["doc"]))
        if any(r[1] for r in rows):
            parts.append(table(["Constant", "Description"], rows))
        else:
            parts.append(", ".join(r[0] for r in rows))
    colors = [
        c["name"][4:]
        for c in API["colors"]
        if hasattr(cui, c["name"].split("(")[0][4:])
    ]
    parts += ["## Theme colors", ", ".join(code(f"cui.{c}") for c in colors)]
    icons = [i["name"][4:] for i in API["icons"] if hasattr(cui, i["name"][4:])]
    parts += [
        "## Icons",
        "[Lucide](https://lucide.dev/icons/) icons, as strings.",
        ", ".join(code(f"cui.{i}") for i in icons),
    ]
    return "\n\n".join(parts)


def prefix(e: dict[str, Any]) -> str:
    """A title for an enum C leaves unnamed: what its constants start with."""
    names = [v["name"].removeprefix("CUI_") for v in e["values"]]
    if "CHANGED" in names:
        return "input_results"
    words = os.path.commonprefix([n.split("_")[:-1] for n in names])
    return "_".join(words or names[0].split("_")[:1]).lower()


def index_page() -> str:
    parts = [
        "# Components",
        (
            "Click a picture for its code and options. The files are in "
            "[examples/components](https://github.com/shakfu/cui-py/tree/main/examples/components); "
            "each is a complete program. `python examples/gallery.py` shows them all in one window."
        ),
        "Rows, columns, grids and scroll areas are under [Layout](../guide/layout.md).",
    ]
    for cat in API["categories"]:
        cards = []
        for pid, p in API["pages"].items():
            if p["category"] == cat["id"]:
                link = f"{cat['id']}.md#{pid}"
                shot = picture(pid, "", 240)
                cards.append(f"[{shot}<br>{p['title']}]({link})")
        cards += [""] * (-len(cards) % 3)
        rows = [cards[i : i + 3] for i in range(0, len(cards), 3)]
        parts.append(f"## [{cat['title']}]({cat['id']}.md)")
        parts.append(table([""] * 3, rows))
    return "\n\n".join(parts)


def build() -> dict[str, str]:
    """Every generated page, by its path under docs/."""
    if cui.CUI_VERSION != API["cui_version"]:
        sys.exit(
            f"gen_docs: thirdparty/cui-api.json is for CUI {API['cui_version']}, "
            f"the extension has {cui.CUI_VERSION}; take the file from that release"
        )
    tree = load_stub()
    cls = classes(tree)
    skip = {"WindowPlacement"}
    records = {n for n, c in cls.items() if is_record(c)} - skip
    site = Site(cls, methods(cls), records)
    pages = component_pages(site)
    pages["components/index.md"] = index_page()
    pages["reference/app.md"] = app_page(site)
    pages["reference/context.md"] = context_page(site)
    pages["reference/buffers.md"] = buffers_page(site)
    pages["reference/records.md"] = records_page(site)
    pages["reference/functions.md"] = functions_page(tree)
    pages["reference/constants.md"] = constants_page()
    return pages


def main() -> None:
    pages = build()
    for d in ("components", "reference"):
        shutil.rmtree(DOCS / d, ignore_errors=True)
        (DOCS / d).mkdir(parents=True)
    for path, text in pages.items():
        (DOCS / path).write_text(text + "\n", encoding="utf-8")
    img = DOCS / "components" / "img"
    img.mkdir()
    for pid in API["pages"]:
        for theme, name in ((cui.THEME_LIGHT, "light"), (cui.THEME_DARK, "dark")):
            screenshot(example(pid), theme, img / f"{pid}-{name}.png")
    print(f"gen_docs: {len(pages)} pages, {len(API['pages'])} examples")


if __name__ == "__main__":
    main()
