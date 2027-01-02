"""The pages of a whole-world run: one file per settlement and an index, in HTML, Markdown or JSON.

The index groups the settlements by state and then by province, the capital first and then the
most populous; a heading per state says its form of government and what it is to its neighbours,
and a list of contents with a link to each state keeps a long index usable. Settlements with no
state come last. Every file name is made by the run (``world.run``) and is safe by construction;
every name written into a page is the user's own text and is escaped. The HTML pages are plain
static files: no script and nothing loaded from outside.
"""

import json
from collections.abc import Mapping
from dataclasses import dataclass, field

from ..export import STYLE, esc, escape, front_matter, html_article, markdown_body
from ..i18n import Language, upper_first
from ..report import Report
from .info import ProfileWorld
from .lore import form_name, nearby_where, relations_clauses, title_name
from .provinces import Civic
from .travel_pages import COLUMNS, Way, hub_ways

INDEX_STEM = "index"

EXTENSION = {"html": "html", "markdown": "md", "json": "json"}

TEXT = {
    Language.EN: {
        "title": "Settlements",
        "state": "State",
        "no_state": "Towns with no state",
        "no_province": "No province",
        "contents": "Contents",
        "back": "Back to the index",
        "nearby": "Nearby towns in this world",
        "partners": "Trade partners in this world",
        "form": "Form of government",
        "relations": "Relations",
        "people": "people",
        "capital": "state capital",
    },
    Language.ES: {
        "title": "Poblaciones",
        "state": "Estado",
        "no_state": "Poblaciones sin estado",
        "no_province": "Sin provincia",
        "contents": "Contenido",
        "back": "Volver al índice",
        "nearby": "Poblaciones cercanas de este mundo",
        "partners": "Socios comerciales de este mundo",
        "form": "Forma de gobierno",
        "relations": "Relaciones",
        "people": "personas",
        "capital": "capital del estado",
    },
}

PAGE_STYLE = (
    STYLE
    + """\
nav.top, nav.nearby { font-size: .95rem; margin: .8rem 0; }
table.travel { border-collapse: collapse; }
table.travel th, table.travel td { border: 1px solid #bbb; padding: .2rem .5rem; text-align: left; }
nav.contents ul, ul.index { list-style: none; padding-left: 0; }
nav.contents li { display: inline-block; margin-right: 1.2rem; }
ul.index li { margin: .15rem 0; }
.meta { color: #555; }
@media print { nav { display: none; } }
"""
)


@dataclass(frozen=True)
class Record:
    """What the index says of one settlement."""

    id: int
    stem: str
    name: str
    kind: str  # the type key, "city"
    kind_name: str  # the type in the language of the run, "City"
    people: int
    world: ProfileWorld | None
    # the year of its own history's founding, in a world with a calendar
    founded: int | None = None
    # what the page of its province reads of its sheet
    civic: Civic | None = None

    @property
    def state(self) -> str | None:
        w = self.world
        return w.state.name if w is not None and w.state is not None else None

    @property
    def province(self) -> str | None:
        w = self.world
        return w.province.name if w is not None and w.province is not None else None

    @property
    def capital(self) -> bool:
        return self.world is not None and self.world.capital_of_state


@dataclass(frozen=True)
class Link:
    """A neighbouring town of the run, as a page lists it."""

    stem: str
    id: int
    name: str
    where: str
    # a trade partner of the burg, listed apart from the nearby towns
    partner: bool = False


@dataclass(frozen=True)
class History:
    """The link of the index to the page of a state."""

    stem: str
    title: str
    note: str  # when it was founded
    founded: int | None = None


# the stem of the page of each province, by the names of its state and its own
ProvinceStems = Mapping[tuple[str | None, str | None], str]


@dataclass
class Province:
    name: str | None
    records: list[Record] = field(default_factory=list)


@dataclass
class StateGroup:
    name: str | None
    world: ProfileWorld | None
    provinces: list[Province] = field(default_factory=list)

    @property
    def count(self) -> int:
        return sum(len(p.records) for p in self.provinces)


def _order(record: Record) -> tuple:
    return (not record.capital, -record.people, record.name.casefold(), record.id)


