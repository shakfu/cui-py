"""Wrappers for pointer parameters the generator reads from tables, not names."""

from pathlib import Path
from typing import Any

import pytest

import cui

from .conftest import run


def test_palette_strip_takes_and_returns_two_arrays(ctx: cui.Context) -> None:
    out: list[Any] = []

    def build(ui: cui.Context) -> None:
        out[:] = [
            ui.palette_strip("p", [cui.rgb(0xFF0000), cui.rgb(0x00FF00)], [True, False])
        ]

    run(ctx, build)
    _, colors, locked = out[0]
    assert [c.r for c in colors] == [255, 0]
    assert locked == [True, False]
    with ctx.frame(), pytest.raises(ValueError, match="same length"):
        ctx.palette_strip("p", [cui.rgb(0)], [True, False])


def test_heatmap_checks_rows_times_cols(ctx: cui.Context) -> None:
    run(ctx, lambda ui: ui.heatmap("h", [0.0] * 6, 2, 3))
    with ctx.frame(), pytest.raises(ValueError, match="needs 6 items, got 5"):
        ctx.heatmap("h", [0.0] * 5, 2, 3)


def test_blame_reads_an_int_list(ctx: cui.Context) -> None:
    commits = [cui.BlameCommit(hash="abc1234", author="a", summary="s", time=0)]
    res = []
    run(ctx, lambda ui: res.append(ui.blame("b", ["x", "y"], [0, 0], commits)))
    assert res[0].clicked == -1
    with ctx.frame(), pytest.raises(ValueError, match="same length"):
        ctx.blame("b", ["x", "y"], [0], commits)


def test_tree_move_relinks_nodes() -> None:
    # 0 and 1 at the top level; move 1 before 0
    nodes = [cui.TreeNode(-1, -1, 1, 0), cui.TreeNode(-1, -1, -1, 0)]
    root, moved = cui.tree_move(nodes, 0, [1], 0, cui.TREE_DROP_BEFORE)
    assert root == 1
    assert moved[1].next_sibling == 0
    assert moved[0].next_sibling == -1


def _tree() -> list[cui.TreeNode]:
    # top level 0 -> 1 -> 2; node 1 has children 3 -> 4
    return [
        cui.TreeNode(-1, -1, 1, 0),
        cui.TreeNode(-1, 3, 2, 0),
        cui.TreeNode(-1, -1, -1, 0),
        cui.TreeNode(1, -1, 4, 0),
        cui.TreeNode(1, -1, -1, 0),
    ]


def _siblings(nodes: list[cui.TreeNode], head: int) -> list[int]:
    out = []
    while head >= 0:
        out.append(head)
        head = nodes[head].next_sibling
    return out


def test_tree_sort_sorts_every_sibling_list() -> None:
    root, nodes = cui.tree_sort(_tree(), 0, lambda a, b: b - a)
    assert _siblings(nodes, root) == [2, 1, 0]
    assert _siblings(nodes, nodes[1].first_child) == [4, 3]


def test_tree_sort_is_stable() -> None:
    root, nodes = cui.tree_sort(_tree(), 0, lambda a, b: 0)
    assert _siblings(nodes, root) == [0, 1, 2]
    assert _siblings(nodes, nodes[1].first_child) == [3, 4]


def test_tree_sort_raises_the_comparison_error() -> None:
    calls = []

    def cmp(a: int, b: int) -> int:
        calls.append((a, b))
        raise KeyError(a)

    with pytest.raises(KeyError):
        cui.tree_sort(_tree(), 0, cmp)
    assert len(calls) == 1
    with pytest.raises(TypeError, match="callable"):
        cui.tree_sort(_tree(), 0, None)  # type: ignore[arg-type]  # the error under test


def test_hex_view_takes_bytes_and_returns_the_selection(ctx: cui.Context) -> None:
    out: list[Any] = []

    def build(ui: cui.Context) -> None:
        out[:] = [ui.hex_view("x", b"\x00\x01\x02", (1, 1, 1))]

    run(ctx, build)
    _, sel = out[0]
    assert (sel.start, sel.length, sel.cursor) == (1, 1, 1)
    with ctx.frame(), pytest.raises(TypeError):
        ctx.hex_view("x", "text", (0, 0, 0))  # type: ignore[arg-type]  # the error under test


