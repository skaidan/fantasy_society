"""The report as Markdown, ready for Obsidian (or any viewer).

``render_markdown`` writes the same content as the plain-text report: ``# Name``, a ``##``
heading per section, fields as ``- **Label:** value`` lines, lists as ``- item`` (the lines that
belong to an item are nested under it) and the lore as paragraphs. The game-master part, when
there is one, has its own heading, the one the text already uses. A YAML front matter opens the
file (``front_matter``): written by hand, every string double-quoted, so no YAML library is needed.
"""

import re
from collections.abc import Sequence

from ..i18n import Language
from ..report import Fields, Items, Lore, Report, Source, lore_groups, master_parts

# Characters that mean something inside a line of Markdown
_SPECIAL = re.compile(r"([\\`*_\[\]<>|~&])")

_LINE_START = re.compile(r"^(\s*)(#(?=#{0,5}(?:\s|$))|[-+](?=\s|-{2})|=(?==*$))")

_ORDERED = re.compile(r"^(\s*\d+)([.)])(?=\s|$)")

_UNESCAPE = re.compile(r"\\([\\`*_\[\]<>|~&#+\-.)=])")

BOTH_SUFFIX = {Language.EN: "", Language.ES: " (español)"}


def escape(text: str) -> str:
    """``text`` as plain text inside Markdown: nothing in it is read as markup."""
    text = _SPECIAL.sub(r"\\\1", text)
    text = _ORDERED.sub(r"\1\\\2", text)
    return _LINE_START.sub(lambda m: f"{m[1]}\\{m[2]}", text)


def unescape(text: str) -> str:
    """The inverse of ``escape`` (for tests and readers that want the plain text back)."""
    return _UNESCAPE.sub(r"\1", text)


def yaml_quote(value: str) -> str:
    """A YAML double-quoted scalar: backslash, quote and control characters escaped."""
    out = []
    for ch in value:
        if ch in '\\"':
            out.append("\\" + ch)
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        elif ord(ch) < 32 or ord(ch) == 127:
            out.append(f"\\x{ord(ch):02x}")
        else:
            out.append(ch)
    return '"' + "".join(out) + '"'


def front_matter(reports: Sequence[Report]) -> str:
    """The YAML block: name, type, seed, location, size, language and tags (English type key)."""
    first = reports[0]
    language = "both" if len(reports) > 1 else first.language.value
    seed = "null" if first.seed is None else str(first.seed)
    return "\n".join(
        [
            "---",
            f"name: {yaml_quote(first.name)}",
            f"type: {yaml_quote(first.kind)}",
            f"seed: {seed}",
            f"location: {yaml_quote(first.location)}",
            f"size: {yaml_quote(first.size)}",
            f"language: {yaml_quote(language)}",
            f"tags: [settlement, {first.kind}]",
            "---",
        ]
    )


def _lore(lore: Lore) -> list[str]:
    out: list[str] = []

    def put(text: str) -> None:
        for kind, lines in lore_groups(text):
            if kind == "list":
                out.extend(f"- {escape(line)}" for line in lines)
            else:
                out.append("\\\n".join(escape(line) for line in lines))
            out.append("")

    put(lore.narrative)
    if lore.master:
        heading, body = master_parts(lore.master)
        out += [f"### {escape(heading)}", ""]
        put(body)
    return out


def _items(block: Items) -> list[str]:
    out: list[str] = []
    if block.label is not None and block.heading != "none":
        if block.items or block.empty is None:
            label = block.label
            if block.heading == "count":
                label += f" ({len(block.items)})"
            out += [f"### {escape(label)}", ""]
        else:
            out += [f"- **{escape(block.label)}:** {escape(block.empty)}", ""]
            return out
    for item in block.items:
        out.append(f"- {escape(item.text)}")
        out.extend(f"  - {escape(detail)}" for detail in item.details)
        for member in item.members:
            out.append(f"  - {escape(member.text)}")
            out.extend(f"    - {escape(detail)}" for detail in member.details)
        out.extend(f"  - {escape(detail)}" for detail in item.after)
        if item.plan is not None:
            out.append(f"  - [{escape(item.plan[0])}]({item.plan[1]})")
    out.append("")
    return out


def _section(report: Report, index: int) -> list[str]:
    section = report.sections[index]
    out = [f"## {escape(section.title)}", ""]
    for block in section.blocks:
        if isinstance(block, Fields):
            out.extend(f"- **{escape(label)}:** {escape(value)}" for label, value in block.rows)
            out.append("")
        elif isinstance(block, Items):
            out += _items(block)
        elif isinstance(block, Source):
            # an autolink: the URL is checked (no spaces, quotes or angle brackets) by the profile
            out += [f"- **{escape(block.label)}:** <{block.url}>", ""]
        else:
            out += _lore(block)
    return out


def markdown_body(report: Report, title: str) -> str:
    """One report: ``# title`` and its sections, without front matter."""
    out = [f"# {escape(title)}", ""]
    for index in range(len(report.sections)):
        out += _section(report, index)
    return "\n".join(out).rstrip("\n") + "\n"


def render_markdown(reports: Sequence[Report], *, with_front_matter: bool = True) -> str:
    """A settlement as one Markdown document: one report per language (English first). With
    several languages the Spanish part follows under ``# Name (español)``."""
    parts = []
    if with_front_matter:
        parts.append(front_matter(reports) + "\n")
    for report in reports:
        suffix = BOTH_SUFFIX[report.language] if len(reports) > 1 else ""
        parts.append(markdown_body(report, report.name + suffix))
    return "\n".join(parts)
