"""The report of a settlement as a small document, and its plain-text renderer.

The content of the full report is built once (``formatting.settlement_report``) as a ``Report``:
sections made of key-value rows (``Fields``), lists (``Items``) and the lore (``Lore``). Three
renderers write it: ``render_text`` (here, the layout the full report has always had, byte for
byte), ``export.markdown.render_markdown`` and ``export.html.render_html``. They only differ in
presentation: nothing is added or dropped by any of them.
"""

from dataclasses import dataclass

from .i18n import Language

WIDTH = 90

# Spanish labels are longer ("Afluencia de visitantes:"), so the value column starts further right
PAD = {Language.EN: 21, Language.ES: 27}


@dataclass(frozen=True)
class Fields:
    """Label and value rows.

    ``layout`` is only about the text: ``padded`` (values in a column), ``plain2`` and ``plain4``
    (``label: value`` at that indent) or ``inline`` (all the rows on one line).
    """

    rows: tuple[tuple[str, str], ...]
    layout: str = "padded"


@dataclass(frozen=True)
class Item:
    """A list entry and the lines that belong under it (a place's trait and story)."""

    text: str
    details: tuple[str, ...] = ()
    # The link to a plan, as (label, URL): the text writes "Plan: URL", the others a link
    plan: tuple[str, str] | None = None
    # Entries nested under this one (the members of a family), each with its own lines
    members: tuple["Item", ...] = ()
    after: tuple[str, ...] = ()  # lines that follow the members


@dataclass(frozen=True)
class Items:
    """A list, with an optional label.

    ``heading`` tells how the text writes the label: ``count`` ("  Shops (3):", the label with the
    number of items, followed by a blank line), ``colon`` ("    By age:"), ``bare`` ("    HOUSEHOLDS",
    after a blank line) or ``none`` (no label). ``layout`` is ``bullets`` or ``wrapped`` (the items
    run on, separated by semicolons, up to the width). An empty list with an ``empty`` word is
    written as one line ("  Shops: None").
    """

    items: tuple[Item, ...]
    label: str | None = None
    heading: str = "none"
    layout: str = "bullets"
    detail_indent: int = 6
    empty: str | None = None


@dataclass(frozen=True)
class Lore:
    """The narrative (with the rumours) and, apart, what is for the game master only.

    ``master`` is empty for the players' copy. It starts with its own heading line.
    """

    narrative: str
    master: str = ""


@dataclass(frozen=True)
class Source:
    """Where the map came from: a label and a URL. The renderers write it as a line; HTML makes
    it a link."""

    label: str
    url: str


Block = Fields | Items | Lore | Source


@dataclass(frozen=True)
class Section:
    title: str
    blocks: tuple[Block, ...]
    css: str = ""  # a class of the HTML section, for the renderers that style it


@dataclass(frozen=True)
class Report:
    """The whole report. ``heading`` is the word before the name ("SETTLEMENT"); the rest is what
    the Markdown front matter tells about the settlement."""

    heading: str
    name: str
    language: Language
    kind: str  # the settlement type key, "city"
    seed: int | None
    location: str
    size: str
    sections: tuple[Section, ...]

    def lore(self) -> Lore | None:
        for section in self.sections:
            for block in section.blocks:
                if isinstance(block, Lore):
                    return block
        return None


def wrap(items: list[str], indent: str, width: int = 88) -> list[str]:
    """Items run on one line each up to ``width``, separated by semicolons."""
    lines: list[str] = []
    line = ""
    for item in items:
        if line and len(indent) + len(line) + len(item) + 2 > width:
            lines.append(indent + line.rstrip(";") + ";")
            line = ""
        line += (" " if line else "") + item + ";"
    if line:
        lines.append(indent + line.rstrip(";"))
    return lines


def lore_body(lore: Lore) -> str:
    """The lore as the text has always written it: the narrative, then the truths."""
    return f"{lore.narrative}\n\n{lore.master}" if lore.master else lore.narrative


def _text_items(block: Items) -> list[str]:
    lines: list[str] = []
    if not block.items and block.empty is not None:
        return [f"  {block.label}: {block.empty}", ""]
    if block.heading == "count":
        lines.append(f"  {block.label} ({len(block.items)}):")
    elif block.heading == "colon":
        lines.append(f"    {block.label}:")
    elif block.heading == "bare":
        lines += ["", f"    {block.label}"]
    if block.layout == "wrapped":
        return lines + wrap([i.text for i in block.items], "        ")
    for item in block.items:
        lines.append(f"    - {item.text}")
        lines.extend(f"{' ' * block.detail_indent}{d}" for d in item.details)
        for member in item.members:
            lines.append(f"{' ' * block.detail_indent}{member.text}")
            lines.extend(f"{' ' * (block.detail_indent + 4)}{d}" for d in member.details)
        lines.extend(f"{' ' * block.detail_indent}{d}" for d in item.after)
        if item.plan is not None:
            lines.append(f"{' ' * block.detail_indent}{item.plan[0]}: {item.plan[1]}")
    if block.heading == "count":
        lines.append("")
    return lines


def render_text(report: Report) -> str:
    """The full report as plain text, 90 columns wide."""
    pad = PAD[report.language]
    lines = [
        "=" * WIDTH,
        f"{report.heading}: {report.name}".center(WIDTH).rstrip(),
        "=" * WIDTH,
    ]
    for section in report.sections:
        lines += ["", section.title, "-" * WIDTH]
        for block in section.blocks:
            if isinstance(block, Fields):
                if block.layout == "inline":
                    lines.append("    " + "    ".join(f"{k}: {v}" for k, v in block.rows))
                    continue
                for label, value in block.rows:
                    if block.layout == "padded":
                        lines.append(f"  {label + ':':<{pad}}{value}")
                    else:
                        indent = 2 if block.layout == "plain2" else 4
                        lines.append(f"{' ' * indent}{label}: {value}")
            elif isinstance(block, Items):
                lines += _text_items(block)
            elif isinstance(block, Source):
                lines.append(f"    {block.label}: {block.url}")
            else:
                lines.append(lore_body(block))
        if lines[-1] == "":
            lines.pop()
    lines += ["", "=" * WIDTH]
    return "\n".join(lines)


def lore_groups(text: str) -> list[tuple[str, list[str]]]:
    """The lines of a lore text as groups the renderers can lay out: ``("list", lines)`` for
    consecutive "- " lines (the marker removed) and ``("para", lines)`` for the others. A blank
    line starts a new group; no other line is dropped or changed."""
    groups: list[tuple[str, list[str]]] = []
    for block in text.split("\n\n"):
        current: tuple[str, list[str]] | None = None
        for line in block.split("\n"):
            if not line:
                continue
            kind = "list" if line.startswith("- ") else "para"
            body = line[2:] if kind == "list" else line
            if current is not None and current[0] == kind:
                current[1].append(body)
            else:
                current = (kind, [body])
                groups.append(current)
    return groups


def master_parts(master: str) -> tuple[str, str]:
    """The heading line of the game-master text and the rest."""
    heading, _, body = master.partition("\n")
    return heading, body
