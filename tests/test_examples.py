"""The examples, built headless for a few frames."""

import importlib.util
import sys
import time
from pathlib import Path
from types import ModuleType

import pytest

import cui

from .conftest import center, click, key, run

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        f"example_{name}", EXAMPLES / f"{name}.py"
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_hello(ctx: cui.Context) -> None:
    app = load("hello").Hello()
    run(ctx, app.build, 3)


def test_dashboard(ctx: cui.Context) -> None:
    d = load("dashboard").Dashboard()
    run(ctx, d.build, 3)
    d.tab = 1
    run(ctx, d.build, 3)
    d.dark = True
    run(ctx, d.build, 2)


def test_todo_add_and_save(ctx: cui.Context, tmp_path: Path) -> None:
    mod = load("todo")
    todo = mod.Todo(tmp_path / "todo.txt")
    rect: list[cui.Rect] = []

    def build(ui: cui.Context) -> None:
        todo.build(ui)
        rect[:] = [ui.get_rect(ui.make_id("new-task"))]

    run(ctx, build, 2)
    click(ctx, build, *center(rect[0]))
    ctx.input_text("Buy milk")
    run(ctx, build)
    key(ctx, build, cui.KEY_ENTER)
    assert [t.title for t in todo.tasks] == ["Buy milk"]
    assert (tmp_path / "todo.txt").read_text() == "- Buy milk\n"
    again = mod.Todo(tmp_path / "todo.txt")
    again.load()
    assert again.tasks == todo.tasks


def test_showcase_pages(ctx: cui.Context) -> None:
    mod = load("showcase")
    app = mod.Showcase()
    for page in range(len(mod.PAGES)):
        app.page = page
        run(ctx, app.build, 3)
    app.dialog_open = True
    app.page = 0
    run(ctx, app.build, 3)


def test_showcase_console_commands(ctx: cui.Context) -> None:
    app = load("showcase").Showcase()
    app.page = 4
    before = len(app.log)
    for line in ["help", "echo hi", "log from terminal", "colors", "date", "bogus"]:
        app.run_command(line)
    assert app.log[-1].text == "from terminal"
    assert len(app.log) == before + 1
    app.run_command("worker")
    assert app.worker_on
    run(ctx, app.build, 3)
    app.run_command("worker")
    assert not app.worker_on
    app.run_command("clear")
    assert len(app.term) == 1


def test_notepad_file_roundtrip(tmp_path: Path) -> None:
    pad = load("notepad").Notepad()
    f = tmp_path / "a.txt"
    f.write_text("one\ntwo\n")
    pad.open(f)
    assert not pad.dirty
    pad.buf.value += "three\n"
    assert pad.dirty and pad.title.startswith("* a.txt")
    pad.save()
    assert f.read_text() == "one\ntwo\nthree\n"
    assert not pad.dirty


def test_notepad_menus_and_shortcuts(ctx: cui.Context) -> None:
    pad = load("notepad").Notepad()
    run(ctx, pad.build, 2)
    for mnemonic in (cui.KEY_F, cui.KEY_E, cui.KEY_V, cui.KEY_H):
        key(ctx, pad.build, mnemonic, cui.MOD_ALT)  # opens the menu
        run(ctx, pad.build, 2)
        key(ctx, pad.build, cui.KEY_ESCAPE)

    # Alt+V highlights View's first item, Line numbers; Down moves to Status bar
    key(ctx, pad.build, cui.KEY_V, cui.MOD_ALT)
    key(ctx, pad.build, cui.KEY_ENTER)
    assert not pad.line_numbers
    key(ctx, pad.build, cui.KEY_V, cui.MOD_ALT)
    key(ctx, pad.build, cui.KEY_DOWN)
    key(ctx, pad.build, cui.KEY_ENTER)
    assert not pad.status_bar

    key(ctx, pad.build, cui.KEY_EQUAL, cui.MOD_PRIMARY)
    assert pad.size == 4
    key(ctx, pad.build, cui.KEY_0, cui.MOD_PRIMARY)
    assert pad.size == 3

    # New with unsaved text asks first
    pad.buf.value = "draft"
    key(ctx, pad.build, cui.KEY_N, cui.MOD_PRIMARY)
    assert pad.pending is not None and pad.buf.value == "draft"
    run(ctx, pad.build, 2)
    pad.pending()
    assert pad.buf.value == "" and not pad.dirty


