import cui

ideas = [
    cui.PromptSuggestion(cui.ICON_BUG, "Find a bug", "In the last commit"),
    cui.PromptSuggestion(cui.ICON_PENCIL, "Write a test", "For the parser"),
]
vote = cui.Ref(0)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.prompt_suggestions("ideas", ideas, columns=2)
        action = ui.response_actions("answer", copy_text="The answer", vote=vote)
        if action & cui.RESPONSE_REGENERATE:
            ui.toast("Asking again")
        ui.context_meter("context", 48_000, 200_000)


cui.App("Suggestions, response actions and the context meter", 560, 190).run(build)
