import cui

output = cui.TerminalBuffer()
output.write("\x1b[32m164 passed\x1b[0m in 1.31s\n")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.terminal("console", output, height=210)
        if result.command is not None:
            output.write(f"ran {result.command}\n")


cui.App("Terminal", 560, 260).run(build)