def test_tictactoe_computer_never_loses() -> None:
    mod = load("tictactoe")
    for first in (False, True):
        games = [mod.Game(computer_first=first)]
        games[0].new_game()
        finished = 0
        while games:  # every line of play open to the human
            g = games.pop()
            if g.over:
                assert g.score[g.computer] + g.score["draw"] == 1
                finished += 1
                continue
            for i in range(9):
                if g.can_play(i):
                    nxt = mod.Game(board=g.board, history=list(g.history), computer_first=first)  # fmt: skip
                    nxt.play(i)
                    games.append(nxt)
        assert finished > 0


def test_tictactoe_two_players_undo_and_score() -> None:
    g = load("tictactoe").Game(vs_computer=False)
    for i in (0, 3, 1, 4):
        g.play(i)
    g.undo()
    assert g.board == "XX.O....." and g.turn == "O"
    g.play(4)
    g.play(2)
    assert g.status == "X wins" and g.score["X"] == 1 and not g.can_undo


def test_tictactoe_undo_against_computer() -> None:
    g = load("tictactoe").Game()
    g.play(4)
    assert len(g.history) == 2 and g.can_undo
    g.undo()
    assert g.board == "........." and not g.can_undo


def test_tictactoe_action_table(ctx: cui.Context) -> None:
    mod = load("tictactoe")
    shortcuts = [a.shortcut for a in mod.ACTIONS if a.shortcut]
    assert len(shortcuts) == len(set(shortcuts))
    g = mod.Game()
    run(ctx, g.build, 2)

    key(ctx, g.build, cui.KEY_5)  # shortcut-only row
    assert g.board[4] == "X" and len(g.history) == 2
    key(ctx, g.build, cui.KEY_Z, cui.MOD_PRIMARY)
    assert g.history == []

    # Alt+P opens Players with its first item, Two players, highlighted
    key(ctx, g.build, cui.KEY_P, cui.MOD_ALT)
    key(ctx, g.build, cui.KEY_ENTER)
    assert not g.vs_computer

    rect: list[cui.Rect] = []

    def build(ui: cui.Context) -> None:
        g.build(ui)
        rect[:] = [ui.get_rect(ui.make_id("board"))]

    run(ctx, build, 2)
    x0, y0, cell = mod.board_geometry(rect[0].w, rect[0].h)
    click(ctx, build, rect[0].x + x0 + 2.5 * cell, rect[0].y + y0 + 0.5 * cell)
    assert g.board[2] == "X"


def test_mindmap_edits_and_roundtrip(ctx: cui.Context) -> None:
    mod = load("mindmap")
    mind = mod.MindMap()
    mind.sample()
    run(ctx, mind.build, 3)
    again = mod.MindMap()
    again.loads(mind.dumps())
    assert again.dumps() == mind.dumps()
    assert (len(again.notes), len(again.lines)) == (5, 4)

    # a double click on the empty canvas adds a note there; Delete removes it
    x, y = 380, 420
    click(ctx, mind.build, x, y)
    click(ctx, mind.build, x, y)
    run(ctx, mind.build, 2)
    assert len(mind.notes) == 6
    r = list(mind.notes.values())[-1].rect
    assert center(r) == pytest.approx((x, y), abs=10)  # snaps to 10
    click(ctx, mind.build, r.x + 5, r.y + 5)
    key(ctx, mind.build, cui.KEY_DELETE)
    run(ctx, mind.build, 2)
    assert len(mind.notes) == 5

    mind.remove_note(next(iter(mind.notes)))  # the root takes its lines along
    assert not mind.lines
    run(ctx, mind.build, 2)


def test_dupes_finds_folds_and_reveals(ctx: cui.Context, tmp_path: Path) -> None:
    mod = load("dupes")
    (tmp_path / "sub").mkdir()
    for i in range(30):
        (tmp_path / f"{i}.txt").write_text(f"{i:03}" * (i + 1))
        (tmp_path / "sub" / f"{i}.txt").write_text(f"{i:03}" * (i + 1))
    (tmp_path / "same-size").write_text("abc")  # as long as 0.txt
    (tmp_path / "empty").write_text("")
    wakes = []
    scan = mod.Scan(tmp_path, lambda: wakes.append(1))
    scan.start()
    scan.thread.join(10)
    assert scan.done and scan.hashed == scan.total == 61
    assert len(wakes) == 62

    d = mod.Dupes(scan)
    run(ctx, d.build, 2)
    groups = d.groups()
    assert len(groups) == 30 and all(len(g.files) == 2 for _, g in groups)
    assert groups[0][1].wasted == 90  # the largest comes first

    for _, g in groups:
        g.open = False
    d.next(groups)
    d.next(groups)
    assert d.current == groups[1][0]
    assert [g.open for _, g in groups] == [True, True] + [False] * 28
    run(ctx, d.build, 3)
    assert d.reveal == 0


