# Navigation

## <a id="breadcrumb-pagination-and-stepper"></a>Breadcrumb, pagination and stepper

Three ways to show position: the path to a page, the page of a list, and the step of a process.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/breadcrumb-pagination-and-stepper-dark.png"><img src="img/breadcrumb-pagination-and-stepper-light.png" alt="Breadcrumb, pagination and stepper" width="520"></picture>

```python
import cui

page = 3


def build(ui: cui.Context) -> None:
    global page
    with ui.column(pad=20, gap=12):
        ui.breadcrumb(["Home", "Projects", "cui-py"])
        _, page = ui.pagination("pages", page, 12)
        ui.stepper(["Cart", "Address", "Payment"], 1)


cui.App("Breadcrumb, pagination and stepper", 520, 190).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/breadcrumb-pagination-and-stepper)

### <a id="breadcrumb"></a>`breadcrumb`

```python
ui.breadcrumb(items: Sequence[str]) -> int
```

Ancestor links, which show keyboard focus. Returns the clicked index or -1.

### <a id="pagination"></a>`pagination`

```python
ui.pagination(id: str, page: int, page_count: int) -> tuple[bool, int]
```

Page buttons, which show keyboard focus; page is 0 based. The compact layout is chosen from the parent's inner width.

Returns `(changed, page)`.

### <a id="stepper"></a>`stepper`

```python
ui.stepper(steps: Sequence[str], current: int) -> None
```

Process steps; labels collapse to fit the width of their own row.

## <a id="docking"></a>Docking

Panels the user arranges by dragging: split, tabbed and resized, with a layout you can save and load.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/docking-dark.png"><img src="img/docking-light.png" alt="Docking" width="720"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.dockspace("main", layout="dock1 h0.3([Files],[Editor])"):
        with ui.dock_panel("Files", True, icon=cui.ICON_FOLDER) as files:
            if files:
                ui.list_item("main.py", icon=cui.ICON_FILE)
        with ui.dock_panel("Editor", True, dirty=True) as editor:
            if editor:
                ui.text("Drag a tab to move its panel.")


cui.App("Docking", 720, 420).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/docking)

### <a id="dock_panel"></a>`dock_panel`

```python
ui.dock_panel(title: str, open: bool, *, ...) -> DockPanelScope
```

Returns true while the panel's content should be built; then call cui\_dock\_panel\_end.

Use it in a `with` statement. The scope is false when there is nothing to build. Its attributes: `open: bool`.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `dirty` | `bool` | Unsaved changes: the panel's tab shows a dot in place of its x |

### <a id="dockspace"></a>`dockspace`

```python
ui.dockspace(id: str, *, ...) -> DockspaceScope
```

Dockspace: an IDE style workspace that lays out your panels in a tree of resizable splits whose leaves hold one or more panels as document tabs. Submit every panel each frame between `ui.dockspace` and cui\_dockspace\_end; the dockspace decides where it goes, and a panel's content is built only while its tab is the one showing.

Drag a divider to resize. Drag a tab out of its strip to re-dock it: drop targets appear over the leaf under the pointer (the middle stacks it as a tab, the four sides split the leaf) and along the dockspace's outer edges, with a tinted preview of where it will land; Esc cancels. A leaf that loses its last panel collapses into its neighbour. The x on a tab writes open = false; set it back to true (from a View menu) and the panel returns to its last place, or as a tab in the largest leaf. Pass None for a panel that cannot be closed. Panels are identified by title ("Log (3)###log" keeps the identity while the label changes), unique within a dockspace and at most 63 bytes; a dockspace holds up to 48 panels. The id is global (it ignores cui\_push\_id), so `ui.dock_save` and `ui.dock_load` can be called from anywhere. Dockspaces lay out from the previous frame's size, so a panel that appears or reopens shows from the next frame (one is requested). After `ui.dock_panel`, `ui.last_rect` gives the panel's tab.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `layout` | `str` | First run layout, in the `ui.dock_save` format |
| `width` | `SizeLike` | Default fill |
| `height` | `SizeLike` | Default fill |
| `min_panel_width` | `float` | Default 120; splits stop here (and share what there is when too narrow) |
| `min_panel_height` | `float` | Default 96 |
| `shortcuts` | `bool` | Ctrl+Tab, Ctrl+Shift+Tab and Ctrl+W act on the focused leaf |

### <a id="dock_save"></a>`dock_save`

```python
ui.dock_save(id: str, buf: TextBuffer) -> int
```

Saved layout: one line, e.g. dock1 h0.22(\[\*Scene tree,Assets\],v0.7(\[\*Viewport\],\[\*Log,-Console\])) h splits side by side and v stacks, the number is the first child's share, \[..\] is a leaf's tabs in order, \* the selected tab, - a closed panel; a backslash escapes , \[ \] ( ) and itself in names. `ui.dock_save` returns the full length (as snprintf does) and writes what fits, or 0 when there is no layout. `ui.dock_load` replaces the layout (and sets each panel's open from it on its next frame); names it does not know yet are kept for when they appear. Malformed text returns false and changes nothing.

### <a id="dock_load"></a>`dock_load`

```python
ui.dock_load(id: str, text: str) -> bool
```

Restores a layout that `dock_save` returned. False if the text is not one.

## <a id="document-tabs"></a>Document tabs

Closable tabs for open documents that can be dragged into a new order, as in an editor.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/document-tabs-dark.png"><img src="img/document-tabs-light.png" alt="Document tabs" width="520"></picture>

```python
import cui