def test_otp_input_checks_the_buffer_holds_length_plus_one(ctx: cui.Context) -> None:
    run(ctx, lambda ui: ui.otp_input("o", cui.TextBuffer(7), 6))
    with ctx.frame(), pytest.raises(ValueError, match="capacity of 7 bytes, got 6"):
        ctx.otp_input("o", cui.TextBuffer(6), 6)


def test_markdown_apply_task_returns_the_new_text() -> None:
    text = "- [ ] Tag the release\n"
    r = cui.MarkdownResult(
        task_offset=text.index("[") + 1, task_line=1, task_checked=True
    )
    assert cui.markdown_apply_task(text, r) == (True, "- [x] Tag the release\n")
    assert cui.markdown_apply_task("no box", r) == (False, "no box")


# --- struct fields: fixed arrays, char arrays, nested records, sized by a parameter


def test_fixed_array_field_round_trips(ctx: cui.Context) -> None:
    out: list[Any] = []
    flag = cui.FeatureFlag(key="beta", on=[True, False], rollout=[50])

    def build(ui: cui.Context) -> None:
        out[:] = [ui.feature_flags("f", [flag], ["dev", "prod"])]

    run(ctx, build)
    _, flags = out[0]
    assert flags[0].key == "beta"
    assert flags[0].on == [True, False] + [False] * (cui.FLAG_ENVS - 2)
    assert flags[0].rollout[:2] == [50, 0]
    too_many = cui.FeatureFlag(key="x", on=[True] * (cui.FLAG_ENVS + 1))
    with (
        ctx.frame(),
        pytest.raises(ValueError, match=f"at most {cui.FLAG_ENVS} values"),
    ):
        ctx.feature_flags("f", [too_many], ["dev"])


def test_fixed_arrays_in_input_records(ctx: cui.Context) -> None:
    commits = [
        cui.Commit("a" * 7, "first", parent=[-1, -1]),
        cui.Commit("b" * 7, "second", parent=[0]),
    ]
    reqs = [cui.NetRequest("/", "GET", 200, "fetch", 1024, 0.0, [0.1] * 6)]
    run(ctx, lambda ui: (ui.commit_graph("g", commits), ui.waterfall("w", reqs)))
    with ctx.frame(), pytest.raises(ValueError, match="at most 2 values"):
        ctx.commit_graph("g", [cui.Commit("c", "m", parent=[0, 1, 2])])


def test_char_array_fields_check_their_size() -> None:
    url = cui.TextBuffer(256, "https://x.test/p")
    assert cui.url_set_params(
        url, [cui.KvPair("a", "1", True), cui.KvPair("b", "2", False)]
    )
    assert url.value == "https://x.test/p?a=1"
    with pytest.raises(ValueError, match="do not fit in a field of 63"):
        cui.url_set_params(url, [cui.KvPair("k" * 64, "1", True)])


def test_grown_records_with_char_arrays(ctx: cui.Context) -> None:
    out: list[Any] = []

    def build(ui: cui.Context) -> None:
        out[:] = [ui.kv_editor("kv", [cui.KvPair("Accept", "text/html", True)], 4)]

    run(ctx, build)
    _, pairs = out[0]
    assert pairs == [cui.KvPair("Accept", "text/html", True, False)]


def test_query_records_build_match_and_print(ctx: cui.Context) -> None:
    fields = [cui.QueryField("name", cui.QUERY_TEXT)]
    nodes = [
        cui.QueryNode(0, True, False, 0, 0, ""),
        cui.QueryNode(1, False, False, 0, 0, "ada"),
    ]
    assert cui.query_match(fields, nodes, ["ada"])
    assert not cui.query_match(fields, nodes, ["bob"])
    with pytest.raises(ValueError, match="needs 1 items, got 2"):
        cui.query_match(fields, nodes, ["ada", "x"])
    text = cui.TextBuffer(128)
    n = cui.query_text(fields, nodes, text)
    assert n == len(text.value.encode()) and "ada" in text.value
    out = []
    run(ctx, lambda ui: out.append(ui.query_builder("q", fields, nodes, 8)))
    assert out[-1][1] == nodes


def test_nested_record_array(ctx: cui.Context) -> None:
    eps = [
        cui.ApiEndpoint(
            "GET",
            "/users/{id}",
            "one user",
            "users",
            False,
            [cui.ApiParam("id", "path", "int", True)],
        ),
        cui.ApiEndpoint("GET", "/health"),
    ]
    out = []
    run(ctx, lambda ui: out.append(ui.api_explorer("a", eps)))
    assert out[0].selected == -1


