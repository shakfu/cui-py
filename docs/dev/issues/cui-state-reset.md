# Upstream issue for yappologistic/CUI

Filed 2026-12-26 as [#251](https://github.com/yappologistic/CUI/issues/251), with the patch inline. Sections follow CUI's bug report form. The patch is `docs/dev/issues/cui-state-reset.patch`; it applies to 1.6.0 and to master (604c93f). cui-py carries the same patch as `thirdparty/patches/cui-state-reset.patch`.

---

**Title:** `cui_state` hands one component's state to another type that reuses the id

**Who wrote this report:** AI agent, in Claude Code. Claude Opus 5.5 (claude-opus-5-5) found the bug, wrote the patch and the first draft. Claude Opus 5.6 (claude-opus-5-6) reran the checks on master and wrote this version.

**Human review before posting:** Yes.

## Summary

`cui_state(ui, id, size)` returns the existing entry for `id` and grows it to `size`. It does not check that the caller is the same kind of component. A second type that uses the same id reads the first one's bytes as its own struct, pointers included, and memory is corrupted.

## Environment

- OS: macOS 26.7.4, arm64

- Compiler: Apple clang version 21.0.0 (clang-2100.5.3.3)

- CUI commit: 604c93f (master), Debug build

- Window backend: none, built with `-DCUI_WITH_APP=OFF`

- Renderer: software

- Display scale: not applicable

## Steps to reproduce

The program draws a menu bar with the id `x` for two frames, then a node editor with the same id.

```c
/* Build CUI with -DCUI_WITH_APP=OFF -DCMAKE_C_FLAGS=-fsanitize=address, then:
   cc -fsanitize=address -g -I include repro.c libcui.a */
#include <cui/cui.h>
#include <cui/cui_render.h>

int main(void) {
    cui_sw_renderer *sw = cui_sw_create();
    cui_ctx_desc d = { .renderer = cui_sw_iface(sw) };
    cui_ctx *ui = cui_create(&d);
    cui_node_view view = { 0 };
    for (int f = 0; f < 4; f++) {
        cui_begin_frame(ui, 1.0f / 60.0f);
        if (f < 2) {
            cui_menu_bar_begin(ui, "x", NULL);
            cui_menu_bar_end(ui);
        } else if (cui_node_editor_begin(ui, "x", &view)) {
            cui_node_editor_end(ui);
        }
        cui_end_frame(ui);
    }
    cui_destroy(ui);
    cui_sw_destroy(sw);
    return 0;
}
```

## Expected result

Exit status 0. The node editor starts from zeroed state.

## Actual result

The process aborts with exit status 134, with and without AddressSanitizer. `cui__ne_dtor` frees bytes that the menu bar wrote.

## Evidence

On master (604c93f), with AddressSanitizer:

```text
==69928==ERROR: AddressSanitizer: SEGV on unknown address 0xfffffffefffffff1 (pc 0x000101412588 bp 0x00016f4258a0 sp 0x00016f425860 T0)
==69928==The signal is caused by a READ memory access.
    #0 0x000101412588 in __asan::Allocator::Deallocate(void*, unsigned long, unsigned long, __sanitizer::BufferedStackTrace*, __asan::AllocType)+0x78 (libclang_rt.asan_osx_dynamic.dylib:arm64e+0x2588)
    #1 0x0001014513c8 in free+0xdc (libclang_rt.asan_osx_dynamic.dylib:arm64e+0x413c8)
    #2 0x0001009dbbc8 in cui__default_free cui_core.c:12
    #3 0x0001009d9060 in cui__free cui_core.c:24
    #4 0x000100b3b38c in cui__ne_dtor cui_nodes.c:391
    #5 0x0001009dbf5c in cui_destroy cui_core.c:272
    #6 0x0001009d8bf4 in main repro.c:21
    #7 0x000183fa94e0 in start+0x1b4c (dyld:arm64e+0x204e0)
[...]
SUMMARY: AddressSanitizer: SEGV cui_core.c:12 in cui__default_free
```

The reverse order, node editor first and menu bar second, fails in the same destructor:

```text
==70375==ERROR: AddressSanitizer: SEGV on unknown address 0xfffffffefffffff1 (pc 0x000103a76588 bp 0x00016cfb18e0 sp 0x00016cfb18a0 T0)
==70375==The signal is caused by a READ memory access.
    #0 0x000103a76588 in __asan::Allocator::Deallocate(void*, unsigned long, unsigned long, __sanitizer::BufferedStackTrace*, __asan::AllocType)+0x78 (libclang_rt.asan_osx_dynamic.dylib:arm64e+0x2588)
    #1 0x000103ab53c8 in free+0xdc (libclang_rt.asan_osx_dynamic.dylib:arm64e+0x413c8)
    #2 0x000102e4fbc8 in cui__default_free cui_core.c:12
    #3 0x000102e4d060 in cui__free cui_core.c:24
    #4 0x000102faf38c in cui__ne_dtor cui_nodes.c:391
    #5 0x000102e4ff5c in cui_destroy cui_core.c:272
    #6 0x000102e4cbf4 in main rev.c:21
    #7 0x000183fa94e0 in start+0x1b4c (dyld:arm64e+0x204e0)
[...]
```

With the attached patch on master, both programs exit with status 0 under AddressSanitizer. `cui_tests`, also under AddressSanitizer:

```text
7932 checks, 0 failed
```

## Did you reproduce this yourself?

Yes, every time I tried.

## Analysis

**Verified:** `cui_state` (`cui_core.c:403`) only compares `e->size < size`. It keeps the old bytes and the old destructor.

`docs/architecture.md` calls two things with one id a caller bug. Here that bug corrupts memory, and it is easy to trigger:

- Ids come from labels, so two components with the same label collide.

- An entry with data lives for 300 unused frames (`cui_core.c:444`), so the two calls need not be in one frame.

- Reusing a label after switching views is enough.

### Proposed fix

Treat a request at a different size as a new owner. Free the old data with its destructor and start from zeroed memory:

```c
if (e->data && e->size != size) cui__state_drop_data(ui, e);  /* dtor, free, clear dtor */
```

The JSON viewer varies its sizes on purpose, for its fold bitmap and for the selected path and value. **Verified:** the size check alone fails 6 of 7932 checks in `cui_tests` (`test_main.c:3649` to `3660`). The patch adds an internal `cui__state_buf` with the old grow-and-keep behavior and uses it at those 4 call sites in `cui_code.c`.

**Inferred**, by searching `src/` on master: every other `cui_state` call asks for a fixed size per id.

### Limits of the patch

- It changes public behavior. A user component that varies its size now loses its state on each change. The patch documents this in `cui.h`.

- Size stands in for type. Two types with states of the same size still collide. A type tag argument would fix that, but changes the API.

- Two types that alternate on one id within a frame reset each other every frame.

- **Inferred:** a component that holds its state pointer while a child of another type uses the same id would hold freed memory. Scopes push an id, so a child's id should differ. I found no such case.

An alternative is an assertion on a size mismatch in debug builds. It reports the caller's bug, but release builds stay unsafe.

## What you did not check

- Linux and Windows. The code is not platform specific, so I expect the same result there.

- Component pairs other than menu bar and node editor.

- Whether any application depends on `cui_state` keeping bytes across a size change.

- The patch adds no test to `cui_tests`. The program above can become one.
