# Known issues

## Two component types with state of equal size can share an id (CUI 1.4.0 to 1.6.0)

CUI keeps per-id state that any component can claim. Stock CUI hands an existing entry to whichever component asks next. A second type with the same id then reads the first one's struct and can free its pointers.

cui-py patches `cui_state` to discard an entry requested at a different size (`thirdparty/patches/cui-state-reset.patch`, tests in `tests/test_state.py`). Size stands in for type, so two types whose state structs have equal size still share an entry. Give components of different types distinct labels, or wrap them in `ctx.id_scope(...)`.

Reported as [#251](https://github.com/yappologistic/CUI/issues/251) ([report](issues/cui-state-reset.md)). CUI master has the patch; types with state of equal size still collide there.

## Two shortcuts in one frame share their modifiers (CUI 1.6.0)

CUI keeps one set of modifiers per frame. Stock CUI also takes a modifier's release at once, so a Ctrl+C whose Ctrl is up before the frame starts reads as a plain C.

cui-py patches `cui_input_key` so that a press keeps its modifiers until its frame ends (`thirdparty/patches/cui-key-mods.patch`, tests in `tests/test_input.py`). Two presses in one frame still share one set, that of the last: Ctrl+C then Enter within a frame reads as C and Enter. Automation tools should wait a frame between keys, as with `xdotool key --delay 50`.

Reported as [#253](https://github.com/yappologistic/CUI/issues/253) ([report](issues/cui-key-mods.md)). CUI master has the patch and also keeps modifiers per key, so `ui.shortcut` will tell the two presses apart after the next CUI release. `ui.key_mods()` and `cui.Pty` will not: both read the one value per frame.
