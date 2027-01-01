"""The report as one self-contained HTML page, made to be read and printed.

``render_html`` writes the same content as the plain-text report: a ``<section>`` with an
``<h2>`` for each section, fields as ``<dl>``, lists as ``<ul>`` (the lines that belong to an item
are a nested list) and the lore as paragraphs. The part for the game master, when there is one,
is its own ``<section class="master">``. Every piece of generated text goes through
``html.escape``; the page has no scripts and loads nothing from outside.
"""

from collections.abc import Sequence
from html import escape as _escape

from ..report import Fields, Item, Items, Lore, Report, Source, lore_groups, master_parts

STYLE = """\
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.5; color: #222;
  background: #fff; max-width: 46rem; margin: 2rem auto; padding: 0 1rem; }
h1 { font-size: 1.9rem; border-bottom: 2px solid #444; padding-bottom: .2rem; }
h2 { font-size: 1.3rem; margin-top: 1.8rem; border-bottom: 1px solid #aaa; }
h3 { font-size: 1.05rem; margin-bottom: .2rem; }
dl { display: grid; grid-template-columns: max-content 1fr; gap: .1rem 1rem; margin: .5rem 0; }
dt { font-weight: bold; }
dd { margin: 0; }
ul { margin: .3rem 0 .8rem; padding-left: 1.4rem; }
ul ul { margin: .1rem 0; font-size: .95rem; }
section.master { border: 1px solid #888; padding: .1rem 1rem; margin-top: 1.2rem; background: #f4f4f4; }
section.notices > ul { list-style: none; padding: 0; }
section.notices > ul + ul { display: grid; gap: .6rem;
  grid-template-columns: repeat(auto-fill, minmax(17rem, 1fr)); }
section.notices > ul + ul > li { border: 1px solid #888; padding: .5rem .8rem;
  break-inside: avoid; font-weight: bold; }
section.notices > ul + ul > li ul { list-style: none; padding: 0; font-weight: normal; }
section.notices > ul + ul > li li + li { font-size: .85rem; margin-top: .4rem; }
article { margin-bottom: 2rem; }
@media print {
  body { max-width: none; margin: 0; font-size: 11pt; }
  article + article { break-before: page; }
  h1, h2, h3 { break-after: avoid; }
  li, dt, dd, p { break-inside: avoid; }
  section.master { background: none; }
  section.notices > ul + ul { display: block; }
  section.notices > ul + ul > li { margin-bottom: .5rem; }
}
"""


def esc(text: object) -> str:
    """Text as HTML: ``&``, ``<``, ``>`` and both quotes escaped."""
    return _escape(str(text), quote=True)


def _paragraphs(text: str) -> list[str]:
    out: list[str] = []
    for kind, lines in lore_groups(text):
        if kind == "list":
            out.append("<ul>" + "".join(f"<li>{esc(line)}</li>" for line in lines) + "</ul>")
        else:
            out.append("<p>" + "<br>\n".join(esc(line) for line in lines) + "</p>")
    return out


def _lore(lore: Lore) -> list[str]:
    out = _paragraphs(lore.narrative)
    if lore.master:
        heading, body = master_parts(lore.master)
        out += ['<section class="master">', f"<h3>{esc(heading)}</h3>", *_paragraphs(body)]
        out.append("</section>")
    return out


def _item(item: Item) -> str:
    nested = "".join(f"<li>{esc(d)}</li>" for d in item.details)
    nested += "".join(_item(member) for member in item.members)
    nested += "".join(f"<li>{esc(d)}</li>" for d in item.after)
    if item.plan is not None:
        nested += f'<li><a href="{esc(item.plan[1])}">{esc(item.plan[0])}</a></li>'
    return f"<li>{esc(item.text)}<ul>{nested}</ul></li>" if nested else f"<li>{esc(item.text)}</li>"


def _items(block: Items) -> list[str]:
    out: list[str] = []
    if block.label is not None and block.heading != "none":
        if not block.items and block.empty is not None:
            return [f"<dl><dt>{esc(block.label)}</dt><dd>{esc(block.empty)}</dd></dl>"]
        label = block.label
        if block.heading == "count":
            label += f" ({len(block.items)})"
        out.append(f"<h3>{esc(label)}</h3>")
    out.append("<ul>")
    out.extend(_item(item) for item in block.items)
    out.append("</ul>")
    return out


def _section(report: Report, index: int) -> list[str]:
    section = report.sections[index]
    is_lore = any(isinstance(b, Lore) for b in section.blocks)
    css = "lore" if is_lore else section.css
    out = [f'<section class="{css}">' if css else "<section>", f"<h2>{esc(section.title)}</h2>"]
    for block in section.blocks:
        if isinstance(block, Fields):
            rows = "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in block.rows)
            out.append(f"<dl>{rows}</dl>")
        elif isinstance(block, Items):
            out += _items(block)
        elif isinstance(block, Source):
            url = esc(block.url)
            link = f'<a href="{url}" rel="noopener noreferrer">{url}</a>'
            out.append(f"<dl><dt>{esc(block.label)}</dt><dd>{link}</dd></dl>")
        else:
            out += _lore(block)
    out.append("</section>")
    return out


def html_article(report: Report, title: str) -> str:
    """One report as an ``<article lang=...>``."""
    out = [f'<article lang="{report.language.value}">', f"<h1>{esc(title)}</h1>"]
    for index in range(len(report.sections)):
        out += _section(report, index)
    out.append("</article>")
    return "\n".join(out)


def render_html(settlements: Sequence[Sequence[Report]]) -> str:
    """A page with one ``<article>`` per report. ``settlements`` has, for each settlement, its
    reports (one per language, English first). The page language is that of the first report;
    each article carries its own ``lang``."""
    first = settlements[0][0]
    articles = [html_article(r, r.name) for reports in settlements for r in reports]
    title = " / ".join(dict.fromkeys(reports[0].name for reports in settlements))
    return (
        "<!DOCTYPE html>\n"
        f'<html lang="{first.language.value}">\n'
        '<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{esc(title)}</title>\n<style>\n{STYLE}</style>\n</head>\n"
        "<body>\n" + "\n".join(articles) + "\n</body>\n</html>\n"
    )
