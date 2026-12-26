# cui-py

cui-py is a Python binding for [CUI](https://github.com/yappologistic/CUI), a UI library in C with about 210 components. It opens native windows on macOS, Linux and Windows, and it has no runtime dependencies.

```bash
pip install cui-py
```

```python
import cui

clicks = 0

def build(ui: cui.Context) -> None:
    global clicks
    with ui.column(pad=32, gap=16):
        ui.heading("Hello, CUI", 2)
        if ui.button("Click me", variant=cui.BUTTON_PRIMARY):
            clicks += 1
        ui.text(f"Clicked {clicks} times")

cui.App("Hello", 420, 300).run(build)
```

- [Getting started](guide/getting-started.md) installs it and explains this program.

- [Components](components/index.md) shows each component, its code and its options.

- [Reference](reference/app.md) lists the window, the context, records and constants.

Status: alpha. cui-py 0.4 wraps CUI 1.6.0.