tabs = [
    cui.DocTab("main.py", cui.ICON_FILE),
    cui.DocTab("notes.md", cui.ICON_FILE, dirty=True),
]
current = 0


def build(ui: cui.Context) -> None:
    global current
    with ui.column(pad=20, gap=12):
        result, current = ui.doc_tabs("tabs", tabs, current)
        if result.close >= 0:
            del tabs[result.close]


cui.App("Document tabs", 520, 100).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/document-tabs)

### <a id="doc_tabs"></a>`doc_tabs`

```python
ui.doc_tabs(
    id: str,
    tabs: Sequence[DocTab],
    selected: int,
    *,
    ...,
) -> tuple[DocTabsResult, int]
```

Closable tabs for open documents that can be dragged into a new order, as in an editor.

Returns `(changed, selected)`.

Records: [`DocTab`](../reference/records.md#doctab), [`DocTabsResult`](../reference/records.md#doctabsresult)

| Option | Type | Description |
|---|---|---|
| `shortcuts` | `bool` | Ctrl+Tab, Ctrl+Shift+Tab, Ctrl+PageUp/Down and Ctrl+W (Cmd+W on macOS) work from anywhere in the window |
| `no_close` | `bool` | Tabs have no x and cannot be closed (middle click, Delete and Ctrl+W do nothing) |
| `no_reorder` | `bool` | Tabs cannot be dragged or moved with Shift+Left/Right |

## <a id="menu-bar"></a>Menu bar

The File, Edit, View row of a desktop app, with a menu under each title.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/menu-bar-dark.png"><img src="img/menu-bar-light.png" alt="Menu bar" width="420"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    with ui.menu_bar("menus"):
        with ui.menu_bar_menu("File") as file:
            if file:
                if ui.menu_item("Open...", shortcut="Ctrl O"):
                    ui.toast("Open")
                ui.menu_separator()
                ui.menu_item("Quit")
        with ui.menu_bar_menu("Edit") as edit:
            if edit:
                ui.menu_item("Undo", shortcut="Ctrl Z")


cui.App("Menu bar", 420, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/menu-bar)

### <a id="menu_bar"></a>`menu_bar`

```python
ui.menu_bar(id: str, *, ...) -> MenuBarScope
```

Menu bar: File / Edit / View along the top of a window. Each menu holds the usual menu items (`ui.menu_item`, `ui.menu_separator`, `ui.menu_label`). Once a menu is open, hovering another one switches to it. Alt (on its own) or F10 focuses the bar; arrows move between menus and items, Enter chooses, Esc steps back. Alt + a menu's mnemonic letter opens it (the first letter of its label unless `mnemonic` says otherwise).

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `no_border` | `bool` | Draws no border. |

### <a id="menu_bar_menu"></a>`menu_bar_menu`

```python
ui.menu_bar_menu(label: str, *, ...) -> MenuBarMenuScope
```

One menu of the bar. Returns true while its items should be built; call cui\_menu\_bar\_menu\_end only then.

Use it in a `with` statement. The scope is false when there is nothing to build.

| Option | Type | Description |
|---|---|---|
| `mnemonic` | `str` | Letter that opens the menu with Alt; 0 uses the first letter or digit of the label |
| `width` | `float` | Width in points; 0 uses the component's own. |
| `disabled` | `bool` | Greyed out, and takes no input. |

## <a id="sidebar-navigation"></a>Sidebar navigation

The items and section titles of an app's sidebar, with one highlight that follows the selection.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/sidebar-navigation-dark.png"><img src="img/sidebar-navigation-light.png" alt="Sidebar navigation" width="260"></picture>

```python
import cui

pages = [
    ("Inbox", cui.ICON_INBOX),
    ("Sent", cui.ICON_SEND),
    ("Archive", cui.ICON_ARCHIVE),
]
page = "Inbox"


def build(ui: cui.Context) -> None:
    global page
    with ui.column(pad=20, gap=12):
        ui.nav_section("Mail")
        for name, icon in pages:
            if ui.nav_item(name, icon=icon, selected=name == page):
                page = name


cui.App("Sidebar navigation", 260, 230).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/sidebar-navigation)

### <a id="nav_item"></a>`nav_item`

```python
ui.nav_item(label: str, *, ...) -> bool
```

Sidebar navigation item with a gliding selection highlight shared by all items in the same group.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `badge` | `str` | Small text at the right edge of the item, e.g. a count |
| `selected` | `bool` | The current page: medium weight text, and the group's highlight glides to it |
| `group` | `str` | Items with the same group name share one highlight; `None` puts them in one common group |

### <a id="nav_section"></a>`nav_section`

```python
ui.nav_section(title: str) -> None
```

A heading between sidebar items.

## <a id="status-bar"></a>Status bar

The thin bar at the bottom of a window for state, counts and background progress.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/status-bar-dark.png"><img src="img/status-bar-light.png" alt="Status bar" width="560"></picture>

```python
import cui


def build(ui: cui.Context) -> None:
    ui.spacer()
    with ui.status_bar("status"):
        ui.status_bar_text("Ready", icon=cui.ICON_CHECK, tone=cui.TONE_SUCCESS)
        ui.status_bar_progress(0.6, label="Indexing")
        ui.status_bar_spacer()
        if ui.status_bar_item("Python 3.14"):
            ui.toast("Choose an interpreter")


cui.App("Status bar", 560, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/status-bar)

### <a id="status_bar"></a>`status_bar`

```python
ui.status_bar(id: str, *, ...) -> StatusBarScope
```

Status bar: a thin bar along the bottom of a window, with a hairline on top and no fill of its own (put it in a box with the background you want). Items go left to right; `ui.status_bar_spacer` sends the rest to the right edge.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `no_border` | `bool` | Draws no border. |

### <a id="status_bar_spacer"></a>`status_bar_spacer`

```python
ui.status_bar_spacer() -> None
```

Pushes the items that follow to the right.

### <a id="status_bar_text"></a>`status_bar_text`

```python
ui.status_bar_text(text: str, *, ...) -> None
```

A message; `tone` colors its icon.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `tooltip` | `str` | Text shown when the pointer rests on it. |
| `disabled` | `bool` | Greyed out, and takes no input. |

### <a id="status_bar_item"></a>`status_bar_item`

```python
ui.status_bar_item(label: str, *, ...) -> bool
```

A small clickable item ("Ln 12, Col 4", "UTF-8"). Returns true when clicked.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | An icon: a `cui.ICON_*` constant, or a string from another icon font. |
| `tone` | `int` | One of `cui.TONE_NEUTRAL`, `cui.TONE_INFO`, `cui.TONE_SUCCESS`, `cui.TONE_WARNING`, `cui.TONE_DANGER`, `cui.TONE_VIOLET`, `cui.TONE_TEAL`, `cui.TONE_ROSE` or `cui.TONE_ACCENT`. |
| `tooltip` | `str` | Text shown when the pointer rests on it. |
| `disabled` | `bool` | Greyed out, and takes no input. |

### <a id="status_bar_progress"></a>`status_bar_progress`

```python
ui.status_bar_progress(value: float, *, ...) -> None
```

A small progress bar with an optional label. value is 0..1.

| Option | Type | Description |
|---|---|---|
| `label` | `str` | A label shown above or beside the control. |
| `indeterminate` | `bool` | An animation with no amount, for work of unknown length. |
| `width` | `float` | Width in points; 0 uses the component's own. |

## <a id="table-of-contents"></a>Table of contents

A list of a page's sections that follows the reader and scrolls to a section when clicked.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/table-of-contents-dark.png"><img src="img/table-of-contents-light.png" alt="Table of contents" width="560"></picture>

```python
import cui

sections = [
    cui.TocItem("Install", "install"),
    cui.TocItem("Use", "use"),
    cui.TocItem("Test", "test"),
]


def build(ui: cui.Context) -> None:
    with ui.row(width=cui.FILL, height=cui.FILL, pad=20, gap=24, align=cui.ALIGN_START):
        with ui.column(width=140):
            ui.toc("page", sections)
        with ui.scroll(id="page", gap=12):
            for title, anchor, _ in sections:
                ui.toc_anchor(anchor or "")
                ui.heading(title or "", 3)
                for _ in range(8):
                    ui.text("A paragraph of this section.")


cui.App("Table of contents", 560, 300).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/table-of-contents)

### <a id="toc"></a>`toc`

```python
ui.toc(scroll_id: str, items: Sequence[TocItem]) -> int
```

Links to the headings of a scroll area. Returns the index of the one in view.

Records: [`TocItem`](../reference/records.md#tocitem)

### <a id="toc_anchor"></a>`toc_anchor`

```python
ui.toc_anchor(anchor: str) -> None
```

Marks the place in the scroll area that a `TocItem` points to.

## <a id="tabs"></a>Tabs

Switches between views with a row of labels and an underline that slides to the active one.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/tabs-dark.png"><img src="img/tabs-light.png" alt="Tabs" width="460"></picture>

```python
import cui

tab, mode = 0, 1


def build(ui: cui.Context) -> None:
    global tab, mode
    with ui.column(pad=20, gap=12):
        _, tab = ui.tabs(
            "tabs", ["Overview", "Orders", "Settings"], tab, badges=["", "3", ""]
        )
        _, mode = ui.tabs("mode", ["Read", "Write"], mode, variant=cui.TABS_PILL)


cui.App("Tabs", 460, 150).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/tabs)

