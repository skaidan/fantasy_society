"""The files a settlement is written to: Markdown, HTML, Obsidian and Foundry VTT.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .foundry import make_id
    from .html import STYLE, esc, html_article
    from .markdown import escape, front_matter, markdown_body, yaml_quote
    from .notes import (
        ENCOUNTERS,
        FAITH,
        SETTLEMENT,
        WEATHER,
        Block,
        Line,
        Note,
        NoteSet,
        Ref,
        build_notes,
        note_heads,
        text_line,
    )
    from .obsidian import FOLDERS, file_stem, render_note, stems
    from .tree import (
        TREE_FORMATS,
        settlement_markdown,
        settlement_tree,
        settlements_html,
        write_tree,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "foundry": ("make_id",),
            "html": (
                "STYLE",
                "esc",
                "html_article",
            ),
            "markdown": (
                "escape",
                "front_matter",
                "markdown_body",
                "yaml_quote",
            ),
            "notes": (
                "Block",
                "Line",
                "Note",
                "NoteSet",
                "Ref",
                "SETTLEMENT",
                "WEATHER",
                "ENCOUNTERS",
                "FAITH",
                "build_notes",
                "note_heads",
                "text_line",
            ),
            "obsidian": (
                "FOLDERS",
                "file_stem",
                "render_note",
                "stems",
            ),
            "tree": (
                "TREE_FORMATS",
                "settlement_markdown",
                "settlement_tree",
                "settlements_html",
                "write_tree",
            ),
        },
    )

__all__ = [
    "Block",
    "FOLDERS",
    "Line",
    "Note",
    "NoteSet",
    "Ref",
    "SETTLEMENT",
    "STYLE",
    "TREE_FORMATS",
    "WEATHER",
    "ENCOUNTERS",
    "FAITH",
    "build_notes",
    "esc",
    "escape",
    "file_stem",
    "front_matter",
    "html_article",
    "make_id",
    "markdown_body",
    "note_heads",
    "render_note",
    "settlement_markdown",
    "settlement_tree",
    "settlements_html",
    "stems",
    "text_line",
    "write_tree",
    "yaml_quote",
]