def test_field_array_sized_by_a_parameter(ctx: cui.Context) -> None:
    run(ctx, lambda ui: ui.dot_chart("d", [cui.DotSeries([1.0, 2.0, 3.0], "a")], 3))
    with (
        ctx.frame(),
        pytest.raises(ValueError, match="DotSeries.values needs 3 items, got 2"),
    ):
        ctx.dot_chart("d", [cui.DotSeries([1.0, 2.0])], 3)
    with ctx.frame(), pytest.raises(ValueError, match="DotSeries.values is required"):
        ctx.dot_chart("d", [cui.DotSeries(name="a")], 3)
    # NULL counts as zeros here
    out = []
    series = [cui.HistogramSeries("a", [1.0, 2.0]), cui.HistogramSeries("b")]
    run(
        ctx,
        lambda ui: out.append(ui.time_histogram("t", 0.0, 60.0, 2, series, 0.0, 0.0)),
    )
    assert len(out[0]) == 3


# --- output arrays the caller sizes, borrowed pointers, output strings


def test_diff_compute_writes_up_to_cap_hunks() -> None:
    old, new = "a\nb\nc\nd\n", "a\nB\nc\nD\n"
    n, hunks, stats = cui.diff_compute(old, new, 0, 4)
    assert n == 2 and len(hunks) == 2
    assert (hunks[0].old_start, hunks[0].old_count) == (1, 1)
    assert (stats.added, stats.removed, stats.hunks) == (2, 2, 2)
    n, hunks, _ = cui.diff_compute(old, new, 0, 1)  # returns how many there are
    assert n == 2 and len(hunks) == 1
    assert cui.diff_compute(old, new, 0, 0)[:2] == (2, [])
    with pytest.raises(ValueError, match="cap must not be negative"):
        cui.diff_compute(old, new, 0, -1)


def test_diff_words_reads_counts_from_out_params() -> None:
    ok, old, new = cui.diff_words("hello world", "hello there", 8)
    assert ok
    assert old == [cui.DiffRange(6, 5)] and new == [cui.DiffRange(6, 5)]


def test_diff_view_rows_copies_from_first(ctx: cui.Context) -> None:
    out: list[Any] = []

    def build(ui: cui.Context) -> None:
        ui.diff_view("d", "a\nb\nc\n", "a\nB\nc\n")
        out[:] = [ui.diff_view_rows("d", 1, 8)]

    run(ctx, build, 2)
    total, rows = out[0]
    assert total > 1
    assert len(rows) == total - 1


def test_url_params_and_fs_list(tmp_path: Path) -> None:
    n, pairs = cui.url_params(
        "https://x.test/p?a=1&b=two", 1
    )  # returns the pairs written
    assert n == 1 and pairs == [cui.KvPair("a", "1", True, False)]
    (tmp_path / "f.txt").write_text("hi")
    (tmp_path / "sub").mkdir()
    (tmp_path / ".hidden").write_text("")
    n, entries = cui.fs_list(str(tmp_path), 10, False)
    assert n == 2
    assert sorted((e.name, e.dir, e.size) for e in entries) == [
        ("f.txt", False, 2),
        ("sub", True, 0),
    ]
    assert cui.fs_list(str(tmp_path / "missing"), 10, False) == (-1, [])


def test_regex_search_returns_the_match_and_the_error() -> None:
    r, m, err = cui.regex_search(r"(?<w>b+)", 0, "aabbbc", 0)
    assert (r, m.start, m.end, m.groups, err) == (1, 2, 5, 1, None)
    assert (
        m.group_name is not None
        and m.group_start is not None
        and m.group_end is not None
    )
    assert m.group_name[1] == "w" and (m.group_start[1], m.group_end[1]) == (2, 5)
    r, _, err = cui.regex_search("(", 0, "x", 0)
    assert r == -1 and err


