from this import s

from textual import events
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.widgets import Footer, Markdown, TextArea

EXAMPLE_MARKDOWN = """\
# Markdown Viewer

    This is an example of Textual's `MarkdownViewer` widget.


## Features

    Markdown syntax and extensions are supported.

    - Typography *emphasis*, **strong**, `inline code` etc.
    - Headers
    - Lists (bullet and ordered)
    - Syntax highlighted code blocks
    - Tables!

## Tables

    Tables are displayed in a DataTable widget.

    | Name            | Type   | Default | Description                        |
    | --------------- | ------ | ------- | ---------------------------------- |
    | `show_header`   | `bool` | `True`  | Show the table header              |
    | `fixed_rows`    | `int`  | `0`     | Number of fixed rows               |
    | `fixed_columns` | `int`  | `0`     | Number of fixed columns            |
    | `zebra_stripes` | `bool` | `False` | Display alternating colors on rows |
    | `header_height` | `int`  | `1`     | Height of header row               |
    | `show_cursor`   | `bool` | `True`  | Show a cell cursor                 |


## Code Blocks

    Code blocks are syntax highlighted.

    ```python
    class ListViewExample(App):
    def compose(self) -> ComposeResult:
        yield ListView(
            ListItem(Label("One")),
            ListItem(Label("Two")),
            ListItem(Label("Three")),
        )
        yield Footer()
    ```

## Litany Against Fear

    I must not fear.
    Fear is the mind-killer.
    Fear is the little-death that brings total obliteration.
    I will face my fear.
    I will permit it to pass over me and through me.
    And when it has gone past, I will turn the inner eye to see its path.
    Where the fear has gone there will be nothing. Only I will remain.
\

# Another big title by Marco
"""


class MarkdownApp(App):
    CSS_PATH = "app.css"
    BINDINGS = [
        Binding("ctrl+e", "toggle_focus", "Edit/Preview", show=True, priority=True),
    ]
    show_tree = True
    content = EXAMPLE_MARKDOWN
    is_editing = False

    def on_mount(self) -> None:
        self.theme = "dracula"

    def compose(self) -> ComposeResult:
        self.editor = TextArea()
        self.preview = Markdown()
        self.editor.display = True
        self.preview.display = False
        self.editor.language = "markdown"

        yield self.editor
        yield self.preview
        yield Footer()

    def on_text_area_changed(self, event: TextArea.Changed) -> None:
        self.preview.update(event.control.text)

    def action_toggle_focus(self) -> None:
        self.is_editing = not self.is_editing
        if self.is_editing:
            self.preview.display = False
            self.editor.display = True
            self.editor.focus()

        else:
            self.editor.display = False
            self.preview.display = True
            self.preview.focus()

    # def on_key(self, event: events.Key) -> None:
    #     if event.key == "ctrl+e":
    #         self.toggle_focus()


if __name__ == "__main__":
    app = MarkdownApp()
    app.run()
