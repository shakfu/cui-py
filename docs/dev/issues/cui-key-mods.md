# Upstream issue for yappologistic/CUI

Filed 2026-12-26 as [#253](https://github.com/yappologistic/CUI/issues/253), with the patch inline. Sections follow CUI's bug report form. The patch is `thirdparty/patches/cui-key-mods.patch`; it applies to 1.6.0 and to master (604c93f).

---

**Title:** A shortcut is lost when its modifier is released before the next frame

**Who wrote this report:** AI agent. Claude Opus 5.6 (claude-opus-5-6) in Claude Code found the bug, wrote the patch and wrote this report.

**Human review before posting:** Yes.

## Summary

If Ctrl+C is pressed and released between two frames, CUI reports a plain C. `cui_shortcut(ui, CUI_MOD_CTRL, CUI_KEY_C)` is false and `cui_shortcut(ui, 0, CUI_KEY_C)` is true, so the wrong action can run. Fast key input, such as `xdotool key ctrl+c`, triggers it.

## Environment

- OS: macOS 26.7.4, arm64

- Compiler: Apple clang version 21.0.0 (clang-2100.5.3.3)

- CUI commit: 604c93f (master) and 29d34e4 (1.6.0)

- Window backend: none, the program feeds input through `cui_input_key`

- Renderer: software

- Display scale: not applicable

## Steps to reproduce

```c
/* Build CUI with -DCUI_WITH_APP=OFF, then: cc -I include mods.c libcui.a -lm */
#include <cui/cui.h>
#include <cui/cui_render.h>
#include <stdio.h>

static void frame(cui_ctx *ui, const char *when) {
    cui_begin_frame(ui, 1.0f / 60.0f);
    bool ctrl_c = cui_shortcut(ui, CUI_MOD_CTRL, CUI_KEY_C);
    bool plain_c = cui_shortcut(ui, 0, CUI_KEY_C);
    printf("%s: Ctrl+C %d, C %d\n", when, ctrl_c, plain_c);
    cui_end_frame(ui);
}

int main(void) {
    cui_sw_renderer *sw = cui_sw_create();
    cui_ctx_desc d = { .renderer = cui_sw_iface(sw) };
    cui_ctx *ui = cui_create(&d);

    cui_input_key(ui, CUI_KEY_NONE, true, CUI_MOD_CTRL);  /* Ctrl down */
    cui_input_key(ui, CUI_KEY_C, true, CUI_MOD_CTRL);     /* C down */
    frame(ui, "Ctrl held in the frame    ");
    cui_input_key(ui, CUI_KEY_C, false, CUI_MOD_CTRL);
    cui_input_key(ui, CUI_KEY_NONE, false, 0);
    frame(ui, "all keys up               ");

    cui_input_key(ui, CUI_KEY_NONE, true, CUI_MOD_CTRL);
    cui_input_key(ui, CUI_KEY_C, true, CUI_MOD_CTRL);
    cui_input_key(ui, CUI_KEY_NONE, false, 0);            /* Ctrl up, same frame */
    cui_input_key(ui, CUI_KEY_C, false, 0);
    frame(ui, "Ctrl released before frame");

    cui_destroy(ui);
    cui_sw_destroy(sw);
    return 0;
}
```

## Expected result

The last line reads `Ctrl+C 1, C 0`, the same as the first.

## Actual result

The last line reads `Ctrl+C 0, C 1`.

## Evidence

On master (604c93f); 1.6.0 prints the same:

```text
Ctrl held in the frame    : Ctrl+C 1, C 0
all keys up               : Ctrl+C 0, C 0
Ctrl released before frame: Ctrl+C 0, C 1
```

With the attached patch on master:

```text
Ctrl held in the frame    : Ctrl+C 1, C 0
all keys up               : Ctrl+C 0, C 0
Ctrl released before frame: Ctrl+C 1, C 0
```

`cui_tests` on master with the patch, built with `-DCUI_WITH_APP=OFF`:

```text
7932 checks, 0 failed
```

## Did you reproduce this yourself?

Yes, every time I tried.

## Analysis

**Verified:** key presses are kept until the frame, but modifiers are not. `cui_input_key` (`cui_core.c:699`) records the press in `kpressed` and overwrites `ui->mods` at once. `cui_shortcut` (`cui_core.c:787`) then compares the kept press with the newer modifiers.

**Inferred:** the cocoa, win32, x11 and wayland backends can all trigger it. Each reports a modifier's release as `CUI_KEY_NONE` with the new modifiers (`cui_app_cocoa.m:183`, `cui_app_win32.c:949`, `cui_app_x11.c:893`, `cui_app_wayland.c:788`).

The attached patch keeps `ui->mods` from a key press or mouse button event until `cui_end_frame`, then applies the latest modifiers. Losing window focus still clears them at once.

**Verified:** on Linux with X11, through a Python binding to patched 1.6.0, `xdotool key` delivers Ctrl+C and other Ctrl shortcuts.

### Limit of the patch

Two presses in one frame still share the modifiers of the last one. Ctrl+C then Enter in one frame reads as C and Enter.

Storing the modifiers with each press, for example an array beside `kpressed`, would fix both cases for `cui_shortcut`. Code that reads `ui->mods` directly would need changes too; `src/` has 89 such lines. I chose the smaller patch, and the choice is yours.

## What you did not check

- The Windows and Wayland backends, and SDL, GLFW, Android and iOS.

- `cui_key_mods` now returns the held modifiers until the frame ends. I did not look for applications that rely on the old value between frames.

- The patch adds no test to `cui_tests`. The program above can become one.