def group_records(records: list[Record]) -> list[StateGroup]:
    """The records by state (by name; the towns with no state last), by province (the ones with
    none last), each list with the capital first and then the most populous."""
    states: dict[str | None, dict[str | None, list[Record]]] = {}
    for record in records:
        states.setdefault(record.state, {}).setdefault(record.province, []).append(record)

    def key(name: str | None) -> tuple:
        return (name is None, (name or "").casefold())

    groups = []
    for state in sorted(states, key=key):
        provinces = states[state]
        everyone = sorted((r for rs in provinces.values() for r in rs), key=_order)
        group = StateGroup(state, everyone[0].world if state is not None else None)
        for province in sorted(provinces, key=key):
            group.provinces.append(Province(province, sorted(provinces[province], key=_order)))
        groups.append(group)
    return groups


def state_lines(group: StateGroup, language: Language) -> tuple[str, str]:
    """The form of government and the relations of a state, as text; either may be empty."""
    w = group.world
    if w is None or w.state is None:
        return "", ""
    form = ""
    if w.state.form:
        form = form_name(w.state.form, language)
        if w.state.form_name and w.state.form_name.lower() != w.state.form.lower():
            form += f" ({title_name(w.state.form_name, language)})"
    elif w.state.form_name:
        form = title_name(w.state.form_name, language)
    return form, relations_clauses(w, language)


def people_text(people: int, language: Language) -> str:
    number = f"{people:,}".replace(",", ".") if language is Language.ES else f"{people:,}"
    return f"{number} {TEXT[language]['people']}"


def entry_text(record: Record, language: Language) -> str:
    """ "capital, City, 3,903 people": what follows a name in the index."""
    parts = [TEXT[language]["capital"]] if record.capital and record.kind != "capital" else []
    parts += [record.kind_name, people_text(record.people, language)]
    return ", ".join(parts)


def title_of(language: Language, state: str | None) -> str:
    title = TEXT[language]["title"]
    return f"{title}: {state}" if state else title


def file_name(stem: str, fmt: str) -> str:
    return f"{stem}.{EXTENSION[fmt]}"


# -- the pages of the settlements ------------------------------------------------------------------


def nearby_links(
    records: dict[int, Record], world: ProfileWorld | None, language: Language
) -> list[Link]:
    """The nearby burgs of a settlement that are in the run, nearest first."""
    if world is None:
        return []
    return [
        Link(records[n.id].stem, n.id, records[n.id].name, nearby_where(n, language))
        for n in world.nearby
        if n.id in records
    ]


def _nearby_of(links: list[Link]) -> list[Link]:
    return [link for link in links if not link.partner]


def _partners_of(links: list[Link]) -> list[Link]:
    return [link for link in links if link.partner]


def partner_links(records: dict[int, Record], ids: list[int], own: int) -> list[Link]:
    """The burgs of the run that the trade of the burg ``own`` names, in that order."""
    return [
        Link(records[i].stem, i, records[i].name, "", True)
        for i in ids
        if i != own and i in records
    ]


def html_page(report: Report, language: Language, links: list[Link]) -> str:
    text = TEXT[language]
    body = [
        f'<nav class="top"><a href="{file_name(INDEX_STEM, "html")}">{esc(text["back"])}</a></nav>',
        html_article(report, report.name),
    ]
    for key, group in (("nearby", _nearby_of(links)), ("partners", _partners_of(links))):
        if not group:
            continue
        items = "".join(
            f'<li><a href="{file_name(link.stem, "html")}">{esc(link.name)}</a>'
            + (f" ({esc(link.where)})" if link.where else "")
            + "</li>"
            for link in group
        )
        body.append(f'<nav class="nearby"><h2>{esc(text[key])}</h2><ul>{items}</ul></nav>')
    return _document(report.name, language, "\n".join(body))


def markdown_page(report: Report, language: Language, links: list[Link]) -> str:
    text = TEXT[language]
    out = [
        front_matter([report]),
        "",
        f"[{escape(text['back'])}]({file_name(INDEX_STEM, 'markdown')})",
        "",
        markdown_body(report, report.name).rstrip("\n"),
    ]
    for key, group in (("nearby", _nearby_of(links)), ("partners", _partners_of(links))):
        if not group:
            continue
        out += ["", f"## {escape(text[key])}", ""]
        out += [
            f"- [{escape(link.name)}]({file_name(link.stem, 'markdown')})"
            + (f" ({escape(link.where)})" if link.where else "")
            for link in group
        ]
    return "\n".join(out) + "\n"


