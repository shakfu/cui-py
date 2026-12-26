# cui-py

Cython bindings for [CUI](https://github.com/yappologistic/CUI), an immediate-mode UI library in C99 with about 210 components. The distribution is `cui-py`; the import name is `cui`.

CUI 1.6.0 is vendored in `thirdparty/cui` and compiled into the extension, so there are no runtime dependencies. Linux needs the X11 development headers to build (`libx11-dev`).

Status: alpha. Tested on macOS (Cocoa, arm64, CPython 3.14). The CI workflows build macos, Linux and Windows.

```python
import cui

clicks = 0

def frame(ui: cui.Context) -> None:
    global clicks
    with ui.column(pad=32, gap=16):
        ui.heading("Hello, CUI", 2)
        if ui.button("Click me", variant=cui.BUTTON_PRIMARY):
            clicks += 1
        ui.text(f"Clicked {clicks} times")

cui.App("Hello", 420, 300).run(frame)
```

`examples/` has `hello.py`, `todo.py` (a port of CUI's tutorial app), `dashboard.py`, `notepad.py` (a text editor with a menu bar), `mindmap.py` (notes and lines on a board), `dupes.py` (finds duplicate files on a thread that wakes the window), `tictactoe.py` (menus and shortcuts from one action table) and `showcase.py` (forms, charts, a node graph, a live Markdown editor and a console; `--png DIR` saves each page headless).

`examples/components/` has one short program for each of the 176 pages of CUI's component list. `python examples/gallery.py` shows them all in one window, with their code.

## Install

cui-py needs CPython 3.11 or later. One `abi3` wheel per platform covers every later version. The macOS wheels need macOS 13 or later.

```bash
pip install cui-py
```

or if you want to build from source:

```bash
git clone https://github.com/shakfu/cui-py && cd cui-py
uv sync          # builds the extension
make test
```

## Documentation

| Page | Contents |
|-|-|
| [Getting started](docs/guide/getting-started.md) | installing, the first window, the example programs |
| [How the API works](docs/guide/api.md) | how the C API maps to Python, ids, errors |
| [Layout](docs/guide/layout.md) | rows, columns, grids, scroll areas |
| [Events and state](docs/guide/events.md) | clicks, shortcuts, dialogs, timers, threads |
| [Forms, tables and lists](docs/guide/data.md) | fields, sorting, many rows |
| [Themes and fonts](docs/guide/theming.md) | light and dark, colors, fonts |
| [Drawing and images](docs/guide/drawing.md) | canvas, animation, images |
| [Logs and terminals](docs/guide/terminal.md) | log view, command output, `cui.Pty` |
| [Headless use and tests](docs/guide/headless.md) | rendering and testing without a window |

[Components](docs/components/index.md) shows each component with its options, an example and a screenshot. The reference lists the [app](docs/reference/app.md), [context](docs/reference/context.md), [buffers](docs/reference/buffers.md), [functions](docs/reference/functions.md), [records](docs/reference/records.md) and [constants](docs/reference/constants.md).

`make docs` regenerates those pages and builds the site. `make docs-serve` shows them at <http://127.0.0.1:8000>.

## CUI version and patches

The vendored CUI carries three patches: for state shared by two component types with one id, for a modifier released in the same frame as its key, and for a crash after a macOS window closes. A narrower case of the first two remains; see [docs/dev/known-issues.md](docs/dev/known-issues.md).

## Coverage

The generator wraps 469 entries: 441 Context methods, including 58 scopes, and 28 module functions. Another 68 functions are wrapped by hand. [docs/dev/coverage.md](docs/dev/coverage.md) lists the 28 functions left out and why, and the options that have no keyword argument.

## Development

`tools/gen_bindings.py` reads CUI's headers with libclang and writes these files:

- `src/cui/_cui.pxd`

- `src/cui/_gen.pxi`

- `src/cui/_core.pyi`

- `docs/dev/coverage.md`

The output is committed. Run `make gen` after updating `thirdparty/cui`. Hand-written code lives in `src/cui/_core.pyx`.

| Target | |
|-|-|
| `make build` | rebuild the extension |
| `make build-pty` | rebuild with `cui.Pty` (needs Zig 0.17) |
| `make docs` | build the documentation into `site/` |
| `make docs-deploy` | build the documentation, commit it to the `gh-pages` branch and push that branch |
| `make test` | headless tests, including one call to every generated method |
| `make test-window` | also open a hidden window |
| `make test-asan` | tests under AddressSanitizer (macOS) |
| `make test-c` | C tests of the terminal code in `csrc/term/` (needs Zig 0.17) |
| `make qa` | lint, format check, mypy, tests |

## License

MIT. The vendored CUI is MIT, with its fonts under OFL (Inter, Geist) and ISC (Lucide). See `thirdparty/cui/LICENSE`, `thirdparty/cui/THIRD_PARTY.md` and `thirdparty/cui/assets/fonts/`. A `CUI_PY_PTY` build also links libghostty-vt, MIT. Its license goes in `cui/licenses/`.
