# Feature request: this frame's key presses and text, in order

Filed 2026-12-28 as [#353](https://github.com/yappologistic/CUI/issues/353). Sections follow CUI's feature request form. Follows [#253](https://github.com/yappologistic/CUI/issues/253).

Title: `Let a component read this frame's key presses and text in order`

## Who wrote this request?

Human + AI agent

## AI model and version

Claude Opus 5.6 (claude-opus-5-6) in Claude Code

## The problem

I maintain a terminal component for CUI. It forwards keys and typed text to a child process, so it needs each press with its modifiers, in order. The query API loses four things when several events arrive before one frame:

1. **Modifiers.** `cui_key_mods` has one value per frame. Since a569917 (#253) CUI stores the modifiers of each key, but only `cui_shortcut` reads them.

2. **Order of keys.** `cui_key_pressed` says which keys were pressed, not in which order.

3. **Repeats.** Enter pressed twice reads as pressed once.

4. **Text.** `cui.h` has no query for typed text. My component reads the private `text_in`, which does not say whether Enter came before or after the text.

Fast input, such as `xdotool`, or a slow frame triggers this. Example: Ctrl+C, `ls`, Enter, Enter before one frame. On master (f6e58e6), a loop over all keys with `cui_key_pressed` and `cui_key_mods` prints:

```text
today: Enter, ctrl 0
today: C, ctrl 0
```

## Proposal

Two queries that return the existing `cui_input_event`:

```c
/* The key presses and typed text of this frame, in the order they arrived, for a
 * component that forwards input, such as a terminal. Only CUI_INPUT_KEY with
 * `down` set and CUI_INPUT_TEXT are listed; a key repeat is one more press. Events
 * a component has already used stay in the list. `text` is valid until the frame ends. */
CUI_API int cui_frame_input_count(cui_ctx *ui);
CUI_API bool cui_frame_input(cui_ctx *ui, int index, cui_input_event *out);   /* false when index is out of range */
```

Use in a component:

```c
cui_input_event e;
for (int i = 0; cui_frame_input(ui, i, &e); i++) {
    if (e.kind == CUI_INPUT_TEXT) send_text(e.text);
    else send_key(e.key, e.mods);
}
```

With the prototype below, the same input prints:

```text
proposed: C, ctrl 1
proposed: text "ls"
proposed: Enter, ctrl 0
proposed: Enter, ctrl 0
```

Existing queries and components do not change.

### Open questions

- **Used events.** Components mark a key as used by clearing `kpressed`. The list ignores that, so a caller must also check `cui_key_pressed`. Skipping used keys in the list is the alternative.

- **Taking events.** A component cannot mark keys or text as used through the public API. Mine writes to `kpressed` and `text_in`. A `cui_frame_input_take(ui, index)` could follow; I left it out to keep this small.

- **Size.** The prototype adds about 3.6 KB to `cui_ctx`. It keeps 512 events and drops later ones. Text over the 255 bytes that `text_in` holds is dropped as before.

### Prototype

Applies to master (f6e58e6) with `git apply`. I checked it on macOS arm64 without a window backend:

- `cui_tests` under AddressSanitizer: `14953 checks, 0 failed`.

- 2000 presses and 2000 texts before one frame, under AddressSanitizer: no error. The list holds 255 texts and 255 presses, CUI's existing limits.

- The other 15 headless tests pass; `cui_screenshots` ran in a Release build, the rest under AddressSanitizer.

Not done: tests in `cui_tests`, `cui-api.json`, the docs, and a run with window backends.

<details>
<summary>cui-frame-input.patch</summary>

```diff
diff --git a/include/cui/cui.h b/include/cui/cui.h
index a022fa0..2d9f06d 100644
--- a/include/cui/cui.h
+++ b/include/cui/cui.h
@@ -309,6 +309,13 @@ typedef bool (*cui_input_hook_fn)(cui_ctx *ui, const cui_input_event *event, voi
 /* NULL unregisters. Install before input delivery; do not change inside hook. */
 CUI_API void cui_set_input_hook(cui_ctx *ui, cui_input_hook_fn hook, void *user);
 
+/* The key presses and typed text of this frame, in the order they arrived, for a
+ * component that forwards input, such as a terminal. Only CUI_INPUT_KEY with
+ * `down` set and CUI_INPUT_TEXT are listed; a key repeat is one more press. Events
+ * a component has already used stay in the list. `text` is valid until the frame ends. */
+CUI_API int cui_frame_input_count(cui_ctx *ui);
+CUI_API bool cui_frame_input(cui_ctx *ui, int index, cui_input_event *out);   /* false when index is out of range */
+
 /* Dispatch one captured KEY, TEXT or FOCUS event after begin_frame and before
  * component submission. Unregister capture while dispatching. Physical key and
  * modifier state updates before route; true stops actions, not bookkeeping.
diff --git a/src/cui_core.c b/src/cui_core.c
index ee9f6f4..b4dabc7 100644
--- a/src/cui_core.c
+++ b/src/cui_core.c
@@ -841,6 +841,10 @@ static void cui__key_action(cui_ctx *ui, const cui_input_event *event) {
     if (event->key > 0 && event->key < CUI_KEY_COUNT && event->down && ui->kpressed[event->key] < 255) {
         ui->kpressed[event->key]++;
         ui->kmods[event->key] = (uint8_t)event->mods;
+        if (ui->input_log_n < (int)CUI_COUNTOF(ui->input_log)) {
+            ui->input_log[ui->input_log_n].key = (uint16_t)event->key;
+            ui->input_log[ui->input_log_n++].mods = (uint8_t)event->mods;
+        }
     }
 }
 void cui_input_key(cui_ctx *ui, cui_key key, bool down, int mods) {
@@ -913,6 +917,12 @@ void cui_input_text(cui_ctx *ui, const char *utf8) {
     if ((size_t)ui->text_in_len + kept >= sizeof ui->text_in) return;
     memcpy(ui->text_in + ui->text_in_len, utf8, kept + 1);
     ui->text_in_len += (int)kept;
+    if (ui->input_log_n < (int)CUI_COUNTOF(ui->input_log) && (size_t)ui->input_text_len + kept < sizeof ui->input_text) {
+        ui->input_log[ui->input_log_n].key = CUI_KEY_NONE;
+        ui->input_log[ui->input_log_n++].text = (uint16_t)ui->input_text_len;
+        memcpy(ui->input_text + ui->input_text_len, utf8, kept + 1);
+        ui->input_text_len += (int)kept + 1;
+    }
     cui__poke(ui);
 }
 
@@ -982,6 +992,14 @@ void cui_input_focus(cui_ctx *ui, bool focused) {
 bool cui_key_pressed(cui_ctx *ui, cui_key k) { return k > 0 && k < CUI_KEY_COUNT && ui->kpressed[k] > 0; }
 bool cui_key_down(cui_ctx *ui, cui_key k) { return k > 0 && k < CUI_KEY_COUNT && ui->kdown[k]; }
 int cui_key_mods(cui_ctx *ui) { return ui->mods; }
+int cui_frame_input_count(cui_ctx *ui) { return ui->input_log_n; }
+bool cui_frame_input(cui_ctx *ui, int i, cui_input_event *out) {
+    if (i < 0 || i >= ui->input_log_n) return false;
+    const cui_key key = (cui_key)ui->input_log[i].key;
+    if (key) *out = (cui_input_event){ .kind = CUI_INPUT_KEY, .key = key, .down = true, .mods = ui->input_log[i].mods };
+    else *out = (cui_input_event){ .kind = CUI_INPUT_TEXT, .text = ui->input_text + ui->input_log[i].text };
+    return true;
+}
 bool cui_shortcut(cui_ctx *ui, int mods, cui_key key) {
     int relevant = CUI_MOD_SHIFT | CUI_MOD_CTRL | CUI_MOD_ALT | CUI_MOD_SUPER;
     return cui_key_pressed(ui, key) && (ui->kmods[key] & relevant) == mods;
@@ -1608,6 +1626,7 @@ void cui_end_frame(cui_ctx *ui) {
     cui__pointer_due(ui);
     ui->wanted_frame = cui_needs_redraw(ui);
     ui->text_in_len = 0;
+    ui->input_log_n = ui->input_text_len = 0;
     ui->text_in[0] = 0;
     ui->input_this_frame = false;
     ui->drop_count = 0;
diff --git a/src/cui_internal.h b/src/cui_internal.h
index 5676fa5..8bcfbd9 100644
--- a/src/cui_internal.h
+++ b/src/cui_internal.h
@@ -703,6 +703,10 @@ struct cui_ctx {
     bool mods_held;                 /* a press or the wheel keeps `mods` until a frame has seen it, */
     int mods_next;                  /* and this is what the keyboard has by now: the same as `mods` otherwise */
     char text_in[256]; int text_in_len;
+    /* presses and text in order, for cui_frame_input; every piece of text_in ends with a NUL here, so twice its size fits */
+    struct { uint16_t key, text; uint8_t mods; } input_log[512];   /* key 0: the text at `text` in input_text */
+    int input_log_n;
+    char input_text[512]; int input_text_len;
     /* IME bridge: the platform layer queues edits between frames (applied to the
      * focused edit inside the frame), and the focused edit's document is mirrored back
      * over the set_edit_doc hook. Offsets are in code points. The document is growable:
```

</details>

## Alternatives you considered

- **`cui_set_input_hook`.** It reports every event in order, with modifiers. A context has one hook, and it belongs to the app. A component that sets its own replaces the app's hook, and cannot restore it, as there is no getter.

- **`int cui_key_press_mods(cui_ctx *ui, cui_key key)`.** One line over the stored `kmods`. I tested it: it fixes the modifiers, but not order, repeats or text. If you prefer a minimal change, it would still help.

- **`cui_shortcut` for each modifier combination.** It works today for modifiers only, with up to 16 calls per pressed key.

## Confirmation

- [x] I checked the existing components (docs or live docs) and this is not already possible.
- [x] If an AI was involved, its exact model is named above.