def test_notepad_asks_before_the_window_closes(ctx: cui.Context) -> None:
    class FakeApp:
        requested = True
        quits = 0

        def close_requested(self) -> bool:
            was, self.requested = self.requested, False
            return was

        def quit(self) -> None:
            self.quits += 1

        def set_title(self, title: str) -> None: ...

    app = FakeApp()
    pad = load("notepad").Notepad(app)
    pad.buf.value = "draft"
    run(ctx, pad.build, 2)
    assert pad.pending is not None and app.quits == 0
    pad.pending()
    assert app.quits == 1


def ide_project(root: Path) -> Path:
    (root / "pkg").mkdir()
    (root / "pkg" / "a.txt").write_text("alpha\n")
    (root / "hello.py").write_text("print('ran', 6 * 7)\n")
    (root / ".hidden").write_text("")
    return root


def test_ide_tree_tabs_and_save(ctx: cui.Context, tmp_path: Path) -> None:
    root = ide_project(tmp_path)
    ide = load("ide").Ide(root, shell=["/bin/sh"])
    try:
        assert [p.name for p, _ in ide.listing(ide.root)] == ["pkg", "hello.py"]
        bar: list[cui.Rect] = []

        def build(ui: cui.Context) -> None:
            ide.build(ui)
            bar[:] = [ui.get_rect(ui.make_id("menubar"))]

        run(ctx, build, 3)
        # rows are pkg, then hello.py: click the second, about 28 pt down
        m = bar[0]
        click(ctx, build, m.x + 60, m.y + m.h + 8 + 28 + 14)
        assert [t.path.name for t in ide.tabs] == ["hello.py"]

        ide.open_file(ide.root / "pkg" / "a.txt")
        ide.open_file(ide.root / "hello.py")  # already open: selects it
        assert len(ide.tabs) == 2 and ide.current == 0

        ide.tab.buf.value = "print('changed')\n"
        run(ctx, build, 2)
        key(ctx, build, cui.KEY_S, cui.MOD_PRIMARY)
        assert (root / "hello.py").read_text() == "print('changed')\n"

        ide.tab.buf.value += "# more\n"
        ide.close_tab(0)  # dirty: asks first
        assert ide.confirm is not None and len(ide.tabs) == 2
        ide.confirm[1]()
        assert [t.path.name for t in ide.tabs] == ["a.txt"] and ide.current == 0
    finally:
        ide.close()


@pytest.mark.skipif(not cui.PTY_AVAILABLE, reason="built without CUI_PY_PTY")
def test_ide_runs_file_in_terminal(ctx: cui.Context, tmp_path: Path) -> None:
    ide = load("ide").Ide(ide_project(tmp_path), shell=["/bin/sh"])
    try:
        run(ctx, ide.build, 3)
        terminal = ctx.focused_id()  # a new terminal view takes focus
        ide.open_file(ide.root / "hello.py")  # as File > Open does
        run(ctx, ide.build)
        # On Linux the focused terminal would take Ctrl+R for the shell.
        assert ctx.focused_id() != terminal
        assert ide.can_run
        key(ctx, ide.build, cui.KEY_R, cui.MOD_PRIMARY)
        for _ in range(500):
            run(ctx, ide.build)
            if "ran 42" in ide.pty.screen():
                break
            time.sleep(0.01)
        assert "ran 42" in ide.pty.screen()
    finally:
        ide.close()


@pytest.mark.skipif(not cui.PTY_AVAILABLE, reason="built without CUI_PY_PTY")
def test_term(ctx: cui.Context) -> None:
    mod = load("term")
    mod.load_fonts(ctx)
    term = mod.Term(["/bin/sh", "-c", "echo from term"])
    with term.pty:
        for _ in range(500):
            run(ctx, term.build)
            if term.pty.exited:
                break
            time.sleep(0.01)
        assert term.pty.screen() == "from term"