def json_page(data: dict, links: list[Link]) -> str:
    data = dict(data)
    data["links"] = {
        "index": file_name(INDEX_STEM, "json"),
        "nearby": [
            {
                "id": link.id,
                "name": link.name,
                "file": file_name(link.stem, "json"),
                "where": link.where,
            }
            for link in _nearby_of(links)
        ],
    }
    if _partners_of(links):
        data["links"]["partners"] = [
            {"id": link.id, "name": link.name, "file": file_name(link.stem, "json")}
            for link in _partners_of(links)
        ]
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def _document(title: str, language: Language, body: str) -> str:
    return (
        "<!DOCTYPE html>\n"
        f'<html lang="{language.value}">\n'
        '<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{esc(title)}</title>\n<style>\n{PAGE_STYLE}</style>\n</head>\n"
        f"<body>\n{body}\n</body>\n</html>\n"
    )


# -- the tables of travel --------------------------------------------------------------------------


def _cells(way: Way) -> tuple[str, ...]:
    return way.distance, way.foot, way.horse, way.ship


def html_ways(
    heading: str, rows: list[Way], records: Mapping[int, Record], language: Language, start: bool
) -> str:
    """A table of ways; with ``start`` the first column says where each one leaves from. A burg
    that is not in ``records`` is named without a link."""

    def burg(ident: int, name: str) -> str:
        record = records.get(ident)
        if record is None:
            return esc(name)
        return f'<a href="{file_name(record.stem, "html")}">{esc(record.name)}</a>'

    columns = COLUMNS[language][0 if start else 1 :]
    out = [f"<h2>{esc(heading)}</h2>", '<table class="travel">']
    out.append("<tr>" + "".join(f"<th>{esc(c)}</th>" for c in columns) + "</tr>")
    for way in rows:
        cells = [burg(way.start, "")] if start else []
        cells += [burg(way.end, way.end_name), *(esc(c) for c in _cells(way))]
        out.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    return "\n".join([*out, "</table>"])


def markdown_ways(
    heading: str, rows: list[Way], records: Mapping[int, Record], language: Language, start: bool
) -> list[str]:
    def burg(ident: int, name: str) -> str:
        record = records.get(ident)
        if record is None:
            return escape(name)
        return f"[{escape(record.name)}]({file_name(record.stem, 'markdown')})"

    columns = COLUMNS[language][0 if start else 1 :]
    out = [f"## {escape(heading)}", "", f"| {' | '.join(columns)} |", "|" + " --- |" * len(columns)]
    for way in rows:
        cells = [burg(way.start, "")] if start else []
        cells += [burg(way.end, way.end_name), *(escape(c) for c in _cells(way))]
        out.append(f"| {' | '.join(cells)} |")
    return [*out, ""]


def json_ways(rows: list[Way], start: bool) -> list[dict]:
    return [
        {
            **({"from": way.start} if start else {}),
            "to": way.end,
            "name": way.end_name,
            "distance": way.distance,
            "onFoot": way.foot,
            "onHorse": way.horse,
            "byShip": way.ship,
        }
        for way in rows
    ]


# -- the index -------------------------------------------------------------------------------------


def _state_heading(group: StateGroup, language: Language) -> str:
    return group.name if group.name is not None else TEXT[language]["no_state"]


def _contents_label(group: StateGroup, language: Language) -> str:
    return f"{_state_heading(group, language)} ({group.count})"


def html_index(
    groups: list[StateGroup],
    language: Language,
    state: str | None,
    histories: Mapping[str, History] | None = None,
    provinces: ProvinceStems | None = None,
) -> str:
    text = TEXT[language]
    title = title_of(language, state)
    body = [f"<h1>{esc(title)}</h1>"]
    if len(groups) > 1:
        items = "".join(
            f'<li><a href="#s{i}">{esc(_contents_label(g, language))}</a></li>'
            for i, g in enumerate(groups, 1)
        )
        body.append(f'<nav class="contents"><h2>{esc(text["contents"])}</h2><ul>{items}</ul></nav>')
    heading, ways, records = hub_ways(groups, language)
    if ways:
        body.append(html_ways(heading, ways, records, language, True))
    for i, group in enumerate(groups, 1):
        body.append(f'<section id="s{i}">')
        body.append(f"<h2>{esc(_state_heading(group, language))}</h2>")
        form, relations = state_lines(group, language)
        rows = []
        if form:
            rows.append(f"<dt>{esc(text['form'])}</dt><dd>{esc(form)}</dd>")
        if relations:
            rows.append(f"<dt>{esc(text['relations'])}</dt><dd>{esc(upper_first(relations))}.</dd>")
        if rows:
            body.append(f"<dl>{''.join(rows)}</dl>")
        history = (histories or {}).get(group.name or "")
        if history is not None:
            body.append(
                f'<p class="history"><a href="{file_name(history.stem, "html")}">'
                f"{esc(history.title)}</a> ({esc(history.note)})</p>"
            )
        for province in group.provinces:
            heading = province.name if province.name is not None else text["no_province"]
            stem = (provinces or {}).get((group.name, province.name))
            linked = esc(heading)
            if stem is not None:
                linked = f'<a href="{file_name(stem, "html")}">{linked}</a>'
            body.append(f"<h3>{linked}</h3>")
            body.append('<ul class="index">')
            for r in province.records:
                body.append(
                    f'<li><a href="{file_name(r.stem, "html")}">{esc(r.name)}</a> '
                    f'<span class="meta">({esc(entry_text(r, language))})</span></li>'
                )
            body.append("</ul>")
        body.append("</section>")
    return _document(title, language, "\n".join(body))