### <a id="tabs"></a>`tabs`

```python
ui.tabs(id: str, items: Sequence[str], index: int, *, ...) -> tuple[bool, int]
```

Switches between views with a row of labels and an underline that slides to the active one.

Returns `(changed, index)`.

| Option | Type | Description |
|---|---|---|
| `variant` | `int` | One of `cui.TABS_UNDERLINE` or `cui.TABS_PILL`. |
| `icons` | `Sequence[str]` | One icon per item, in the same order as the items. |
| `full_width` | `bool` | Stretches to the width of its container. |
| `badges` | `Sequence[str]` | Optional text badges after each label (`None` or empty entries are omitted) |
| `size` | `int` | `cui.SIZE_MD` (default), `cui.SIZE_SM`, or `cui.SIZE_LG` |

## <a id="title-bar"></a>Title bar

The top row of a window that draws its own title bar, with the app's controls beside the window buttons.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/title-bar-dark.png"><img src="img/title-bar-light.png" alt="Title bar" width="560"></picture>

```python
import cui

query = cui.TextBuffer(64)


def build(ui: cui.Context) -> None:
    # with App(custom_title_bar=True) this replaces the window's own bar, on Windows
    with ui.title_bar("title", icon=cui.ICON_NOTEBOOK_PEN, title="Notes"):
        ui.search("find", query, size=cui.SIZE_SM, width=200)
        ui.spacer()
        ui.icon_button(cui.ICON_SETTINGS, size=cui.SIZE_SM, tooltip="Settings")


cui.App("Title bar", 560, 110).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/title-bar)

### <a id="title_bar"></a>`title_bar`

```python
ui.title_bar(id: str, *, ...) -> TitleBarScope
```

Title bar: the top row of a window that draws its own title bar (cui\_app\_desc.custom\_title\_bar), with an optional icon and title, then the app's controls, and the window buttons (minimize, maximize or restore, close) at the end. Its empty space and its title move the window, and a double click there maximizes or restores it, as on the system's title bar. The bar is 40 points high: give the controls in it `cui.SIZE_SM`. Like the other bars it has no fill of its own and a hairline under it. The title and the window buttons dim while the window is in the background. Where the system draws the title bar (macOS, X11, Wayland, SDL2, GLFW, an app without custom\_title\_bar) it is the same bar without window buttons, so one layout serves both.

A sidebar can reach up into the title bar: put a segment with .no\_window\_buttons at the top of the sidebar and the main one at the top of the content beside it. Each segment moves the window; up to four make up the title bar of one frame.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `icon` | `str` | Before the title, in the accent color |
| `title` | `str` | The app's or the document's name |
| `no_border` | `bool` | No hairline under the bar |
| `no_window_buttons` | `bool` | A segment over a sidebar: the window buttons are in another one |

## <a id="toolbar"></a>Toolbar

A row of small buttons, toggles and separators for an editor's most used commands.

<picture><source media="(prefers-color-scheme: dark)" srcset="img/toolbar-dark.png"><img src="img/toolbar-light.png" alt="Toolbar" width="460"></picture>

```python
import cui

