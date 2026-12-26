# AI interfaces

## <a id="agent-plan-and-status"></a>Agent plan and status

The steps an agent is working through, and a pill that says what it is doing now.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/agent-plan-and-status-dark.png"><img src="img/agent-plan-and-status-light.png" alt="Agent plan and status" width="480"></picture>

```python
import cui

steps = [
    cui.PlanStep("Read the code", status=cui.TASK_DONE),
    cui.PlanStep("Fix the bug", "src/main.py", cui.TASK_RUNNING),
    cui.PlanStep("Run the tests", status=cui.TASK_PENDING),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.agent_plan("plan", steps, title="Plan")
        ui.agent_status("Editing src/main.py", status=cui.TASK_RUNNING, seconds=12)


cui.App("Agent plan and status", 480, 260).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/agent-plan-and-status)

### <a id="agent_plan"></a>`agent_plan`

```python
ui.agent_plan(id: str, steps: Sequence[PlanStep], *, ...) -> int
```

The steps of an agent's plan with their status. Returns the index of the one clicked, or -1.

Records: [`PlanStep`](../reference/records.md#planstep)

| Option | Type | Description |
|---|---|---|
| `title` | `str` | Heading of the plan, default "Plan" |

### <a id="agent_status"></a>`agent_status`

```python
ui.agent_status(text: str, *, ...) -> None
```

Agent status pill: what the agent is doing right now and for how long.

| Option | Type | Description |
|---|---|---|
| `status` | `int` | One of `cui.TASK_PENDING`, `cui.TASK_RUNNING`, `cui.TASK_DONE`, `cui.TASK_FAILED` or `cui.TASK_SKIPPED`. |
| `seconds` | `float` | Elapsed time shown after the text, as 42s or 1m 05s; 0 hides it |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |

## <a id="composer-and-model-picker"></a>Composer and model picker

The message box of a chat, with attachments, send and stop, and a menu for choosing the model.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/composer-and-model-picker-dark.png"><img src="img/composer-and-model-picker-light.png" alt="Composer and model picker" width="560"></picture>

```python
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
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/composer-and-model-picker)

### <a id="model_picker"></a>`model_picker`

```python
ui.model_picker(
    id: str,
    models: Sequence[Model],
    selected: int,
    *,
    ...,
) -> tuple[bool, int]
```

Enter selects the highlighted model only while the menu is open and enabled.

Returns `(changed, selected)`.

