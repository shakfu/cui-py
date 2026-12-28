# TODO

## Open

- [ ] At the first CUI release after 1.6.0, drop all three patches in `thirdparty/patches/`. CUI master has them, with follow-up fixes: [#251](https://github.com/yappologistic/CUI/issues/251), [#252](https://github.com/yappologistic/CUI/issues/252), [#253](https://github.com/yappologistic/CUI/issues/253). Update `VENDORED` and `docs/dev/known-issues.md` too.

- [ ] `cui.Pty`: use each key's own modifiers. `handle_keys` in `csrc/term/term_view.c` reads `cui_key_mods`, one value per frame. CUI's fix for [#253](https://github.com/yappologistic/CUI/issues/253) stores them per key in the internal `kmods`, which only `cui_shortcut` reads. The loop also loses the order of keys and text, and repeats. [#353](https://github.com/yappologistic/CUI/issues/353) asks CUI for an ordered list of both (`docs/dev/issues/cui-frame-input.md`).

- [ ] Positional string parameters accept `None` only where CUI documents NULL. Today every positional string rejects `None`.

- [ ] `LogBuffer.total` and `TerminalBuffer.total` undercount when writes queued during a frame overflow the buffer: the dropped writes never reach C.

## Terminal (`csrc/term`)

Carried over from cui-repl's TODO; `docs/dev/terminal.md` has the design.

- [ ] Run `tools/compat.sh` on Linux (X11, font fallbacks, `TIOCSCTTY`). CI runs `make test-c` on Linux and macOS.

- [ ] Word and line selection: double- and triple-click through `ghostty_selection_gesture_*`. It may replace part of the drag code in `term_view.c`.

- [ ] Embed in myra-ui as a dock panel, started in myra-ui's `s.cwd`. `csrc/term/CMakeLists.txt` builds `cuiterm` given a `cui` target. Zig stays optional in myra: a `MYRA_UI_TERMINAL` option, off by default. Hang up the child when the panel closes; restart it on reopen.

- [ ] Real bold and italic faces instead of overstrike and upright text.

- [ ] Insert and keypad keys. CUI has no code for them.

- [ ] IME composition, OSC 52 clipboard, hyperlinks.

## Option fields without a keyword argument

Every CUI function is wrapped or excluded; `docs/dev/coverage.md` lists each. In 15 of them some option fields are pointers, arrays or callbacks and take no keyword argument, for example `cui_heatmap_ex`'s `row_labels` and `col_labels`. Those fields keep the C default.
