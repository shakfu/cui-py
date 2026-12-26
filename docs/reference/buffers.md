# Buffers, Ref and Pty

## TextBuffer

```python
cui.TextBuffer(capacity: int = 256, value: str = '')
```

Fixed-capacity UTF-8 buffer that text components edit in place.

`capacity` counts bytes including the terminating NUL, as in C.

### <a id="textbuffer-capacity"></a>`capacity`

```python
capacity: int
```

### <a id="textbuffer-value"></a>`value`

```python
value: str
```

## Ref

```python
cui.Ref(value: _T = ...)
```

A value a component reads and writes, for an option that takes a pointer.

```python
    sel = cui.Ref(-1)
    ui.treemap("t", items, selected=sel)
    sel.value
```

C writes it during the frame, also after the call returns, so `value` is current once the frame ends. A Ref passed for an array option holds a list.

## LogBuffer

```python
cui.LogBuffer(lines: int = 4096, text_bytes: int = 262144)
```

Lines for `ui.log_view`: a ring of `lines` records over `text_bytes` of text.

When either is full the oldest lines go. Safe to append from any thread; a write made while a view uses the buffer shows from the next frame.

### <a id="logbuffer-append"></a>`append`

```python
append(text: str, level: int = ..., time: float | None = None) -> None
```

Appends one line at `level`. `time` is in seconds, by default since the buffer was made.

### <a id="logbuffer-clear"></a>`clear`

```python
clear() -> None
```

### <a id="logbuffer-total"></a>`total`

```python
total: int
```

Lines ever appended, dropped ones included.

### <a id="logbuffer-level_counts"></a>`level_counts`

```python
level_counts: tuple[int, ...]
```

Lines of each level now held, indexed by LOG\_\*.

## TerminalBuffer

```python
cui.TerminalBuffer(lines: int = 8192, text_bytes: int = 524288)
```

Output for `ui.terminal`: ANSI text in a ring of `lines` over `text_bytes`.

Safe to write from any thread; a write made while a view uses the buffer shows from the next frame.

### <a id="terminalbuffer-write"></a>`write`

```python
write(data: str | bytes | bytearray | memoryview) -> None
```

Appends output, `str` or bytes; `\n`, `\r`, `\b` and ANSI color codes apply.

### <a id="terminalbuffer-clear"></a>`clear`

```python
clear() -> None
```

### <a id="terminalbuffer-total"></a>`total`

```python
total: int
```

Lines ever started, dropped ones included.

## Pty

```python
cui.Pty(
    argv: Sequence[str | bytes | os.PathLike[str]] | None = None,
    *,
    cwd: str | bytes | os.PathLike[str] | None = None,
    font_size: float = 13.0,
)
```

A child process on a pseudo-terminal, emulated by libghostty-vt, for `ui.pty`.

`argv` None runs `$SHELL`, else `/bin/sh`. Use it from the thread that made it. The view reads the child's output, so a Pty no view shows stalls a busy child. Needs a build with `CUI_PY_PTY=ON`; see `PTY_AVAILABLE`.

### <a id="pty-close"></a>`close`

```python
close() -> None
```

Hangs up the child: SIGHUP, then SIGKILL after 0.5 s. Waits for it.

A view that shows the Pty this frame keeps it until the frame ends.

### <a id="pty-write"></a>`write`

```python
write(data: str | bytes | bytearray | memoryview) -> None
```

Sends bytes, or a str as UTF-8, to the child as typed. No paste filtering.

### <a id="pty-screen"></a>`screen`

```python
screen(selection: bool = False) -> str
```

The visible screen, or the selection, as text with trailing blanks trimmed.

### <a id="pty-title"></a>`title`

```python
title: str
```

The title the child set (OSC 0 or 2), or "".

### <a id="pty-exited"></a>`exited`

```python
exited: bool
```

True once the child exited and its output was read.

### <a id="pty-exit_code"></a>`exit_code`

```python
exit_code: int | None
```

The exit code as a shell reports it (128 + signal), or None while running.
