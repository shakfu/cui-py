# Logs and terminals

## Log view

`ui.log_view` shows a [`cui.LogBuffer`](../reference/buffers.md#logbuffer), which drops its oldest lines when full. Any thread may write to it:

```python
import cui

log = cui.LogBuffer(lines=4096)
log.append("Disk almost full", cui.LOG_WARN)

def build(ui: cui.Context) -> None:
    ui.log_view("log", log, timestamps=True)

cui.App("Log", 560, 240).run(build)
```

After a thread writes, it calls `app.wake()`, so that a waiting window draws the change.

## Command output

`ui.terminal` shows a [`cui.TerminalBuffer`](../reference/buffers.md#terminalbuffer), with ANSI colors and an input line. It runs nothing itself:

```python
out = cui.TerminalBuffer()
out.write("Type a command.\n")

def build(ui: cui.Context) -> None:
    result = ui.terminal("console", out)
    if result.command is not None:
        out.write(f"\x1b[32mran\x1b[0m {result.command}\n")
```

## A real terminal

[`cui.Pty`](../reference/buffers.md#pty) runs a program on a pseudo-terminal, and `ui.pty` shows it. [libghostty-vt](https://lib.ghostty.org/vt/) parses the output.

```python
if cui.PTY_AVAILABLE:
    app = cui.App("Python", 720, 420)
    with cui.Pty(["python3", "-q"]) as p:
        for ui in app.frames():
            ui.pty("repl", p)
            if p.exited:
                break
    app.close()
```

- The Linux and macOS wheels include it. Windows has no pty, and `cui.PTY_AVAILABLE` is false there.

- The view reads the program's output each frame. A `Pty` that no view shows stalls a program that writes a lot.

- `p.write()` sends input, and `p.screen()` returns the screen as text.

- A `Pty` works only on the thread that made it.

A build from source leaves it out. To include it, install [Zig 0.17](https://lib.ghostty.org/vt/installing.html) and CMake 3.19 or later:

```bash
make build-pty        # from a checkout
pip install cui-py --no-binary cui-py -C cmake.define.CUI_PY_PTY=ON
```

`examples/term.py` is a terminal window. `examples/ide.py` puts one beside a file tree and editors.
