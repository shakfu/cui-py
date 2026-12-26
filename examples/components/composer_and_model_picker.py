import cui

draft = cui.TextBuffer(4000)
models = [cui.Model("Large", "Best answers"), cui.Model("Small", "Fast", "New")]
model = cui.Ref(0)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        action = ui.chat_composer(
            "chat", draft, placeholder="Ask a question", models=models, model=model
        )
        if action == cui.COMPOSER_SEND:
            ui.toast(f"Sent: {draft.value}")
            draft.value = ""


cui.App("Composer and model picker", 560, 140).run(build)
