# Developer tools

## <a id="api-explorer"></a>API explorer

The endpoints of an API grouped by tag, each opening to show its parameters.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/api-explorer-dark.png"><img src="img/api-explorer-light.png" alt="API explorer" width="640"></picture>

```python
import cui

endpoints = [
    cui.ApiEndpoint("GET", "/users", "List users", "Users"),
    cui.ApiEndpoint(
        "GET",
        "/users/{id}",
        "Get one user",
        "Users",
        params=[cui.ApiParam("id", "path", "integer", True, "The user")],
    ),
    cui.ApiEndpoint("DELETE", "/users/{id}", "Delete a user", "Users", deprecated=True),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.api_explorer("api", endpoints, height=250)
        if result.try_it >= 0:
            ui.toast(f"Try {endpoints[result.try_it].path}")


cui.App("API explorer", 640, 300).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/api-explorer)

### <a id="api_explorer"></a>`api_explorer`

```python
ui.api_explorer(id: str, endpoints: Sequence[ApiEndpoint], *, ...) -> ApiExplorerResult
```

The endpoints of an API grouped by tag, each opening to show its parameters.

Records: [`ApiEndpoint`](../reference/records.md#apiendpoint), [`ApiExplorerResult`](../reference/records.md#apiexplorerresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |

## <a id="blame"></a>Blame

Source with who last changed each line.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/blame-dark.png"><img src="img/blame-light.png" alt="Blame" width="640"></picture>

```python
import cui

