# Terminal

`cui.Pty` and `ui.pty` are built on the C code in `csrc/term/`. It was the separate cui-repl project (<https://github.com/shakfu/cui-repl>) up to commit `c345608`, and is now part of cui-py.

## Layout

| Path | Contains |
|-|-|
| `csrc/term/pty.{h,c}` | spawn on a pty, non-blocking read and write, resize, hang up |
| `csrc/term/session.{h,c}` | pty plus libghostty terminal and key encoder; no CUI |
| `csrc/term/watch.{h,c}` | a thread that waits for the pty and wakes the UI thread |
| `csrc/term/term_view.{h,c}` | the CUI widget: draws the render state, maps keys, text, paste, wheel, selection |
| `csrc/term/boxdraw.{h,c}` | U+2500-259F drawn as rectangles |
| `csrc/term/cuix.{h,c}` | CUI internals the widget needs |
| `csrc/term/CMakeLists.txt` | fetches and builds libghostty-vt; the `cuiterm` library |
| `csrc/cuipy_pty.{h,c}` | the api `_core.pyx` uses; `cuipy_pty_stub.c` replaces it without `CUI_PY_PTY` |
| `tests/c/` | `test_pty.c`, `test_session.c`, `test_watch.c` (headless), `test_view.c` (windowless CUI context); `make test-c` |
| `tools/compat.sh` | by hand: opens vim, tmux, htop, fzf and others in `examples/term.py`, prints what to check, records pass or fail in `build/compat-results.md`. Needs `make build-pty` |

## Input

| Input                              | Sent as                                                    |
|------------------------------------|------------------------------------------------------------|
| typing                             | the text CUI delivers, unchanged                           |
| Enter, Tab, arrows, F1-F12, ...    | libghostty's key encoder, following the program's modes (DECCKM, Kitty keyboard) |
| Ctrl+key; Alt+key off macOS        | the key encoder. Ctrl+[, Ctrl+I and Ctrl+M are sent as Escape, Tab and Enter, not the encoder's `CSI 91;5u` and the like, unless the program enabled the Kitty protocol |
| Option+key on macOS                | the composed text, as Terminal.app sends it                |
| Cmd+V / Ctrl+Shift+V               | the clipboard; control bytes stripped, bracketed in mode 2004. Text that could run commands waits for a confirm dialog |
| Cmd+C / Ctrl+Shift+C               | copies the selection (left-drag)                           |
| Shift+PgUp, Shift+PgDn, wheel      | scrolls history; on the alternate screen the wheel sends arrow keys |
| mouse, when the program tracks it  | libghostty's mouse encoder: buttons, wheel and motion, in the program's mode and format (X10, SGR, ...). Shift bypasses it, so Shift+drag selects |
| window focus                       | `CSI I` / `CSI O`, in mode 1004                            |

## Design notes

- **`cuix.c` reads CUI's private struct.** `cui.h` has no API for a custom widget to read typed text, set keyboard focus, keep Tab from moving focus, or take the wheel. `cuix.c` calls CUI's public API for focus queries, the cursor and the clipboard, and reads the rest from the private `cui_internal.h`. A CUI upgrade that renames those fields breaks the build in that file only. Patching CUI upstream is the alternative; these accessors define what such a patch needs.

- **A thread waits for the pty; the UI thread reads it.** The watch thread calls `cui_app_wake` when the child writes or exits, once per frame, so an idle terminal draws no frames. Idle cost measured on an M-series Mac: 0.1% of one core, against 2.0% with a 10 Hz poll. It does not read, because libghostty's terminal is not thread-safe and a thread that kept reading would no longer stall a child whose Pty has no view.

- **The watch thread checks for exit every 0.1 s.** A background job can hold the pty open after the shell exits, so the pty alone does not show the exit.

- **A Pty without a window polls.** A bare `Context` has no event loop to wake, so the view asks for frames on a timer: in 1/60 s after recent input or output, else in 0.1 s. So does a view whose child has exited or closed the pty: a closed pty is always ready, so the thread could not wait on it.

- **A frame reads for up to 8 ms.** Once output flows, it keeps reading, since the macOS pty buffer holds about 1 KB: `seq 1 500000` (3.4 MB) shows in 0.9 s, against 66 s with one drain per frame.

- **Box drawing is procedural.** At a 1.35x line height, a font's `│` leaves a gap between rows. U+2500-257F (light, heavy, double, rounded) and U+2580-259F (blocks, shades, quadrants) are drawn as rectangles snapped to whole pixels. Diagonals U+2571-2573 come from the font.

- **Fonts.** Geist Mono, built into CUI, has no box drawing or CJK. The first faces found among Menlo, Apple Symbols and Arial Unicode (macOS), or DejaVu Sans Mono and Noto Sans CJK (Linux), become fallbacks. CUI allows 4.

- **Pointer shapes.** CUI has 7 pointers and OSC 22 names 34 shapes. Shapes without a CUI equivalent show the arrow.

- **`TERM=xterm-256color`**, not `xterm-ghostty`: the ghostty terminfo entry is often not installed.

## Not done

- Bold and italic faces. Bold is overstruck; italic draws upright.

- Keys CUI has no code for: Insert and the keypad. The keypad types as text.

- IME composition, OSC 52 clipboard, hyperlinks, images, a visual bell.

## History

The cui-repl changelog at `c345608`, unedited. It describes the standalone app, whose `main.c` options (`-C`, `-f`, `-s`, `--light`) `examples/term.py` does not port.

### Unreleased

#### Added

- `cui-repl`: a terminal in a CUI 1.3.1 window. libghostty-vt 1.0.0 emulates it, fetched by CMake with a pinned SHA-256 and built with Zig 0.17 (README, "Build"). Runs `$SHELL -l` or a given command and exits with its exit code. Options: `-C DIR`, `-f FONT`, `-s SIZE`, `--light`.

- Input goes through libghostty's key encoder for special keys and Ctrl (and, off macOS, Alt) combinations, so cursor-key and Kitty keyboard modes are followed. Plain typing goes through as CUI's text, since CUI reports a printable key both as a key and as text, and encoding both sent it twice. Paste strips control bytes and brackets in mode 2004. Drag selects, Cmd+C / Ctrl+Shift+C copies. The wheel and Shift+PgUp scroll history; on the alternate screen the wheel sends arrow keys.

- Box drawing (U+2500-257F) and block elements (U+2580-259F) are drawn as rectangles. Font glyphs left gaps between rows at a 1.35x line height. Missing glyphs fall back to Menlo, Apple Symbols and Arial Unicode on macOS, DejaVu Sans Mono and Noto Sans CJK on Linux.

- `src/cuix.c` compiles `cui.c` with 10 accessors over `struct cui_ctx`, for typed text, keyboard and window focus, Tab, wheel, cursor and clipboard, which `cui.h` does not expose. A CUI upgrade that renames those fields breaks this file only.

- The UI thread polls the pty. Idle cost is 2.7% of one core. Once output flows, a frame reads for up to 8 ms: the macOS pty buffer holds about 1 KB, and one drain per frame took 66 s for 3.4 MB of `seq` output, against 0.9 s now.

- Mouse reporting through libghostty's mouse encoder, for programs that enable tracking (vim `mouse=a`, htop, tmux): left, right and middle buttons, the wheel as buttons 4 and 5, and motion once per cell. Shift bypasses tracking, so Shift+drag still selects. A release is always sent for a reported press, even after Shift goes down mid-drag, so the program never sees a stuck button. Positions are scaled to the integer cell size libghostty gets at resize. Otherwise a fractional cell width shifts the reported column across a wide row.

- Focus reports (`CSI I` / `CSI O`, mode 1004) when window or keyboard focus changes. OSC 22 pointer shapes map to CUI's 7 pointers; the others show the arrow.

- A paste that could run commands opens a dialog showing the text, with Cancel and Paste; Esc cancels. Such a paste is a line break outside a bracketed paste, or the end-of-paste sequence inside one. libghostty's `ghostty_terminal_paste` applies that rule; `ghostty_paste_is_safe` was the alternative, but it also flags line breaks inside a bracketed paste, which the shell does not run. The terminal takes no keys while the dialog is open, so Enter cannot reach the shell.

- Answers size queries (`CSI 14/16/18/19 t`) and color scheme queries (`CSI ? 996 n`). Mode 2048 resize reports needed no code; libghostty sends them on resize. The scheme comes from the terminal's background luminance, not `--light`, since `--light` themes only the window. Mode 2031 change reports are not sent: the scheme changes only when the program sets OSC 11 itself.

- The default colors (white on black) are now set on the terminal, not left to the renderer's fallback. Unset, `OSC 10/11 ?` got no reply, so programs that detect the background (vim, fish, delta) fell back to guessing.

- Tests (`make test`): `pty` and `session` run real children headless; `view` drives the widget through a windowless CUI context; `smoke` checks screenshot pixels and exit codes. Built and tested on macOS only.