Records: [`Model`](../reference/records.md#model)

| Option | Type | Description |
|---|---|---|
| `ghost` | `bool` | No border or fill on the button until hovered, for use inside another control |
| `placement` | `int` | One of `cui.PLACE_BOTTOM_START`, `cui.PLACE_BOTTOM`, `cui.PLACE_BOTTOM_END`, `cui.PLACE_TOP_START`, `cui.PLACE_TOP`, `cui.PLACE_TOP_END`, `cui.PLACE_RIGHT_START`, `cui.PLACE_LEFT_START`, `cui.PLACE_RIGHT` or `cui.PLACE_LEFT`. |

### <a id="chat_composer"></a>`chat_composer`

```python
ui.chat_composer(id: str, buf: TextBuffer, *, ...) -> int
```

A message field with its buttons. Returns `COMPOSER_*` flags.

Records: [`Model`](../reference/records.md#model)

| Option | Type | Description |
|---|---|---|
| `placeholder` | `str` | Muted text shown while the field is empty. |
| `busy` | `bool` | A reply is being generated: the send button becomes stop and Enter does not send |
| `attachments` | `Sequence[str]` | Names of the attached files, shown as chips above the text, each with an x |
| `removed` | `Ref[int]` | Set to the index of the attachment whose x was clicked (with `cui.COMPOSER_REMOVE`) |
| `models` | `Sequence[Model]` | Models for a picker beside the attach button; `None` for no picker |
| `model` | `Ref[int]` | Index of the chosen model, read and written |
| `max_lines` | `int` | Default 8 |
| `width` | `SizeLike` | Width: `cui.FILL`, `cui.FIT`, `cui.px(n)` or `cui.pct(n)`; unset uses the component's own. |
| `mic` | `bool` | A microphone button beside send, which returns `cui.COMPOSER_RECORD` |
| `recording` | `bool` | Shows the recorder instead of the text: set it on `cui.COMPOSER_RECORD`, clear it on cancel or send |
| `levels` | `Sequence[float]` | The microphone's levels while recording (0..1, newest last), drawn as a scrolling voice waveform |
| `record_seconds` | `float` | How long the take is so far, shown beside the recording dot |

## <a id="reasoning-and-tool-calls"></a>Reasoning and tool calls

A folding block for a model's reasoning, and a row for each tool it calls with its status.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/reasoning-and-tool-calls-dark.png"><img src="img/reasoning-and-tool-calls-light.png" alt="Reasoning and tool calls" width="520"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.reasoning("why", seconds=4) as thoughts:
            if thoughts:
                ui.secondary("The test fails only on Linux.")
        ui.tool_call(
            "read",
            "Read file",
            status=cui.TASK_DONE,
            detail="src/main.py",
            input='{"path": "src/main.py"}',
            output="print('hello')",
            seconds=0.2,
        )


cui.App("Reasoning and tool calls", 520, 160).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/reasoning-and-tool-calls)

### <a id="reasoning"></a>`reasoning`

```python
ui.reasoning(id: str, *, ...) -> ReasoningScope
```

Reasoning: a model's thinking. While thinking, the header shimmers and counts the seconds; afterwards it reads "Thought for 12s" and the body folds away. Click the header to open or close it. Put text inside.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `thinking` | `bool` | Still thinking: the header shimmers and the body opens; it folds when this turns false |
| `seconds` | `float` | Time spent, for the header: "Thinking for 12s", then "Thought for 12s" |
| `title` | `str` | Header text to show instead of the "Thinking" and "Thought for" lines |

### <a id="tool_call"></a>`tool_call`

```python
ui.tool_call(id: str, name: str, *, ...) -> None
```

One tool an agent called, with its status, input and output.

| Option | Type | Description |
|---|---|---|
| `status` | `int` | One of `cui.TASK_PENDING`, `cui.TASK_RUNNING`, `cui.TASK_DONE`, `cui.TASK_FAILED` or `cui.TASK_SKIPPED`. |
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `detail` | `str` | Muted text after the tool's name, e.g. the file or query it works on |
| `input` | `str` | What was sent to the tool; the row then opens to show it (as JSON when it parses) |
| `output` | `str` | What the tool returned, shown when open; labelled "Error" when the status is failed |
| `seconds` | `float` | How long the call took, shown at the end of the row unless it is pending; 0 hides it |

## <a id="sources-and-citations"></a>Sources and citations

Citations inside an answer and the list of sources they point to.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/sources-and-citations-dark.png"><img src="img/sources-and-citations-light.png" alt="Sources and citations" width="560"></picture>

```python
import cui

sources = [
    cui.Source(
        "Python 3.14", "https://docs.python.org/3/", "What is new in this release."
    ),
    cui.Source("Cython", "https://cython.org/", "C extensions for Python."),
]


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.row(gap=4):
            ui.text("Cython compiles to C")
            ui.citation(2, sources[1])
        opened = ui.source_list("sources", sources)
        if opened >= 0:
            cui.open_url(sources[opened].url or "")


cui.App("Sources and citations", 560, 140).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/sources-and-citations)

### <a id="source_list"></a>`source_list`

```python
ui.source_list(id: str, sources: Sequence[Source]) -> int
```

Cards of the sources used. Returns the index of the one clicked, or -1.

Records: [`Source`](../reference/records.md#source)

### <a id="citation"></a>`citation`

```python
ui.citation(number: int, source: Source) -> bool
```

A numbered reference in a text; hover shows the source. True when clicked.

Records: [`Source`](../reference/records.md#source)

## <a id="suggestions-response-actions-and-the-context-meter"></a>Suggestions, response actions and the context meter

Prompt suggestions to start from, the actions under a response, and a ring that shows how full the context is.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/suggestions-response-actions-and-the-context-meter-dark.png"><img src="img/suggestions-response-actions-and-the-context-meter-light.png" alt="Suggestions, response actions and the context meter" width="560"></picture>

```python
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
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/suggestions-response-actions-and-the-context-meter)

