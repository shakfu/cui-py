# Functions

Functions of the `cui` module. They need no window.

## <a id="px"></a>`px`

```python
cui.px(v: float) -> Size
```

A fixed size in points.

## <a id="pct"></a>`pct`

```python
cui.pct(p: float) -> Size
```

A size in percent of the parent, 0..100.

## <a id="grow"></a>`grow`

```python
cui.grow(w: float = 1) -> Size
```

A share of the space left, weighted by `w`.

## <a id="rgb"></a>`rgb`

```python
cui.rgb(hex: int) -> Color
```

Color from 0xRRGGBB.

## <a id="rgba"></a>`rgba`

```python
cui.rgba(hex: int) -> Color
```

Color from 0xRRGGBBAA.

## <a id="open_url"></a>`open_url`

```python
cui.open_url(url: str) -> bool
```

Opens a URL or file with the system's default handler.

## <a id="write_png"></a>`write_png`

```python
cui.write_png(
    path: str | os.PathLike[str],
    rgba: bytes,
    width: int,
    height: int,
) -> None
```

Writes a PNG file (RGBA pixels). Returns false on failure.

## <a id="tree_sort"></a>`tree_sort`

```python
cui.tree_sort(
    nodes: Sequence[TreeNode],
    root: int,
    cmp: Callable[[int, int], float],
) -> tuple[int, list[TreeNode]]
```

Sorts every sibling list (stable) by cmp, relinking the nodes. Returns the new first top level node.

## <a id="accent_name"></a>`accent_name`

```python
cui.accent_name(accent: int) -> str | None
```

The name of an `ACCENT_*`.

## <a id="oklch"></a>`oklch`

```python
cui.oklch(l: float, c: float, h_degrees: float, alpha: float) -> Color
```

Color helpers. Mixing is done in OKLab, like CSS color-mix(in oklab).

## <a id="mix"></a>`mix`

```python
cui.mix(a: ColorLike, b: ColorLike, t: float) -> Color
```

The color between `a` and `b`; `t` 0 is `a` and 1 is `b`.

## <a id="alpha"></a>`alpha`

```python
cui.alpha(c: ColorLike, alpha_multiplier: float) -> Color
```

The color `c` with its opacity multiplied.

## <a id="date_today"></a>`date_today`

```python
cui.date_today() -> datetime.date | None
```

Today's date in local time.

## <a id="tree_move"></a>`tree_move`

```python
cui.tree_move(
    nodes: Sequence[TreeNode],
    root: int,
    move: Sequence[int],
    target: int,
    where: int,
) -> tuple[int, list[TreeNode]]
```

Moves nodes, each with its subtree, before, into (after the last child) or after target, keeping their order, and relinks the nodes. Returns the new first top level node. A target that is one of the nodes or inside one, or a node listed twice, moves nothing. Flags stay as they are: open the target yourself if you want the moved nodes in view.

## <a id="fs_list"></a>`fs_list`

```python
cui.fs_list(path: str, cap: int, hidden: bool) -> tuple[int, list[FileEntry]]
```

Lists a folder: the number of entries, or -1 if it cannot be read, then up to `cap` of them.

## <a id="markdown_apply_task"></a>`markdown_apply_task`

```python
cui.markdown_apply_task(text: str, result: MarkdownResult) -> tuple[bool, str]
```

Writes a reported task toggle into text ('x' or ' ' between the brackets). Returns false when nothing was toggled or text no longer has a box there.

## <a id="diff_compute"></a>`diff_compute`

```python
cui.diff_compute(
    old_text: str,
    new_text: str,
    flags: int,
    cap: int,
) -> tuple[int, list[DiffHunk], DiffStats]
```

Compares two texts line by line: the number of hunks, the hunks and the totals.

## <a id="diff_words"></a>`diff_words`

```python
cui.diff_words(
    old_line: str,
    new_line: str,
    cap: int,
) -> tuple[bool, list[DiffRange], list[DiffRange]]
```

Compares two versions of a line. False when they differ too much for marks to help.

## <a id="voice_resample"></a>`voice_resample`