def test_signature_points_copies_borrowed_arrays(ctx: cui.Context) -> None:
    out: list[Any] = []
    rect: list[cui.Rect] = []

    def build(ui: cui.Context) -> None:
        with ui.column(pad=20):
            ui.signature_pad("sig", width=200, height=100)
            rect[:] = [ui.last_rect()]
            out[:] = [ui.signature_points("sig")]

    run(ctx, build, 2)
    assert out[0] == (0, [], [])
    x, y = rect[0].x + 20, rect[0].y + 50
    ctx.input_mouse_move(x, y)
    run(ctx, build)
    ctx.input_mouse_button(cui.MOUSE_LEFT, True)
    run(ctx, build)
    for dx in (20, 40, 60):
        ctx.input_mouse_move(x + dx, y)
        run(ctx, build)
    ctx.input_mouse_button(cui.MOUSE_LEFT, False)
    run(ctx, build)
    n, points, ends = out[0]
    assert n >= 2 and len(points) == n
    assert ends == [n]  # one stroke, ending after the last point
    assert all(isinstance(pt, cui.Vec2) for pt in points)


# --- hand-written: the theme CUI lets you edit, the strings table it keeps


def test_theme_update_writes_only_the_given_fields(ctx: cui.Context) -> None:
    before = ctx.theme_get()
    assert (
        before.colors is not None
        and before.heading is not None
        and before.shadow_raised is not None
    )
    assert len(before.colors) == cui.TOKEN_COUNT
    assert len(before.heading) == 4 and len(before.shadow_raised) == 2
    ctx.theme_update({"radius_control": 3.0, "heading": [40.0]})
    after = ctx.theme_get()
    assert after.radius_control == 3.0
    assert after.heading == [40.0, *before.heading[1:]]
    assert after.radius_panel == before.radius_panel
    with pytest.raises(TypeError, match="has no field"):
        ctx.theme_update({"radius": 1.0})
    assert ctx.theme_get() == after  # a failed update changes nothing


def test_strings_outlive_the_frame(ctx: cui.Context) -> None:
    import datetime
    import gc

    months = [f"m{i}" for i in range(12)]
    assert ctx.get_strings() is None
    ctx.set_strings({"month": months, "today": "Hoy"})
    for _ in range(3):
        run(ctx, lambda ui: ui.month_calendar("cal", datetime.date(2026, 1, 1), []))
        gc.collect()
    s = ctx.get_strings()
    assert s is not None and s.month == months and s.today == "Hoy"
    assert s.weekday == [None] * 7
    ctx.set_strings(None)
    assert ctx.get_strings() is None


# --- arrays inside records that a component edits in place


def test_timeline_editor_round_trips_nested_arrays(ctx: cui.Context) -> None:
    keys = [cui.CurveKey(1.0, 0.5), cui.CurveKey(2.0, 0.25)]
    track = cui.TimelineTrack(
        "Opacity",
        keys=keys,
        key_capacity=8,
        key_selected=[True],
        clips=[cui.TimelineClip(0.0, 1.0, 0.0, "a")],
    )
    out = []
    run(ctx, lambda ui: out.append(ui.timeline_editor("t", [track], 0.0)))
    _, tracks, time = out[0]
    t = tracks[0]
    assert t.keys is not None and t.clips is not None
    assert [(k.x, k.y) for k in t.keys] == [(1.0, 0.5), (2.0, 0.25)]
    assert t.key_capacity == 8
    assert t.key_selected == [True, False]
    assert t.clips[0].name == "a"
    assert time == 0.0
    with (
        ctx.frame(),
        pytest.raises(ValueError, match="more items than keys has room for"),
    ):
        ctx.timeline_editor(
            "t", [cui.TimelineTrack("x", keys=keys, key_selected=[True] * 3)], 0.0
        )


def test_timeline_editor_adds_a_key_within_capacity(ctx: cui.Context) -> None:
    state = {"tracks": [cui.TimelineTrack("Opacity", key_capacity=4, key_selected=[])]}
    rect: list[cui.Rect] = []

    def build(ui: cui.Context) -> None:
        with ui.column(pad=20):
            _, state["tracks"], _ = ui.timeline_editor(
                "t", state["tracks"], 0.0, width=600, height=200
            )
            rect[:] = [ui.last_rect()]

    run(ctx, build, 2)
    # a double click in the track's lane, right of the track list
    x, y = rect[0].x + rect[0].w * 0.6, rect[0].y + 40
    ctx.input_mouse_move(x, y)
    run(ctx, build)
    for _ in range(2):
        ctx.input_mouse_button(cui.MOUSE_LEFT, True)
        run(ctx, build)
        ctx.input_mouse_button(cui.MOUSE_LEFT, False)
        run(ctx, build)
    t = state["tracks"][0]
    assert t.keys is not None and t.key_selected is not None
    assert len(t.keys) == 1
    assert t.key_capacity == 4 and len(t.key_selected) == 1
