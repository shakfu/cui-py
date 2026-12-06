# TODO

## Open

- [ ] Try the window interactions by hand in `examples/showcase.py`: dragging, linking, the dialog, the toast and typing in the terminal. Tests cover these only through injected input.

- [ ] File `docs/dev/issues/cui-state-reset.md` upstream. Drop `thirdparty/patches/cui-state-reset.patch` once CUI fixes it. Past 1.5.0, replace it with `docs/dev/issues/cui-state-reset.patch`: the 1.5.0 patch makes `json_view_selected_path` and `_value` return empty strings.

- [ ] Positional string parameters accept `None` only where CUI documents NULL. Today every positional string rejects `None`.

- [ ] `LogBuffer.total` and `TerminalBuffer.total` undercount when writes queued during a frame overflow the buffer: the dropped writes never reach C.

## Terminal (`csrc/term`)

Carried over from cui-repl's TODO; `docs/dev/terminal.md` has the design.

- [ ] Run `tools/compat.sh` on Linux (X11, font fallbacks, `TIOCSCTTY`). CI runs `make test-c` on Linux and macOS.

- [ ] Word and line selection: double- and triple-click through `ghostty_selection_gesture_*`. It may replace part of the drag code in `term_view.c`.

- [ ] Cross-thread wake. Replace the 10 Hz idle poll (2.7% of one core) with a reader thread that wakes the event loop.
  - Preferred: a CUI patch adding a thread-safe `cui_app_wake`.
  - Fallback: post an `NSEvent` on macOS and an X11 `ClientMessage` on Linux from `cuix.c`.
  - Keep the 8 ms per-frame read budget; keep `fast_output_is_not_paced_by_frames` passing.

- [ ] Embed in myra-ui as a dock panel, started in myra-ui's `s.cwd`. `csrc/term/CMakeLists.txt` builds `cuiterm` given a `cui` target. Zig stays optional in myra: a `MYRA_UI_TERMINAL` option, off by default. Hang up the child when the panel closes; restart it on reopen.

- [ ] Real bold and italic faces instead of overstrike and upright text.

- [ ] Keys CUI has no code for (`[ ] ; ' \ \``, Insert, keypad), so Ctrl+[ and the like can be sent.

- [ ] IME composition, OSC 52 clipboard, hyperlinks.

## Option fields without a keyword argument

Every CUI function is wrapped or excluded; `docs/dev/coverage.md` lists each. In 15 of them some option fields are pointers, arrays or callbacks and take no keyword argument, for example `cui_heatmap_ex`'s `row_labels` and `col_labels`. Those fields keep the C default.