```python
cui.voice_resample(
    levels: Sequence[float],
    out: Sequence[float],
) -> tuple[int, list[float]]
```

Resamples a clip to `columns` levels the way the clip strip does (the loudest level of each stretch; a stretch with no audio stays CUI\_VOICE\_SILENT), for keeping a short waveform with a message. Returns the number written.

## <a id="date_to_days"></a>`date_to_days`

```python
cui.date_to_days(d: DateLike) -> int
```

days since 1970-01-01

## <a id="date_from_days"></a>`date_from_days`

```python
cui.date_from_days(days: int) -> datetime.date | None
```

The date `days` after 1970-01-01.

## <a id="path_has_extension"></a>`path_has_extension`

```python
cui.path_has_extension(path: str, accept: str) -> bool
```

True if the path ends in one of the extensions in `accept`.

## <a id="key_name"></a>`key_name`

```python
cui.key_name(key: int) -> str | None
```

The name of a `KEY_*`.

## <a id="flame_sort"></a>`flame_sort`

```python
cui.flame_sort(spans: Sequence[FlameSpan]) -> list[FlameSpan]
```

Sorts spans into the order the graph needs: by depth, then start (longer first on ties).

## <a id="curve_eval"></a>`curve_eval`

```python
cui.curve_eval(keys: Sequence[CurveKey], x: float) -> float
```

The curve's value at x: exactly what the editor draws. keys sorted by x.

## <a id="gradient_eval"></a>`gradient_eval`

```python
cui.gradient_eval(stops: Sequence[GradientStop], t: float) -> Color
```

The color at t: exactly what the ramp shows (each channel, alpha too, interpolated in sRGB between the stops on either side; the end colors continue past the first and last stop).

## <a id="query_op_name"></a>`query_op_name`

```python
cui.query_op_name(type: int, op: int) -> str | None
```

the operators of a type: text "is", "is not", "contains", "does not contain", "starts with", "ends with"; number "=", "!=", "&gt;", "&gt;=", "&lt;", "&lt;="; choice "is", "is not"; bool "is true", "is false". None past the last.

## <a id="query_text"></a>`query_text`

```python
cui.query_text(
    fields: Sequence[QueryField],
    nodes: Sequence[QueryNode],
    out: TextBuffer,
) -> int
```

Writes a query of `ui.query_builder` as text into `out`. Returns its length.

## <a id="query_match"></a>`query_match`

```python
cui.query_match(
    fields: Sequence[QueryField],
    nodes: Sequence[QueryNode],
    values: Sequence[str],
) -> bool
```

values\[i\] is the record's value for field i, as text ("1", "true", "open").

## <a id="cron_next"></a>`cron_next`

```python
cui.cron_next(cron: str, after: int, utc_offset: int) -> tuple[bool, int]
```

The first time after `after` (Unix seconds) the expression matches, in the time zone that is utc\_offset minutes east of UTC. Supports \*, lists, ranges, steps and the names JAN-DEC and SUN-SAT. False when it is invalid or never runs in the next five years.

## <a id="trace_sort"></a>`trace_sort`

```python
cui.trace_sort(spans: Sequence[TraceSpan]) -> list[TraceSpan]
```

The spans in the order `ui.trace_view` needs.

## <a id="regex_search"></a>`regex_search`

```python
cui.regex_search(
    pattern: str,
    flags: int,
    text: str,
    from_: int,
) -> tuple[int, RegexMatch, str | None]
```

Finds the first match in `text` from byte `from_` on. Returns its result, the match and an error message.

## <a id="http_reason"></a>`http_reason`

```python
cui.http_reason(status: int) -> str | None
```

"Not Found"; "" when unknown

## <a id="http_method_name"></a>`http_method_name`

```python
cui.http_method_name(method: int) -> str | None
```

The name of an `HTTP_*` method, such as `GET`.

## <a id="url_params"></a>`url_params`

```python
cui.url_params(url: str, cap: int) -> tuple[int, list[KvPair]]
```

returns the pairs written

## <a id="url_set_params"></a>`url_set_params`

```python
cui.url_set_params(url: TextBuffer, pairs: Sequence[KvPair]) -> bool
```

enabled pairs; false when it did not fit
