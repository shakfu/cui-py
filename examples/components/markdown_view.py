import cui

text = """## Release notes

- **Faster** start
- A [website](https://github.com/shakfu/cui-py)
- [x] Tests
- [ ] Docs

| File | Size |
|---|---:|
| a.py | 12 |
"""


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.markdown("notes", text)
        if result.link:
            cui.open_url(result.link)


cui.App("Markdown view", 520, 330).run(build)