### <a id="context_meter"></a>`context_meter`

```python
ui.context_meter(id: str, used: float, limit: float, *, ...) -> None
```

Context meter: a small ring of how full the context is; hover for a breakdown. It turns amber past 80% and red past 95%.

Records: [`VizItem`](../reference/records.md#vizitem)

| Option | Type | Description |
|---|---|---|
| `parts` | `Sequence[VizItem]` | What fills the context (label, amount, color), for the breakdown on hover |
| `unit` | `str` | A unit shown after the value. |

### <a id="response_actions"></a>`response_actions`

```python
ui.response_actions(id: str, *, ...) -> int
```

Copy, retry and rate buttons under an answer. Returns `RESPONSE_*` flags.

| Option | Type | Description |
|---|---|---|
| `copy_text` | `str` | The text the copy button copies; `None` leaves the button out |
| `vote` | `Ref[int]` | 1 thumbs up, -1 thumbs down, 0 none: shown on the buttons and updated on a click |
| `no_regenerate` | `bool` | Hides the regenerate button |
| `no_share` | `bool` | Hides the share button |

### <a id="prompt_suggestions"></a>`prompt_suggestions`

```python
ui.prompt_suggestions(id: str, items: Sequence[PromptSuggestion], *, ...) -> int
```

Prompts to start from. Returns the index of the one clicked, or -1.

Records: [`PromptSuggestion`](../reference/records.md#promptsuggestion)

| Option | Type | Description |
|---|---|---|
| `columns` | `int` | Cards per row, default 2 |

## <a id="voice-note"></a>Voice note

A recorded message in a bubble, with play and pause, its waveform as the seek bar, the time and a speed chip.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/voice-note-dark.png"><img src="img/voice-note-light.png" alt="Voice note" width="460"></picture>

```python
import math

import cui

levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(80)]
note = cui.VoiceNote(levels, position=4, duration=18)


def build(ui: cui.Context) -> None:
    global note
    with ui.column(pad=20, gap=12):
        action, note = ui.voice_note("note", note)
        if action & cui.PLAYER_TOGGLE:
            ui.toast("Playing" if note.playing else "Paused")


cui.App("Voice note", 460, 120).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/voice-note)

### <a id="voice_note"></a>`voice_note`

```python
ui.voice_note(id: str, note: VoiceNote, *, ...) -> tuple[int, VoiceNote]
```

A recorded message in a bubble, with play and pause, its waveform as the seek bar, the time and a speed chip.

Returns `(changed, note)`.

Records: [`VoiceNote`](../reference/records.md#voicenote)

| Option | Type | Description |
|---|---|---|
| `mine` | `bool` | A message you sent: tinted with the accent and placed at the end of the row |
| `width` | `SizeLike` | Default 330 points, narrower in a narrower container |

## <a id="voice-recorder"></a>Voice recorder

The chat composer turned into a recorder: a recording dot, the time, your microphone level scrolling by, Cancel and Send.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/voice-recorder-dark.png"><img src="img/voice-recorder-light.png" alt="Voice recorder" width="560"></picture>

```python
import math

import cui

draft = cui.TextBuffer(4000)
levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(120)]
recording = True


def build(ui: cui.Context) -> None:
    global recording
    with ui.column(pad=20, gap=12):
        action = ui.chat_composer(
            "chat",
            draft,
            mic=True,
            recording=recording,
            levels=levels,
            record_seconds=6,
        )
        if action == cui.COMPOSER_RECORD:
            recording = True
        elif action in (cui.COMPOSER_VOICE, cui.COMPOSER_CANCEL):
            recording = False


cui.App("Voice recorder", 560, 160).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/voice-recorder)

## <a id="voice-session"></a>Voice session

A spoken conversation with an assistant: both voices on one scrolling timeline, what is happening, the live transcript, and Mute and End.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/voice-session-dark.png"><img src="img/voice-session-light.png" alt="Voice session" width="560"></picture>

