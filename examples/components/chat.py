import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.chat_divider("Today")
        ui.chat_message("Is the build green?", author="Ada", time="09:12")
        ui.chat_message("Yes, all tests pass.", mine=True, status="Read")
        ui.typing_indicator("Ada")


cui.App("Chat", 520, 300).run(build)
