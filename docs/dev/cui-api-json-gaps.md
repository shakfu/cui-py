# What `cui-api.json` does not tell a binding

Context: [yappologistic/CUI#139](https://github.com/yappologistic/CUI/issues/139).
Upstream `tools/export_api.py` writes the public API as JSON (schema version 1).
The upstream owner names cui-py (#61) as a reader of its `functions` map.

The export gives each parameter a name and a raw C type. It does not give pointer
semantics: direction (in, out, inout), array or single value, and the length
parameter. `tools/gen_bindings.py` records these facts in hand-written tables.

## Example: `cui_multi_select_ex`

Vendored CUI v1.5.0, `include/cui/cui.h:2963`:

```c
CUI_API bool cui_multi_select_ex(cui_ctx *ui, const char *id,
    const char *const *items, int count, bool *selected,
    const cui_multi_select_opts *opts);
```

Its entry in `functions`, from `export_api.py` at upstream `0b8113f`
(2026-12-03, `cui_version` 1.5.0, `schema_version` 1). `doc` and other keys omitted:

```json
"cui_multi_select_ex": {
  "returns": "bool",
  "params": [
    {"name": "ui",       "type": "cui_ctx *"},
    {"name": "id",       "type": "const char *"},
    {"name": "items",    "type": "const char *const *"},
    {"name": "count",    "type": "int"},
    {"name": "selected", "type": "bool *"},
    {"name": "opts",     "type": "const cui_multi_select_opts *"}
  ]
}
```

A parameter has only `name` and `type`. Two `doc` strings hint at arrays, in prose:

- The function's `doc`: "selected[i] is true for chosen items."
- The `icons` field of `cui_multi_select_opts`: "One icon per item, in the same
  order as the items." This is a fixed sentence `web/tools/gen_catalog.py` gives
  every `icons` field of that type. It does not name `count`.

Facts the binding needs that the JSON does not state in a form a generator can read:

| Fact | Recorded in `tools/gen_bindings.py` |
|-|-|
| `items` is an array of `count` strings | `COUNT_RE` name heuristic |
| `selected` is an array of `count` bools | `INOUT_ARRAYS[("cui_multi_select_ex", "selected")]` |
| `selected` is read and written | same entry; inout is the default |
| `opts.icons` has `count` entries, a parameter outside the struct | `("cui_multi_select_ex", "icons"): "len:count"` |

`bool *selected` can be read three ways:

- **Single out-value:** the binding returns one bool and drops the caller's input.
- **Single inout value:** the binding takes a `cui.Ref`, and C writes past it.
- **Inout array of length `count`:** correct.

Only the third reading gives the generated signature in `src/cui/_core.pyi`:

```python
def multi_select(self, id: str, items: Sequence[str], selected: Sequence[bool],
                 *, icons: Sequence[str] | None = None, ...) -> tuple[bool, list[bool]]
```

## Contrast: an out-only pointer

`include/cui/cui.h:1193`:

```c
cui_texture cui_image_load(cui_ctx *ui, const char *path, int *w, int *h);
```

`int *w` has the same JSON shape as `bool *selected`. Only `OUT_ONLY` says that
`w` and `h` are written and never read. That makes them return values:
`image_load(path) -> tuple[int, int, int]`.

## How much the tables decide

Pointer sites in vendored v1.5.0: 398 parameters and options fields, excluding
`const char *` and the options pointer. Measured by running the planner of
`tools/gen_bindings.py` in memory, after every function was wrapped or excluded:

| Decided by | Sites | |
|-|-|-|
| A table entry | about 106 | 27% |
| A planner rule: defaults, `COUNT_RE`, the `buf` / `cap` pattern | about 240 | 60% |
| Nothing: hand-written, excluded, or an options field without a keyword | 52 | 13% |

The tables hold 112 entries in 17 tables. Fields of structs passed in arrays
(`FIELD_ARRAYS`, `MUT_FIELDS`) are not in these counts.

## Failures from facts the header states only in prose

- **`cui_voice_resample`:** `float *out` holds `columns` floats. `COUNT_RE` does not
  match `columns`, so the planner took `out` for one inout float. The wrapper
  passed one stack `float`, and C wrote `columns` floats into it.
- **`cui_set_strings`:** CUI keeps the table pointer and reads it every frame.
  The generator wrapped it with storage freed at the end of the frame. Caught in
  review, not by a test; the function is now hand-written. The JSON cannot warn a
  binding: the rule is in the comment above `cui_strings`, and
  `functions.cui_set_strings.doc` is empty.

## What would close the gap

The facts a binding needed, by the table that records them now:

| Fact | Table |
|-|-|
| Direction: written only, or read and written | `OUT_ONLY`, default rules |
| Length of an array, as an expression over parameters | `INOUT_ARRAYS`, `PARAM_ARRAYS`, `OPT_ARRAYS`, `BUF_MIN` |
| Capacity of an output array, apart from the count written | `OUT_ARRAYS` |
| Where that count comes from: the result, an out-parameter, an expression | `OUT_ARRAYS` |
| A struct field sized by a parameter of the function it is passed to | `FIELD_ARRAYS` |
| Count and capacity of an array field a component edits | `MUT_FIELDS`, `PARALLEL_FIELDS` |
| May be NULL | `FIELD_ARRAYS` flag, `NULL_PARAMS` |
| `const T **` set to memory CUI owns, and its length | `BORROWED` |
| CUI keeps the pointer after the call | none: `MANUAL` |

Fixed-size arrays need nothing: the export gives their type, `"int[2]"`.

The exporter cannot infer these from C types. Upstream would first have to state
them in `cui.h`. Wrong length, capacity or retention corrupts memory; a wrong
direction only gives a worse Python signature.
