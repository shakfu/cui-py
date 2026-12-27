# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.4.1]

### Added

- A documentation site, built with MkDocs: guides, a page per kind of component, and an API reference. `make docs` writes it to `site/`, `make docs-serve` serves it, and `make docs-deploy` pushes it to the `gh-pages` branch. The component pages, reference and screenshots are generated from the type stub and CUI's `cui-api.json`, and are in git so that they can be read on GitHub.

- `examples/components/`: one program for each of CUI's 176 component pages. `examples/gallery.py` shows them in one window, with their code.

- Docstrings for about 300 `Context` methods that had none.

### Fixed

- `ui.coverage` read freed memory from its second frame on, and could show wrong or blank file names. CUI builds the tree once and keeps pointers to the paths, which cui-py freed when the frame ended. The context now holds each distinct path until it is freed.

### Removed

- The options `toggle_count` of `ui.canvas_controls`, `annotation_count` of `ui.dot_chart` and `range_count` of `ui.hex_view`. The array each one counts is not bound, so any value above 0 made CUI read through a null pointer and crash.

## [0.4.0]

### Added

- `examples/mindmap.py`: notes on a `ui.board`, joined by lines with editable labels.

- `examples/dupes.py`: finds duplicate files. A worker thread calls `App.wake()`, and the table folds with `table_group_row`.

- `cui.tree_sort(nodes, root, cmp)` sorts every sibling list of a tree by `cmp(a, b)` over node indices, for `tree_table` users who sort each level themselves. It returns `(root, nodes)`, as `tree_move` does.

- Bindings for what CUI 1.6 adds:
  - `ui.board`, `board_item`, `board_link` and `board_menu`: boxes on a canvas that pans and zooms, joined by lines. An editable line label is a `TextBuffer`, passed as `label_edit`.

  - `ui.title_bar`, `table_group_row`, `table_reveal_row`, `click_on_press_scope`, `focus_id`, `font_add_system_fallback`, `json_view_selected_path` / `_value` and `command_palette_query`.

  - `ctx.image_load_memory(data)`: `image_load` for a PNG or JPEG file already in memory.

  - `App.wake()`, the one `App` method another thread may call. It ends the wait in `frame()`, so a worker's result is drawn without polling.

  - `App.intercept_close()` and `close_requested()`, to ask before the window closes.

  - `App.set_live_frame(fn)`, which draws each size while the user drags the window's edge. `App.run` sets it for its own function, as `cui_app_run` does.

  - `App.fullscreen()`, `set_backdrop()`, `set_custom_title_bar()` and `set_sw_threads()`, and the `App` arguments `fullscreen`, `backdrop`, `backdrop_opacity` and `custom_title_bar`. Backdrops and custom title bars work on Windows only.

