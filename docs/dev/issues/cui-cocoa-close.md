# Upstream issue for yappologistic/CUI

Filed 2026-12-26 as [#252](https://github.com/yappologistic/CUI/issues/252), with the patch inline. Sections follow CUI's bug report form. The patch is `thirdparty/patches/cui-cocoa-close.patch`; it applies to 1.6.0 and to master (604c93f). The program below is `docs/dev/issues/cui-cocoa-close.c`.

---

**Title:** macOS: closing an app under the pointer crashes in `mouseExited:` (use after free)

**Who wrote this report:** AI agent. Claude Opus 5.6 (claude-opus-5-6) in Claude Code found the bug, wrote the patch and wrote this report.

**Human review before posting:** Yes.

## Summary

`cui_app_destroy` frees the app, but AppKit can still send the closed window's view a `mouseExited:`. The handler then reads the freed `app`. The crash needs a process that keeps handling events after the close, such as one that opens a second app.

## Environment

- OS: macOS 26.7.4, arm64

- Compiler: Apple clang version 21.0.0 (clang-2100.5.3.3)

- CUI commit: 29d34e4 (1.6.0), Debug build

- Window backend: cocoa

- Renderer: the default (`CUI_RENDERER` not set)

- Display scale: 2 (built-in Retina display)

## Steps to reproduce

Build and run this program, and keep the pointer still. It opens 12 windows, every other one under the pointer. `MallocScribble=1` overwrites freed memory, so the bad read fails at once.

```c
/* cc -g -I include close.c libcui.a -framework Cocoa -framework OpenGL \
     -framework ApplicationServices -framework QuartzCore -framework CoreText \
     -framework Metal -framework UniformTypeIdentifiers -o close
   MallocScribble=1 ./close */
#include <ApplicationServices/ApplicationServices.h>
#include <cui/cui.h>
#include <cui/cui_app.h>
#include <stdio.h>
static void spin(cui_app *a, int n) { while (n-- && cui_app_frame(a)) cui_request_wakeup(cui_app_ui(a), 0.01f); }
int main(void) {
    CGEventRef e = CGEventCreate(NULL); CGPoint p = CGEventGetLocation(e); CFRelease(e);
    for (int i = 0; i < 6; i++) {
        cui_app_desc d = {.title = "a", .width = 400, .height = 300};
        cui_app *a = cui_app_create(&d);
        cui_app_set_position(a, (int)p.x - 200, (int)p.y - 150);
        spin(a, 40);
        cui_app_destroy(a);
        a = cui_app_create(&d);
        cui_app_set_position(a, p.x > 700 ? 20 : 900, 60);
        spin(a, 25);
        cui_app_destroy(a);
        printf("round %d ok\n", i); fflush(stdout);
    }
}
```

## Expected result

Six `round N ok` lines and exit status 0.

## Actual result

SIGSEGV. It crashed in 4 of 4 runs.

## Evidence

Frames of the crashing thread, extracted from the macOS crash report. The program was then named `exit.c`.

```text
EXC_BAD_ACCESS SIGSEGV KERN_INVALID_ADDRESS at 0x00000000000063d5
cui_mouse_down                                     cui_core.c 792
-[CUIView mouseExited:]                            cui_app_cocoa.m 155
-[NSTrackingArea _dispatchMouseExited:]            AppKit
-[_NSTrackingAreaAKManager _routeEnterExitEvent:]  AppKit
[...]
-[NSApplication(NSEventRouting) nextEventMatchingMask:untilDate:inMode:dequeue:]  AppKit
cui__plat_wait                                     cui_app_cocoa.m 552
cui_app_frame                                      cui_app.c 477
spin                                               exit.c 6
main                                               exit.c 17
```

## Did you reproduce this yourself?

Yes, every time I tried.

## Analysis

- **Verified:** `mouseExited:` (`cui_app_cocoa.m:155`) runs after `cui_app_destroy` has returned, and crashes reading `self.app->ui`.

- **Inferred:** `cui__plat_shutdown` (`cui_app_cocoa.m:461`) closes the window but leaves the view's tracking area installed. AppKit keeps the view alive long enough to deliver the event. `cui_app_destroy` (`cui_app.c:183`) then frees `app`, and `CUIView.app` still points to it.

The attached patch detaches the view and removes its tracking area before `[p.window close]`:

```objc
p.window.contentView = nil;
if (p.view.tracking) [p.view removeTrackingArea:p.view.tracking];
p.view.tracking = nil;
```

**Verified:** with the patch on 1.6.0, the program ran clean in 8 of 8 runs, 2 of them under AddressSanitizer.

An alternative is to set `p.view.app = NULL` and check it in every handler. That covers any late event, but touches each handler.

## What you did not check

- Master (604c93f): not run. `cui__plat_shutdown` and `mouseExited:` read the same there.

- Other macOS versions, Intel Macs, and the software renderer.

- Late events other than `mouseExited:`.

- No automated test is attached. The crash depends on the pointer position and on event timing.