def markdown_index(
    groups: list[StateGroup],
    language: Language,
    state: str | None,
    histories: Mapping[str, History] | None = None,
    provinces: ProvinceStems | None = None,
) -> str:
    text = TEXT[language]
    out = [f"# {escape(title_of(language, state))}", ""]
    if len(groups) > 1:
        out += [f"## {escape(text['contents'])}", ""]
        out += [
            f"- [{escape(_contents_label(g, language))}](#s{i})" for i, g in enumerate(groups, 1)
        ]
        out.append("")
    heading, ways, records = hub_ways(groups, language)
    if ways:
        out += markdown_ways(heading, ways, records, language, True)
    for i, group in enumerate(groups, 1):
        out += [f'<a id="s{i}"></a>', "", f"## {escape(_state_heading(group, language))}", ""]
        form, relations = state_lines(group, language)
        if form:
            out.append(f"- **{escape(text['form'])}:** {escape(form)}")
        if relations:
            out.append(f"- **{escape(text['relations'])}:** {escape(upper_first(relations))}.")
        if form or relations:
            out.append("")
        history = (histories or {}).get(group.name or "")
        if history is not None:
            link = f"[{escape(history.title)}]({file_name(history.stem, 'markdown')})"
            out += [f"{link} ({escape(history.note)})", ""]
        for province in group.provinces:
            heading = province.name if province.name is not None else text["no_province"]
            stem = (provinces or {}).get((group.name, province.name))
            linked = escape(heading)
            if stem is not None:
                linked = f"[{linked}]({file_name(stem, 'markdown')})"
            out += [f"### {linked}", ""]
            out += [
                f"- [{escape(r.name)}]({file_name(r.stem, 'markdown')}) "
                f"({escape(entry_text(r, language))})"
                for r in province.records
            ]
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def json_index(
    groups: list[StateGroup],
    language: Language,
    state: str | None,
    histories: Mapping[str, History] | None = None,
    provinces: ProvinceStems | None = None,
) -> str:
    def record(r: Record) -> dict:
        return {
            "id": r.id,
            "name": r.name,
            "file": file_name(r.stem, "json"),
            "type": r.kind,
            "people": r.people,
            "capital": r.capital,
        }

    states = []
    for group in groups:
        form, relations = state_lines(group, language)
        w = group.world
        item: dict = {"name": group.name, "count": group.count}
        if w is not None and w.state is not None:
            if w.state.full_name:
                item["fullName"] = w.state.full_name
            if w.state.form:
                item["form"] = w.state.form
            if w.state.form_name:
                item["formName"] = w.state.form_name
            item["relations"] = [{"name": n.name, "relation": n.relation} for n in w.neighbours]
        history = (histories or {}).get(group.name or "")
        if history is not None:
            item["history"] = {"file": file_name(history.stem, "json")}
            if history.founded is not None:
                item["history"]["founded"] = history.founded
        item["provinces"] = []
        for p in group.provinces:
            entry: dict = {"name": p.name, "settlements": [record(r) for r in p.records]}
            stem = (provinces or {}).get((group.name, p.name))
            if stem is not None:
                entry["file"] = file_name(stem, "json")
            item["provinces"].append(entry)
        states.append(item)
    data = {"title": title_of(language, state), "language": language.value, "states": states}
    ways = hub_ways(groups, language)[1]
    if ways:
        data["travel"] = json_ways(ways, True)
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"