bold = cui.Ref(True)


def build(ui: cui.Context) -> None:
    with ui.column(pad=20, gap=12):
        with ui.toolbar("tools"):
            ui.toolbar_button(cui.ICON_UNDO_2, tooltip="Undo", shortcut="Ctrl Z")
            ui.toolbar_button(cui.ICON_REDO_2, tooltip="Redo", disabled=True)
            ui.toolbar_separator()
            ui.toolbar_button(cui.ICON_BOLD, tooltip="Bold", toggle=bold)
            ui.toolbar_spacer()
            ui.toolbar_button(cui.ICON_SHARE_2, label="Share")


cui.App("Toolbar", 460, 90).run(build)
```

[Live demo of the C version](https://yappologistic.github.io/CUI/#/c/toolbar)

### <a id="toolbar"></a>`toolbar`

```python
ui.toolbar(id: str, *, ...) -> ToolbarScope
```

A row of tool buttons.

Use it in a `with` statement.

| Option | Type | Description |
|---|---|---|
| `no_border` | `bool` | Plain style: no hairline under the strip |
| `style` | `int` | One of `cui.TOOLBAR_PLAIN`, `cui.TOOLBAR_GROUPED` or `cui.TOOLBAR_FLOATING`. |

### <a id="toolbar_separator"></a>`toolbar_separator`

```python
ui.toolbar_separator() -> None
```

A line between toolbar buttons.

### <a id="toolbar_spacer"></a>`toolbar_spacer`

```python
ui.toolbar_spacer() -> None
```

pushes the following items to the right
