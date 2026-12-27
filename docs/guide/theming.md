# Themes and fonts

## Light, dark and accent

```python
import cui

dark = False

def build(ui: cui.Context) -> None:
    global dark
    with ui.column(pad=24, gap=12, height=cui.FILL, bg=cui.COLOR_BACKGROUND):
        changed, dark = ui.switch("Dark", dark)
        if changed:
            ui.set_theme(cui.THEME_DARK if dark else cui.THEME_LIGHT)
        if ui.button("Green accent", variant=cui.BUTTON_PRIMARY):
            ui.set_accent(cui.ACCENT_GREEN)

cui.App("Theme", 360, 200, accent=cui.ACCENT_BLUE).run(build)
```

`App(follow_system_theme=True)` follows the setting of the system.

Use the [theme colors](../reference/constants.md#theme-colors), such as `cui.COLOR_SURFACE` and `cui.COLOR_DANGER`, instead of fixed ones. They change with the theme.

## Your own theme

`ui.theme_update` changes the fields you give and keeps the others. [`Theme`](../reference/records.md#theme) lists them:

```python
with cui.Context() as ctx:
    ctx.theme_update({"radius_control": 4, "text_body": 14})
```

Do this once, for example on `app.ui` before `run`.

## Fonts

CUI embeds Inter for text, Geist for large headings and Geist Mono for code. They cover Latin text.

To use another font, load it and give it a role:

```python
def use_font(ui: cui.Context, path: str) -> None:
    font = ui.font_load_file(path)
    if font >= 0:
        ui.font_set_role(cui.FONT_BODY, font)
        ui.font_set_role(cui.FONT_MEDIUM, font)
```

To keep Inter and add letters it lacks, use `ui.font_add_fallback(cui.FONT_BODY, font)` instead.

- **Chinese, Japanese and Korean:** `ui.font_add_system_fallback()` finds a font of the system.

- **Emoji:** `ui.emoji_font_load_system()` loads the system's emoji.

- **Arabic, Persian and Hebrew:** experimental, on the `text-shaping` branch only. Load a font that has the letters. Letters join and read in the right order in labels, buttons and single-line fields. Text areas, password fields, the code editor and IME composition do not support them yet.

## Reading direction

`direction=cui.DIRECTION_RTL` on a container places its children from right to left. Text in it starts at the right edge. A single-line field also takes the direction of its first letter.

## Text inside components

Components have a few words of their own, such as "Search" and month names. `ui.set_strings` replaces them; see [`Strings`](../reference/records.md#strings).