lines = ["import math", "", "def area(r):", "    return math.pi * r * r"]
commits = [
    cui.BlameCommit("4f1c2ab9", "Ada", "First version", 1_760_000_000),
    cui.BlameCommit("9d03e7c1", "Grace", "Use math.pi", 1_767_000_000),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.blame(
            "area.py",
            lines,
            [1, 1, 0, 1],
            commits,
            lang="python",
            now=1_770_000_000,
            height=150,
        )


cui.App("Blame", 640, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/blame)

### <a id="blame"></a>`blame`

```python
ui.blame(
    id: str,
    lines: Sequence[str],
    line_commit: Sequence[int],
    commits: Sequence[BlameCommit],
    *,
    ...,
) -> BlameResult
```

Source with who last changed each line.

Records: [`BlameCommit`](../reference/records.md#blamecommit), [`BlameResult`](../reference/records.md#blameresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 360 |
| `lang` | `str` | Highlights the code, as the code block |
| `now` | `int` | Ages are counted to here; 0: the clock |
| `first_line` | `int` | Number of the first line, default 1 |

## <a id="commit-graph"></a>Commit graph

Version history with its branch lanes.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/commit-graph-dark.png"><img src="img/commit-graph-light.png" alt="Commit graph" width="720"></picture>

```python
import cui

commits = [
    cui.Commit("a1b2c3d4", "Merge branch 'fix'", "Ada", "2 hours ago", "main", (1, 2)),
    cui.Commit("b2c3d4e5", "Update the docs", "Ada", "5 hours ago", None, (3, -1)),
    cui.Commit("c3d4e5f6", "Fix the crash", "Grace", "1 day ago", "fix", (3, -1)),
    cui.Commit("d4e5f6a7", "First commit", "Ada", "Mar 3", "tag: v0.1", (-1, -1)),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.commit_graph("history", commits, height=180)


cui.App("Commit graph", 720, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/commit-graph)

### <a id="commit_graph"></a>`commit_graph`

```python
ui.commit_graph(id: str, commits: Sequence[Commit], *, ...) -> CommitGraphResult
```

Version history with its branch lanes.

Records: [`Commit`](../reference/records.md#commit), [`CommitGraphResult`](../reference/records.md#commitgraphresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |

## <a id="coverage"></a>Coverage

Test coverage as a tree built from the files' paths.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/coverage-dark.png"><img src="img/coverage-light.png" alt="Coverage" width="680"></picture>

```python
import cui

files = [
    cui.CoverageFile("src/core/layout.py", 220, 209, 40, 31, 18, 18),
    cui.CoverageFile("src/core/text.py", 180, 121, 22, 10, 12, 9),
    cui.CoverageFile("src/main.py", 60, 21, 8, 2, 5, 2),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.coverage("coverage", files, height=210)
        if result.activated >= 0:
            ui.toast(files[result.activated].path or "")


cui.App("Coverage", 680, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/coverage)

### <a id="coverage"></a>`coverage`

```python
ui.coverage(id: str, files: Sequence[CoverageFile], *, ...) -> CoverageResult
```

Test coverage as a tree built from the files' paths.

Records: [`CoverageFile`](../reference/records.md#coveragefile), [`CoverageResult`](../reference/records.md#coverageresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `low` | `float` | Percent; default 50 and 80 |
| `high` | `float` | Percent; default 50 and 80 |
| `plain` | `bool` | No surface, border or rounded corners: the tree sits on what you draw behind it |

## <a id="dependency-graph"></a>Dependency graph

Nodes and directed edges laid out in layers, for build targets, packages, services or call graphs.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/dependency-graph-dark.png"><img src="img/dependency-graph-light.png" alt="Dependency graph" width="640"></picture>

```python
import cui

nodes = [
    cui.GraphNode("app", "main.py", cui.TONE_ACCENT),
    cui.GraphNode("core"),
    cui.GraphNode("text"),
    cui.GraphNode("fonts"),
]
edges = [
    cui.GraphEdge(0, 1),
    cui.GraphEdge(0, 2),
    cui.GraphEdge(1, 3),
    cui.GraphEdge(2, 3, style=cui.GRAPH_EDGE_DASHED),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.graph_view("modules", nodes, edges, height=230)


cui.App("Dependency graph", 640, 280).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/dependency-graph)

### <a id="graph_view"></a>`graph_view`

```python
ui.graph_view(
    id: str,
    nodes: Sequence[GraphNode],
    edges: Sequence[GraphEdge],
    *,
    ...,
) -> GraphResult
```

Nodes and directed edges laid out in layers, for build targets, packages, services or call graphs.

Records: [`GraphEdge`](../reference/records.md#graphedge), [`GraphNode`](../reference/records.md#graphnode), [`GraphResult`](../reference/records.md#graphresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `top_down` | `bool` | Layers stack from top to bottom instead of running side by side |
| `selected` | `Ref[int]` | The selected node or -1, kept by you; `None` keeps it in the component |
| `plain` | `bool` | No background or border: the graph sits on what you draw behind it |

## <a id="feature-flags"></a>Feature flags

Flags against environments, edited in place.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/feature-flags-dark.png"><img src="img/feature-flags-light.png" alt="Feature flags" width="720"></picture>

```python
import cui

flags = [
    cui.FeatureFlag(
        "new-search", "The new search page", [True, True, False], [100, 25, 0]
    ),
    cui.FeatureFlag("dark-mode", "A dark theme", [True, True, True], [100, 100, 100]),
]


def build(ui: cui.Context) -> None:
    global flags
    with ui.column(pad=20, gap=12):
        _, flags = ui.feature_flags("flags", flags, ["Dev", "Staging", "Production"])


cui.App("Feature flags", 720, 220).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/feature-flags)

### <a id="feature_flags"></a>`feature_flags`

```python
ui.feature_flags(
    id: str,
    flags: Sequence[FeatureFlag],
    envs: Sequence[str],
    *,
    ...,
) -> tuple[FeatureFlagsResult, list[FeatureFlag]]
```

Flags against environments, edited in place.

Returns `(changed, flags)`.

Records: [`FeatureFlag`](../reference/records.md#featureflag), [`FeatureFlagsResult`](../reference/records.md#featureflagsresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default fits the flags |

## <a id="http-request-bar"></a>HTTP request bar

The method, the URL and Send, as in an API client.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/http-request-bar-dark.png"><img src="img/http-request-bar-light.png" alt="HTTP request bar" width="600"></picture>

```python
import cui

url = cui.TextBuffer(2048, "https://example.com/users")
method = cui.HTTP_GET


def build(ui: cui.Context) -> None:
    global method
    with ui.column(pad=20, gap=12):
        result, method = ui.request_bar("request", method, url)
        if result.send:
            ui.toast(f"Send to {url.value}")
        ui.response_status(200, 0.142, 5_300)


cui.App("HTTP request bar", 600, 140).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/http-request-bar)

### <a id="request_bar"></a>`request_bar`

```python
ui.request_bar(
    id: str,
    method: int,
    url: TextBuffer,
    *,
    ...,
) -> tuple[RequestBarResult, int]
```

A method, a URL and a Send button, for an HTTP client.

Records: [`RequestBarResult`](../reference/records.md#requestbarresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `loading` | `bool` | A request is in flight: the button reads Cancel and Enter does not send |
| `placeholder` | `str` | Muted text shown while the field is empty. |

### <a id="response_status"></a>`response_status`

```python
ui.response_status(status: int, seconds: float, bytes: float) -> None
```

The status, time and size of an HTTP response.

## <a id="key-value-editor"></a>Key-value editor

Rows of key and value fields for HTTP headers, query parameters or environment variables.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/key-value-editor-dark.png"><img src="img/key-value-editor-light.png" alt="Key-value editor" width="600"></picture>

```python
import cui

headers = [
    cui.KvPair("Accept", "application/json", True),
    cui.KvPair("Authorization", "Bearer 123", True, secret=True),
]


def build(ui: cui.Context) -> None:
    global headers
    with ui.column(pad=20, gap=12):
        _, headers = ui.kv_editor(
            "headers", headers, 16, key_placeholder="Header", value_placeholder="Value"
        )


cui.App("Key-value editor", 600, 160).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/key-value-editor)

### <a id="kv_editor"></a>`kv_editor`

```python
ui.kv_editor(
    id: str,
    pairs: Sequence[KvPair],
    capacity: int,
    *,
    ...,
) -> tuple[bool, list[KvPair]]
```

Rows of key and value fields for HTTP headers, query parameters or environment variables.

Records: [`KvPair`](../reference/records.md#kvpair)

| Option | Type | Description |
|---|---|---|
| `key_placeholder` | `str` | Default "Key" |
| `value_placeholder` | `str` | Default "Value" |
| `no_toggles` | `bool` | No checkboxes: every pair is on |
| `no_secrets` | `bool` | No eye button |
| `read_only` | `bool` | Shows the value but does not let it be edited. |
| `width` | `SizeLike` | Default fill |

## <a id="keymap"></a>Keymap

A keyboard with the shortcuts on it.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/keymap-dark.png"><img src="img/keymap-light.png" alt="Keymap" width="860"></picture>

```python
import cui

bindings = [
    cui.KeymapBinding(cui.KeyCombo(cui.MOD_PRIMARY, cui.KEY_S), "Save", 0),
    cui.KeymapBinding(cui.KeyCombo(cui.MOD_PRIMARY, cui.KEY_Z), "Undo", 1),
    cui.KeymapBinding(cui.KeyCombo(cui.MOD_PRIMARY, cui.KEY_C), "Copy", 1),
]
mods = cui.Ref(cui.MOD_PRIMARY)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.keymap("keys", bindings, categories=["File", "Edit"], mods=mods)


cui.App("Keymap", 860, 370).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/keymap)

### <a id="keymap"></a>`keymap`

```python
ui.keymap(id: str, bindings: Sequence[KeymapBinding], *, ...) -> KeymapResult
```

A keyboard with the shortcuts on it.

Records: [`KeymapBinding`](../reference/records.md#keymapbinding), [`KeymapResult`](../reference/records.md#keymapresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `categories` | `Sequence[str]` | Names for the legend |
| `mods` | `Ref[int]` | The modifiers shown; None: kept for you |
| `no_function_row` | `bool` | Leaves out the row of function keys |

## <a id="network-waterfall"></a>Network waterfall

HTTP requests as a table with a timing bar each.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/network-waterfall-dark.png"><img src="img/network-waterfall-light.png" alt="Network waterfall" width="760"></picture>

```python
import cui

requests = [
    cui.NetRequest(
        "/", "GET", 200, "document", 14_200, 0.0, [0, 0.02, 0.03, 0.04, 0.11, 0.02]
    ),
    cui.NetRequest(
        "/app.js", "GET", 200, "script", 182_000, 0.23, [0.01, 0, 0, 0, 0.08, 0.14]
    ),
    cui.NetRequest(
        "/logo.png", "GET", 404, "image", 900, 0.25, [0.04, 0, 0, 0, 0.06, 0.01]
    ),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.waterfall("network", requests, dom_loaded=0.4, loaded=0.52, height=190)


cui.App("Network waterfall", 760, 240).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/network-waterfall)

### <a id="waterfall"></a>`waterfall`

```python
ui.waterfall(id: str, requests: Sequence[NetRequest], *, ...) -> WaterfallResult
```

HTTP requests as a table with a timing bar each.

Records: [`NetRequest`](../reference/records.md#netrequest), [`WaterfallResult`](../reference/records.md#waterfallresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `dom_loaded` | `float` | Seconds; 0: no line |
| `loaded` | `float` | Seconds; 0: no line |

## <a id="pipeline"></a>Pipeline

A CI or CD run: each stage is a column of its jobs with their status and duration, and connectors run between the stages.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/pipeline-dark.png"><img src="img/pipeline-light.png" alt="Pipeline" width="640"></picture>

```python
import cui

jobs = [
    cui.PipelineJob("lint", 0, cui.JOB_PASSED, 12),
    cui.PipelineJob("build", 0, cui.JOB_PASSED, 65),
    cui.PipelineJob("linux", 1, cui.JOB_PASSED, 140),
    cui.PipelineJob("macos", 1, cui.JOB_RUNNING, 95),
    cui.PipelineJob("publish", 2, cui.JOB_PENDING),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.pipeline("ci", ["Build", "Test", "Release"], jobs)


cui.App("Pipeline", 640, 150).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/pipeline)

### <a id="pipeline"></a>`pipeline`

```python
ui.pipeline(
    id: str,
    stages: Sequence[str],
    jobs: Sequence[PipelineJob],
    *,
    ...,
) -> PipelineResult
```

A CI or CD run: each stage is a column of its jobs with their status and duration, and connectors run between the stages.

Records: [`PipelineJob`](../reference/records.md#pipelinejob), [`PipelineResult`](../reference/records.md#pipelineresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `selected` | `Ref[int]` | Job shown selected, set on a click |

## <a id="problems-panel"></a>Problems panel

Compiler and linter output grouped by file, with each file's count.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/problems-panel-dark.png"><img src="img/problems-panel-light.png" alt="Problems panel" width="640"></picture>

```python
import cui

diagnostics = [
    cui.Diagnostic(
        cui.SEVERITY_ERROR, "Undefined name 'x'", "src/main.py", 12, 5, "ruff", "F821"
    ),
    cui.Diagnostic(
        cui.SEVERITY_WARNING, "Line too long", "src/main.py", 40, 121, "ruff", "E501"
    ),
    cui.Diagnostic(cui.SEVERITY_INFO, "Consider a tuple", "src/util.py", 3, 1),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.problems("problems", diagnostics, height=210)
        if result.activated >= 0:
            ui.toast(f"Open {diagnostics[result.activated].file}")


cui.App("Problems panel", 640, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/problems-panel)

### <a id="problems"></a>`problems`

```python
ui.problems(id: str, diags: Sequence[Diagnostic], *, ...) -> ProblemsResult
```

Compiler and linter output grouped by file, with each file's count.

Records: [`Diagnostic`](../reference/records.md#diagnostic), [`ProblemsResult`](../reference/records.md#problemsresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Height in points; 0 uses the component's own. |
| `no_toolbar` | `bool` | Hides the severity toggles and the filter field above the list |

## <a id="query-builder"></a>Query builder

A filter built from conditions joined by all or any, in groups that nest.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/query-builder-dark.png"><img src="img/query-builder-light.png" alt="Query builder" width="640"></picture>

```python
import cui

fields = [
    cui.QueryField("Name", cui.QUERY_TEXT),
    cui.QueryField("Age", cui.QUERY_NUMBER),
    cui.QueryField("Plan", cui.QUERY_CHOICE, ["Free", "Pro"]),
]
rules = [
    cui.QueryNode(0, True),
    cui.QueryNode(1, field=1, op=0, value="30"),
    cui.QueryNode(1, field=2, op=0, value="Pro"),
]


def build(ui: cui.Context) -> None:
    global rules
    with ui.column(pad=20, gap=12):
        _, rules = ui.query_builder("query", fields, rules, 32)


cui.App("Query builder", 640, 200).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/query-builder)

### <a id="query_builder"></a>`query_builder`

```python
ui.query_builder(
    id: str,
    fields: Sequence[QueryField],
    nodes: Sequence[QueryNode],
    capacity: int,
    *,
    ...,
) -> tuple[bool, list[QueryNode]]
```

Read-only and disabled builders preserve the input rules and count.

Records: [`QueryField`](../reference/records.md#queryfield), [`QueryNode`](../reference/records.md#querynode)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `max_depth` | `int` | How deep groups may nest, default 3 |
| `read_only` | `bool` | Shows the value but does not let it be edited. |

## <a id="regex-tester"></a>Regex tester

A pattern, its flags and a test text, with every match and group highlighted.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/regex-tester-dark.png"><img src="img/regex-tester-light.png" alt="Regex tester" width="600"></picture>

```python
import cui

pattern = cui.TextBuffer(256, r"(\w+)@(\w+)\.com")
text = cui.TextBuffer(4000, "Write to ada@example.com\nor to grace@example.com.")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.regex_tester("regex", pattern, text)


cui.App("Regex tester", 600, 370).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/regex-tester)

### <a id="regex_tester"></a>`regex_tester`

```python
ui.regex_tester(
    id: str,
    pattern: TextBuffer,
    text: TextBuffer,
    *,
    ...,
) -> RegexTesterResult
```

A pattern field with flags over a test text: every match is highlighted in the text and its groups in their own colors, and the list below shows each match with its groups. Errors show under the pattern. Both buffers are yours and edited in place.

Records: [`RegexTesterResult`](../reference/records.md#regextesterresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Of the test text, default 180 |
| `flags` | `Ref[int]` | `cui.REGEX`\_\*; None: kept for you |

## <a id="schedule-picker"></a>Schedule picker

A cron schedule edited through plain choices instead of the expression, with the next runs listed.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/schedule-picker-dark.png"><img src="img/schedule-picker-light.png" alt="Schedule picker" width="520"></picture>

```python
import cui

cron = cui.TextBuffer(64, "30 9 * * 1-5")


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.schedule_picker("schedule", cron, utc=True, now=1_767_225_600, next_count=3)
        ui.muted(ui.cron_describe(cron.value) or "Not valid")


cui.App("Schedule picker", 520, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/schedule-picker)

### <a id="schedule_picker"></a>`schedule_picker`

```python
ui.schedule_picker(id: str, cron: TextBuffer, *, ...) -> ScheduleResult
```

A cron schedule edited the friendly way: every N minutes, hourly at a minute, daily at a time, weekly on chosen days, monthly on a day, or a custom expression. It reads and writes `cron` (five fields: minute hour day month weekday) and shows what it means and when it runs next. Weekday and month names come from `ui.set_strings`.

Records: [`ScheduleResult`](../reference/records.md#scheduleresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `now` | `int` | The next runs are counted from here, Unix seconds; 0: the clock |
| `utc` | `bool` | Times in UTC instead of local time |
| `next_count` | `int` | Runs listed, default 3, 0 hides them |

### <a id="cron_describe"></a>`cron_describe`

```python
ui.cron_describe(cron: str) -> str | None
```

"Every weekday at 09:30", in frame memory; None when invalid.

## <a id="stack-trace"></a>Stack trace

An exception with its call stack.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/stack-trace-dark.png"><img src="img/stack-trace-light.png" alt="Stack trace" width="640"></picture>

```python
import cui

frames = [
    cui.StackFrame(
        "area",
        "src/shapes.py",
        4,
        12,
        source=[
            "def area(r):",
            "    if r is None:",
            "        print(r)",
            "    return math.pi * r**2",
        ],
        source_first=1,
    ),
    cui.StackFrame("main", "src/main.py", 9, 5),
    cui.StackFrame("run", "lib/runner.py", 88, 9, external=True),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.stack_trace(
            "crash",
            frames,
            title="TypeError",
            message="unsupported operand type(s) for **",
            lang="python",
        )


cui.App("Stack trace", 640, 330).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/stack-trace)

### <a id="stack_trace"></a>`stack_trace`

```python
ui.stack_trace(id: str, frames: Sequence[StackFrame], *, ...) -> StackTraceResult
```

An exception with its call stack.

Records: [`StackFrame`](../reference/records.md#stackframe), [`StackTraceResult`](../reference/records.md#stacktraceresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `title` | `str` | "TypeError" |
| `message` | `str` | "Cannot read properties of undefined" |
| `lang` | `str` | Highlights the source, as the code block |

## <a id="test-explorer"></a>Test explorer

Test results as a tree of suites and tests, each with its status and time.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/test-explorer-dark.png"><img src="img/test-explorer-light.png" alt="Test explorer" width="560"></picture>

```python
import cui

tests = [
    cui.TestItem("test_shapes.py", 0),
    cui.TestItem("test_area", 1, cui.JOB_PASSED, 0.012),
    cui.TestItem("test_negative", 1, cui.JOB_FAILED, 0.031, "assert -1 == 0"),
    cui.TestItem("test_main.py", 0),
    cui.TestItem("test_start", 1, cui.JOB_PASSED, 0.24),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        result = ui.test_explorer("tests", tests, height=270)
        if result.run_all:
            ui.toast("Run all tests")


cui.App("Test explorer", 560, 320).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/test-explorer)

### <a id="test_explorer"></a>`test_explorer`

```python
ui.test_explorer(id: str, items: Sequence[TestItem], *, ...) -> TestExplorerResult
```

Test results as a tree of suites and tests, each with its status and time.

Records: [`TestExplorerResult`](../reference/records.md#testexplorerresult), [`TestItem`](../reference/records.md#testitem)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 320 |

## <a id="time-histogram"></a>Time histogram

Event counts over time, stacked by series, as above a log search, with a legend that shows each series' total.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/time-histogram-dark.png"><img src="img/time-histogram-light.png" alt="Time histogram" width="680"></picture>

```python
import random

import cui

rng = random.Random(2)
info = cui.HistogramSeries("Info", [rng.randint(20, 60) for _ in range(60)])
errors = cui.HistogramSeries(
    "Error", [rng.randint(0, 12) for _ in range(60)], cui.TONE_DANGER
)
start = 1_767_225_600.0
first, last = start + 900, start + 1800


def build(ui: cui.Context) -> None:
    global first, last
    with ui.column(pad=20, gap=12):
        _, first, last = ui.time_histogram(
            "logs", start, 60, 60, [info, errors], first, last, height=180, utc=True
        )


cui.App("Time histogram", 680, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/time-histogram)

### <a id="time_histogram"></a>`time_histogram`

```python
ui.time_histogram(
    id: str,
    start: float,
    bucket_seconds: float,
    buckets: int,
    series: Sequence[HistogramSeries],
    sel_start: float,
    sel_end: float,
    *,
    ...,
) -> tuple[TimeHistogramResult, float, float]
```

Event counts over time, stacked by series, as above a log search, with a legend that shows each series' total.

Returns `(changed, sel_start, sel_end)`.

Records: [`HistogramSeries`](../reference/records.md#histogramseries), [`TimeHistogramResult`](../reference/records.md#timehistogramresult)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 140 |
| `utc` | `bool` | Label times in UTC instead of local time |

## <a id="trace-viewer"></a>Trace viewer

A tracing timeline in the manner of a performance panel.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/trace-viewer-dark.png"><img src="img/trace-viewer-light.png" alt="Trace viewer" width="720"></picture>

```python
import cui

tracks = [cui.TraceTrack("Main thread"), cui.TraceTrack("Worker")]
spans = [
    cui.TraceSpan("frame", 0.000, 0.016, 0, 0, 0),
    cui.TraceSpan("layout", 0.001, 0.006, 0, 1, 1),
    cui.TraceSpan("draw", 0.007, 0.015, 0, 1, 2),
    cui.TraceSpan("decode image", 0.003, 0.012, 1, 0, 3),
]
view = cui.TraceView()
selected = -1


def build(ui: cui.Context) -> None:
    global tracks, view, selected
    with ui.column(pad=20, gap=12):
        _, tracks, view, selected = ui.trace_view(
            "trace", tracks, spans, view, selected, height=230
        )


cui.App("Trace viewer", 720, 280).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/trace-viewer)

### <a id="trace_view"></a>`trace_view`

```python
ui.trace_view(
    id: str,
    tracks: Sequence[TraceTrack],
    spans: Sequence[TraceSpan],
    view: TraceView,
    selected: int,
    *,
    ...,
) -> tuple[TraceResult, list[TraceTrack], TraceView, int]
```

Spans of time on tracks, to zoom and pan.

Returns `(changed, tracks, view, selected)`.

Records: [`TraceLink`](../reference/records.md#tracelink), [`TraceMarker`](../reference/records.md#tracemarker), [`TraceResult`](../reference/records.md#traceresult), [`TraceSpan`](../reference/records.md#tracespan), [`TraceTrack`](../reference/records.md#tracetrack), [`TraceView`](../reference/records.md#traceview)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `height` | `float` | Default 320 |
| `row_height` | `float` | Default 20 |
| `markers` | `Sequence[TraceMarker]` | Moments drawn as lines across every lane, named in a strip under the ruler |
| `links` | `Sequence[TraceLink]` | Dependencies drawn as curves between spans |
| `colors` | `Sequence[ColorLike]` | Span colors, as in cui\_flame\_opts; `None`: the six series colors |
| `clock_epoch` | `float` | Nonzero: span time 0 is this Unix time (seconds) and the ruler reads the local clock - "14:00", "Sat, Nov 15" - on whole clock steps, where it counts durations otherwise |
| `utc` | `bool` | With `clock_epoch`: the ruler reads UTC instead of local time |
| `gutter_width` | `float` | Lane-name column width in points; 0: 150 (96 below 560 wide), clamped to leave room for the plot |

### <a id="trace_span_rect"></a>`trace_span_rect`

```python
ui.trace_span_rect(trace: int, span: TraceSpan) -> Rect
```

Where a span is drawn, in points, or zero size when out of view or folded. `trace` is `last_id()` right after `trace_view`.

Records: [`Rect`](../reference/records.md#rect), [`TraceSpan`](../reference/records.md#tracespan)

## <a id="uptime-bars"></a>Uptime bars

A status page: each service's current state and a bar for each day of its history.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/uptime-bars-dark.png"><img src="img/uptime-bars-light.png" alt="Uptime bars" width="640"></picture>

```python
import datetime

import cui

services = [
    cui.UptimeService("Website", [1.0] * 60 + [0.97] + [1.0] * 29),
    cui.UptimeService("Database", [1.0] * 80 + [0.62] + [1.0] * 9),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.uptime("status", services, last_day=datetime.date(2026, 3, 31))


cui.App("Uptime bars", 640, 210).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/uptime-bars)

### <a id="uptime"></a>`uptime`

```python
ui.uptime(id: str, services: Sequence[UptimeService], *, ...) -> UptimeResult
```

A status page: each service's current state and a bar for each day of its history.

Records: [`UptimeResult`](../reference/records.md#uptimeresult), [`UptimeService`](../reference/records.md#uptimeservice)

| Option | Type | Description |
|---|---|---|
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `last_day` | `DateLike` | The date of the last value, for the tooltips |