- `cui.Pty` sends Ctrl with `[ ] ; ' \` and the backquote, which CUI 1.6 gave key codes. Ctrl+[ is Escape, unless the program enabled the Kitty keyboard protocol. ghostty's encoder sends `CSI 91;5u` for it, which a shell's vi mode does not know.

### Changed

- An idle `cui.Pty` in an `App` draws no frames: a thread waits for the child and wakes the window. It drew 10 a second, at 2.0% of one core on an M-series Mac, now 0.1%. The UI thread still does all reading, so a Pty with no view stalls its child as before. In a bare `Context`, which has no window to wake, the view still asks for frames on a timer.

- CUI 1.6.0 ([release notes](https://github.com/yappologistic/CUI/releases/tag/v1.6.0)). Changes an app may notice:
  - The wheel scrolls the rows of a flame graph, trace view or timeline editor that do not all fit, where it zoomed. Ctrl/Cmd and the wheel zooms.

  - `App.window_state()` can return `WINDOW_FULLSCREEN`.

  - Text events of an input hook no longer carry ASCII control characters; the key events do.

- `cui-state-reset.patch` keeps the state entries whose size varies on purpose. CUI 1.6 stores the JSON viewer's folds and selection in such entries, and the 1.5.0 patch, which still applies cleanly, would have cleared them.

- `make release` also updates `cui.__version__` and `uv.lock`, and stops on a dirty tree, an existing tag or a version `CHANGELOG.md` has no section for. It used to change only `pyproject.toml` and commit whatever was staged.

- `tools/gen_bindings.py` stops when a declared function is in no table, in two, or a table names an undeclared function. Functions taking a callback parameter are now declared in `_cui.pxd`.

- `Context.voice_orb` is marked `@deprecated` in `_core.pyi`, so type checkers flag its calls. CUI deprecates it in a comment on `cui_voice_orb_opts`; the generator now reads such notes from a function's options struct too.

### Fixed

- macOS: closing an `App` with the pointer over its window, then opening another, could crash Python. AppKit sent the closed window's view a `mouseExited:`, and the view read the freed app. `cui-cocoa-close.patch` detaches the view when the window closes.

- A shortcut whose modifier was released before the next frame was lost: Ctrl+C read as a plain C, in `cui.Pty` and in every CUI shortcut. CUI cleared the modifiers as soon as Ctrl went up. `cui-key-mods.patch` makes a key press or click keep its modifiers until its frame ends. `xdotool key ctrl+c` triggered it every time.

- `examples/notepad.py` asks about unsaved text when the window is closed. It asked only for File > Quit.

- Ctrl+I and Ctrl+M in a `cui.Pty` send Tab and Enter, unless the program enabled the Kitty keyboard protocol. ghostty's encoder sends `CSI 105;5u` and `CSI 109;5u`, which most programs do not know.

- `docs/dev/coverage.md` reported every function as wrapped or excluded, but `cui_tree_sort` and `cui_log_appendv` were in neither. The generator dropped functions it could not declare and reported only the printf-style ones. `cui_log_appendv` is now excluded: it takes a `va_list`.

- `App.close()` or `App.frame()` called from a paint callback or input hook raises `RuntimeError`. `close()` freed the window while `cui_app_frame` was still using it.

## [0.3.0]

### Added

- Every function in CUI 1.5 is now wrapped or excluded on purpose; 34 were not. The generator wraps 26, among them `diff_compute`, `regex_search`, `fs_list`, `timeline_editor`, `query_builder` and `feature_flags`. `Context.theme_get` / `theme_update` and `set_strings` / `get_strings` are hand-written: CUI edits the theme in place and keeps the strings table across frames, which the frame-scoped storage of generated code cannot hold. The 5 `cui_gpu_*` functions are excluded, as the OpenGL ones are: `Context` owns its renderer.

  Most of them needed a fact the header states only in prose, such as which parameter sizes an array or that a pointer is only written. New tables in `tools/gen_bindings.py` record these (`OUT_ARRAYS`, `BORROWED`, `MUT_FIELDS`, `FIELD_ARRAYS`, and others), so the tables now hold more of the binding's assumptions; `docs/dev/cui-api-json-gaps.md` discusses moving them upstream.

- `examples/notepad.py`: a text editor with a File / Edit / View / Help menu bar, shortcuts for the same actions, native open and save dialogs, and a status bar.

- `examples/tictactoe.py`: a game against a minimax player or a second person. One action table builds its menus and checks its shortcuts, so a menu item and its key cannot disagree. `notepad.py` writes them as two lists, which shows each API call directly.

- `examples/ide.py`: a file tree, tabbed code editors, and a shell on a `cui.Pty` in a resizable panel; Run saves the current Python file and runs it there. The panel cannot be hidden. A Pty with no view stalls its child, and a 1 pt view that drains it keeps keyboard focus and runs what is typed unseen.

### Changed

- The terminal code behind `cui.Pty` is part of cui-py, in `csrc/term/`, and no longer a copy of the cui-repl project. Its C tests moved to `tests/c/` (`make test-c`, needs Zig 0.17) and its manual compatibility script to `tools/compat.sh`, which now opens `examples/term.py`. Wheels no longer ship `licenses/cui-repl.txt`; cui-py's license covers the code. `docs/dev/terminal.md` has the design notes and cui-repl's history.

- Children of a `cui.Pty` see `TERM_PROGRAM=cui-py`, was `cui-repl`.

- `make test-c` runs in CI on Linux and macOS.

- The release workflow, now named `Build`, builds and checks the wheels and sdist but no longer publishes them. Upload the `all-dist` artifact to PyPI or TestPyPI by hand.

### Fixed

- A `CUI_PY_PTY` build of a tagged commit aborted in libghostty-vt's `zig build`. Given no version, ghostty reads `git tag --points-at HEAD`; from under `build/` that finds cui-py's tag, such as `0.2.0`, and panics because it is not `vX.Y.Z`. The build now passes `-Dversion-string=1.0.0`.

- Pushing a release tag did not start the release workflow: it matched `v*`, but cui-py's tags are bare (`0.2.0`). The workflow and `make release` now use bare tags, matching the existing ones.

- `Context.month_calendar` with `month=None` raised `ValueError: day 0 must be in range`. CUI fills in only the year and month of a missing month, leaving day 0, which `datetime.date` rejects. A date with day 0 now reads as the 1st; `None` would have dropped the month, and passed back it would reset the calendar to today.

- `cui.voice_resample` wrote `columns` floats into a single stack `float`. The generator took `float *out` for one inout value, because `columns` is not a name it recognizes as a count. `out` is now a sequence whose length sets `columns`, and the call returns `(written, levels)`: `voice_resample(levels, [0.0] * 40)`. The `columns` argument is gone.

- `examples/ide.py` on Linux: after File > Open, Ctrl+R, Ctrl+S and the other shortcuts reached the shell. The terminal takes focus when first shown and kept it, and on Linux a focused terminal takes Ctrl keys. A newly opened editor now takes focus. The first 0.3.0 Linux wheel build failed on this test.

- A `Context` freed by the cycle collector raised `TypeError` inside its dealloc, reported as an ignored exception. The collector set its attributes to `None` before the dealloc ended the frame through them. They are now exempt from that clearing (`cython.no_gc_clear`).

## [0.2.0]

### Added

- `cui.Pty` and `ui.pty(id, p)`: a child process on a pseudo-terminal, shown by cui-repl's terminal view and emulated by libghostty-vt 1.0.0. The Linux and macOS wheels include it. A source build needs Zig 0.17 and the CMake option `CUI_PY_PTY`; without it, and on Windows, `cui.Pty()` raises and `cui.PTY_AVAILABLE` is false. The view is compiled into `_core` and not a second extension module, because a second module would link its own copy of CUI and run it on contexts that `_core` created. `thirdparty/cui-repl/src/cuix.c` calls CUI's public API for focus queries, the cursor and the clipboard, and reads the private `cui_internal.h` for text, keys, Tab, setting focus and the wheel, so a CUI update can break it.

- Window state and placement on `App`: `maximize`, `minimize`, `restore`, `window_state`, `set_position`, `placement` and `follow_system_theme`, and `App(placement=...)` to reopen a window where it was. `placement()` returns a `cui.WindowPlacement`. CUI clamps a placement's size to the minimum size.

- `ctx.image_update(tex, x, y, width, height, rgba, stride=0)` replaces a region of an image texture in place, for video and camera frames. It takes only textures from this context's `image_create` or `image_load`. Handles are plain ints, and an R8 font-atlas handle would make the OpenGL renderer read four times the buffer. `rgba` is any C-contiguous buffer, such as `bytes`, a `memoryview` or a NumPy array; `image_create` takes the same.

- Component input: `ctx.canvas(..., focusable=True, component_input=True)` makes a canvas a Tab stop that receives keys and text. `ctx.set_input_hook(fn)` sees each `cui.InputEvent` before CUI and can take it, and `ctx.dispatch_input(event, route)` replays it to `route(event)`. `dispatch_input` turns the hook off while it runs: CUI requires this, because a replayed TEXT event otherwise reaches the hook again. Building UI, injecting input or changing the hook inside a hook or route raises `RuntimeError`, as CUI forbids them there. An exception in a hook is raised at the next frame boundary.

- Option fields that are pointers or arrays now have keywords. 12 of 84 remain: callbacks, a buffer without a size, and two structs cui-py cannot convert (`docs/dev/coverage.md`). A field C reads and writes takes a `cui.Ref`, such as `ui.treemap(..., selected=sel)` with `sel = cui.Ref(-1)`. A `Ref` owns the storage C points at and lives until the frame ends, because some components write it later: a tree table writes `cursor` in `tree_table_end`. An array takes a sequence, and its count field is set from `len()`. An array whose length comes from a parameter or is fixed raises `ValueError` on any other length, since C reads that many entries. Each field is listed by hand in `tools/gen_bindings.py`: a pointer that looks like one value can be an array, as `data_grid`'s `selected` is.

  ```python
  sel = cui.Ref(-1)
  ui.treemap("t", items, selected=sel)
  ui.segmented("view", ["List", "Board"], i, icons=[cui.ICON_LIST, cui.ICON_LAYOUT_DASHBOARD])
  ```

  The count keywords these arrays now set are gone, such as `label_count`, `place_count`, `tick_count` and `meter_channels`.

### Changed

- CUI 1.5.0 ([release notes](https://github.com/yappologistic/CUI/releases/tag/v1.5.0)). The generator wraps 421 entries, up from 372, and 48 more are written by hand, up from 35; `docs/dev/coverage.md` lists the 34 not wrapped yet. `ctx.spinner(size, ...)` now takes `cui_spinner_ex`'s options, such as `style` and `color`. Charts, gauges and the series palette draw differently, and the radial gauge has no needle. `cui-state-reset.patch` is regenerated against 1.5.0, which keeps the `cui_state` behaviour it fixes.

- `make build` reuses `build/{wheel_tag}` and builds without isolation, so a rebuild recompiles only changed files. It now takes 0.6 s; it took 28 s before. In a new isolated environment, scikit-build-core deletes `CMakeCache.txt` and `CMakeFiles/`, so a persistent build directory alone did not help. `make build-pty` and `make test-asan` use their own directories, because CMake caches options and flags. `cython` and `scikit-build-core` are now in the dev group.

- macOS wheels need macOS 13 or later, up from 10.9 (x86_64) and 11 (arm64), because libghostty-vt targets 13.

- Wheels target `cp311-abi3`, up from `cp310-abi3`. 3.11 over 3.10 because the buffer protocol joined the stable ABI in 3.11, and `image_update` would otherwise copy each frame through `bytes`. Python 3.10 is no longer supported. Free-threaded builds cannot use the stable ABI and keep version-specific wheels. The build now needs Cython 3.1 or later.

## [0.1.0]

First release.

### Added

- Bindings for CUI 1.4.0, vendored in `thirdparty/cui` and linked statically. `tools/gen_bindings.py` generates them from CUI's headers with libclang: 355 Context methods, 48 of them scopes, and 17 functions; 35 more are written by hand. The output is committed, so a build needs only Cython and a C compiler. A generator, rather than hand-written wrappers, because CUI declares 496 functions and changes between minor releases. `docs/dev/coverage.md` lists the 27 functions not wrapped yet.

- `cui.App`, a native window with an event loop. It releases the GIL while it waits for events.

- `cui.Context()` without a window: software rendering, `render()`, `save_png()`, input injection and a clipboard, for tests.

- `ctx.canvas(id, w, h, paint)` with `draw_*` methods that work only inside `paint`. An exception raised in `paint` is re-raised when the frame ends.

- `cui.LogBuffer` and `cui.TerminalBuffer` for `ui.log_view` and `ui.terminal`. Any thread may write to them. CUI paints line text straight from the buffer after the build returns, and `App.frame()` releases the GIL meanwhile, so a write from another thread could change text mid-paint. A view therefore pins its buffer until the frame ends and queues writes made until then, capped at the buffer's capacity. Queueing over a lock, because a lock held across `App.frame()` would also be held while it waits for input and block the writer.

- `examples/hello.py`, `examples/todo.py`, `examples/dashboard.py` and `examples/showcase.py`.

- `make test-asan`: the tests and a call to every generated method under AddressSanitizer (macOS).

### Fixed

- Vendored CUI patch: a component that reused another component type's id read that type's state struct as its own, and `cui_destroy` later freed pointers from it (abort on macOS). `cui_state` now discards an entry asked for at a different size. Reset over a debug assertion, because the collision follows from repeated labels in release builds too. See `docs/dev/known-issues.md`.