```python
import math

import cui

levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(120)]
owners = [cui.VOICE_YOU if i < 60 else cui.VOICE_REPLY for i in range(120)]
muted = cui.Ref(False)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.voice_orb("orb", cui.VOICE_SPEAKING, 0.6, size=100)
        ui.voice_session(
            "call",
            cui.VOICE_SPEAKING,
            levels,
            owners=owners,
            transcript="The build finished ",
            upcoming="two minutes ago.",
            speaker=cui.VOICE_REPLY,
            muted=muted,
        )


cui.App("Voice session", 560, 380).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/voice-session)

### <a id="voice_orb"></a>`voice_orb`

```python
ui.voice_orb(id: str, state: int, level: float, *, ...) -> bool
```

Deprecated: use the voice session (`ui.voice_session`), the voice waveform (`ui.voice_wave`) or the composer's recorder instead. Kept so existing code builds; it gets no new features. Voice orb: a living shape for voice modes. level is the input or output loudness (0..1). Returns true when clicked.

| Option | Type | Description |
|---|---|---|
| `size` | `float` | Size in points; 0 uses the component's own. |
| `color` | `ColorLike` | A theme color such as `cui.COLOR_ACCENT`, or `cui.rgb(0x7747ff)`; unset uses the theme's. |

### <a id="voice_session"></a>`voice_session`

```python
ui.voice_session(id: str, state: int, levels: Sequence[float], *, ...) -> int
```

The panel of a spoken conversation. Returns `VOICE_SESSION_*` flags.

| Option | Type | Description |
|---|---|---|
| `owners` | `Sequence[int]` | One per level: `cui.VOICE_YOU` or `cui.VOICE_REPLY`; `None`: all yours |
| `label` | `str` | Text for the state instead of "Listening", "Thinking...", "Speaking", "Muted" or "Waiting" |
| `transcript` | `str` | The words of the current turn spoken so far, under the strip; `None` for none |
| `upcoming` | `str` | The rest of the turn, not spoken yet: dimmed after `transcript` |
| `speaker` | `int` | Whose turn the transcript is, named before it |
| `you` | `str` | Your name in the legend and the transcript, default "You" |
| `assistant` | `str` | The assistant's name, default "Assistant" |
| `muted` | `Ref[bool]` | The microphone is muted: the button reads Unmute; a click flips it. `None` leaves Mute out |
| `no_end` | `bool` | Leaves the End button out |
| `width` | `SizeLike` | Default fill |

## <a id="voice-waveform"></a>Voice waveform

A strip of fine dots that shows a voice, newest level at the right, or a whole clip with its played part.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/voice-waveform-dark.png"><img src="img/voice-waveform-light.png" alt="Voice waveform" width="480"></picture>

```python
import math

import cui

levels = [abs(math.sin(i / 3) * math.cos(i / 11)) for i in range(120)]
progress = cui.Ref(0.4)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        ui.voice_wave("wave", levels, clip=True, progress=progress)


cui.App("Voice waveform", 480, 110).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/voice-waveform)

### <a id="voice_wave"></a>`voice_wave`

```python
ui.voice_wave(id: str, levels: Sequence[float], *, ...) -> bool
```

A strip of dots that shows the level of a voice, or a clip with its played part.

| Option | Type | Description |
|---|---|---|
| `clip` | `bool` | The whole clip resampled to the width, instead of the newest levels scrolling in |
| `progress` | `Ref[float]` | A clip's played fraction (0..1): colors the played part, draws a playhead and seeks; implies `clip` |
| `owners` | `Sequence[int]` | One per level, `cui.VOICE_YOU` or `cui.VOICE_REPLY`, for two voices on one timeline; `None`: all `owner` |
| `owner` | `int` | Whose voice it is: you in the foreground color, the reply in the accent |
| `color` | `ColorLike` | Lit dots in this color instead of the owner's |
| `pitch` | `float` | Distance between dot centers in points, default 3.6; the strip is 14 pitches tall |
| `step` | `float` | How far an arrow key seeks, as a fraction of the clip, default 0.05 |
| `width` | `SizeLike` | Default fill |
