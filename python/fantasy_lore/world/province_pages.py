"""The pages of the provinces of a whole-world run (``world.provinces`` writes their texts)."""

import json
from collections.abc import Sequence
from dataclasses import dataclass

from ..export import Block, Ref, esc, escape, text_line
from ..i18n import Language, upper_first
from .history import WorldChronicle
from .pages import (
    INDEX_STEM,
    TEXT,
    Record,
    StateGroup,
    _document,
    file_name,
    html_ways,
    json_ways,
    markdown_ways,
    people_text,
)
from .provinces import ProvincePage, ProvinceTeller
from .state_pages import StateView, _html, _join, _markdown, _plain, _slug, chronicles
from .travel_pages import Way, way_of

LABELS = {
    Language.EN: {
        "state": "State", "seat": "Seat", "governor": "The governor", "towns": "Its towns",
        "mood": "The mood", "hooks": "Hooks for the game master",
        "way": "The way to the state capital", "people": "People",
    },
    Language.ES: {
        "state": "Estado", "seat": "Sede", "governor": "Quién gobierna", "towns": "Sus poblaciones",
        "mood": "El ánimo", "hooks": "Ganchos para quien dirige",
        "way": "Camino a la capital del estado", "people": "Habitantes",
    },
}  # fmt: skip


@dataclass
class ProvinceView:
    """A province page ready to be written."""

    page: ProvincePage
    stem: str
    state: str
    state_stem: str
    records: dict[int, Record]
    ways: list[Way]
    everyone: dict[int, Record]


def province_views(
    groups: Sequence[StateGroup],
    entries: Sequence,
    language: Language,
    states: dict[str, StateView],
) -> dict[tuple[str, str], ProvinceView]:
    """The page of every province of the groups of a run, by its state and name; each state view
    is told the pages of its provinces."""
    worlds = [e.profile.world for e in entries if e.profile.world is not None]
    era = next((w.calendar.era for w in worlds if w.calendar is not None), None)
    teller = ProvinceTeller([(e.id, e.profile.seed) for e in entries], language, era)
    everyone = {r.id: r for g in groups for p in g.provinces for r in p.records}
    teller.names = {r.civic.ruler.name for r in everyone.values() if r.civic and r.civic.ruler}
    histories = chronicles(entries)
    views: dict[tuple[str, str], ProvinceView] = {}
    taken: set[str] = set()
    for group in groups:
        if group.name is None:
            continue
        capital = next((r for p in group.provinces for r in p.records if r.capital), None)
        for province in group.provinces:
            if province.name is None:
                continue
            chronicle = histories.get(group.name, WorldChronicle())
            page = teller.page(province.name, province.records, group.name, chronicle, capital)
            base = f"province-{_slug(group.name)}-{_slug(province.name)}"
            stem, n = base, 1
            while stem in taken:
                n += 1
                stem = f"{base}-{n}"
            taken.add(stem)
            views[group.name, province.name] = ProvinceView(
                page,
                stem,
                group.name,
                states[group.name].stem,
                {r.id: r for r in province.records},
                _ways(page.seat, capital, everyone, language),
                everyone,
            )
            states[group.name].provinces.append((page.full_name, stem))
    return views


def _ways(
    seat: int, capital: Record | None, everyone: dict[int, Record], language: Language
) -> list[Way]:
    """From the seat to the capital of the state, when the routes are known."""
    if capital is None or seat == capital.id:
        return []
    world = everyone[seat].world
    if world is None:
        return []
    for to in (*world.travel, *world.hubs):
        if to.id == capital.id:
            row = way_of(seat, to, language)
            return [row] if row is not None else []
    return []


def province_stems(views: dict[tuple[str, str], ProvinceView]) -> dict:
    return {key: view.stem for key, view in views.items()}


def _meta(view: ProvinceView, record: Record, language: Language) -> str:
    return f"{record.kind_name}, {people_text(record.people, language)}"


def _form(view: ProvinceView) -> str:
    return upper_first(view.page.form)


# -- the formats -----------------------------------------------------------------------------------


def _html_page(view: ProvinceView, language: Language, players: bool) -> str:
    page, text = view.page, LABELS[language]
    body = [
        f'<nav class="top"><a href="{file_name(INDEX_STEM, "html")}">'
        f"{esc(TEXT[language]['back'])}</a></nav>",
        f"<h1>{esc(page.full_name)}</h1>",
    ]
    if page.form:
        body.append(f'<p class="meta">{esc(_form(view))}</p>')
    facts = [
        f"<dt>{esc(text['state'])}</dt><dd>"
        f'<a href="{file_name(view.state_stem, "html")}">{esc(view.state)}</a></dd>'
    ]
    facts.append(f"<dt>{esc(text['seat'])}</dt><dd>{_html((page.seat,), view)}</dd>")
    body.append(f"<dl>{''.join(facts)}</dl>")
    body.append(f"<p>{_join(page.intro, view, _html)}</p>")
    body.append(f"<h2>{esc(text['governor'])}</h2><p>{_html(page.governor, view)}</p>")
    body.append(f'<h2>{esc(text["towns"])}</h2><ul class="index">')
    for burg, line in page.towns:
        body.append(
            f"<li>{_html((burg,), view)} "
            f'<span class="meta">({esc(_meta(view, view.records[burg], language))})</span>. '
            f"{_html(line, view)}</li>"
        )
    body.append("</ul>")
    body.append(f"<h2>{esc(text['mood'])}</h2>")
    body += [f"<p>{_html(s, view)}</p>" for s in page.signs]
    if view.ways:
        body.append(html_ways(text["way"], view.ways, view.everyone, language, False))
    if not players:
        body.append(f"<h2>{esc(text['hooks'])}</h2><ul>")
        body += [f"<li>{_html(s, view)}</li>" for s in page.hooks]
        body.append("</ul>")
    return _document(page.full_name, language, "\n".join(body))


def _markdown_page(view: ProvinceView, language: Language, players: bool) -> str:
    page, text = view.page, LABELS[language]
    out = [
        f"[{escape(TEXT[language]['back'])}]({file_name(INDEX_STEM, 'markdown')})",
        "",
        f"# {escape(page.full_name)}",
        "",
    ]
    if page.form:
        out += [f"*{escape(_form(view))}*", ""]
    link = f"[{escape(view.state)}]({file_name(view.state_stem, 'markdown')})"
    out.append(f"- **{escape(text['state'])}:** {link}")
    out.append(f"- **{escape(text['seat'])}:** {_markdown((page.seat,), view)}")
    out += ["", _join(page.intro, view, _markdown), ""]
    out += [f"## {escape(text['governor'])}", "", _markdown(page.governor, view), ""]
    out += [f"## {escape(text['towns'])}", ""]
    out += [
        f"- {_markdown((burg,), view)} "
        f"({escape(_meta(view, view.records[burg], language))}). {_markdown(line, view)}"
        for burg, line in page.towns
    ]
    out += ["", f"## {escape(text['mood'])}", ""]
    for sentence in page.signs:
        out += [_markdown(sentence, view), ""]
    if view.ways:
        out += markdown_ways(text["way"], view.ways, view.everyone, language, False)
    if not players:
        out += [f"## {escape(text['hooks'])}", ""]
        out += [f"- {_markdown(s, view)}" for s in page.hooks]
    return "\n".join(out).rstrip("\n") + "\n"


def _json_page(view: ProvinceView, language: Language, players: bool) -> str:
    page = view.page
    data: dict = {
        "name": page.name,
        "fullName": page.full_name,
        "language": language.value,
        "form": page.form,
        "state": {"name": view.state, "file": file_name(view.state_stem, "json")},
        "people": page.people,
    }
    data["seat"] = page.seat
    data["introduction"] = [_plain(s, view) for s in page.intro]
    data["governor"] = {
        "name": page.governor_name,
        "invented": page.invented,
        "text": _plain(page.governor, view),
    }
    data["towns"] = [
        {
            "id": burg,
            "name": view.records[burg].name,
            "type": view.records[burg].kind,
            "people": view.records[burg].people,
            "file": file_name(view.records[burg].stem, "json"),
            "text": _plain(line, view),
        }
        for burg, line in page.towns
    ]
    data["mood"] = {"key": page.mood, "lines": [_plain(s, view) for s in page.signs]}
    if view.ways:
        data["travel"] = json_ways(view.ways, False)
    if not players:
        data["hooks"] = [_plain(s, view) for s in page.hooks]
    data["links"] = {"index": file_name(INDEX_STEM, "json")}
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def province_page(view: ProvinceView, fmt: str, language: Language, players: bool) -> str:
    """The text of the file of a province page."""
    write = {"html": _html_page, "markdown": _markdown_page, "json": _json_page}[fmt]
    return write(view, language, players)


# -- the notes of an Obsidian vault or a Foundry journal ---------------------------------------------


def province_blocks(
    view: ProvinceView, language: Language, players: bool, state_key: str, index_key: str
) -> list[Block]:
    """The blocks of the note of a province."""
    page, text = view.page, LABELS[language]

    def parts(sentences) -> list:
        found: list = []
        for sentence in sentences:
            if found:
                found.append(" ")
            found += [p if isinstance(p, str) else Ref(f"burg:{p}") for p in sentence]
        return found

    def para(sentences):
        return text_line(*parts(sentences), bullet=False)

    top = [text_line(f"{text['state']}: ", Ref(state_key))]
    if page.form:
        top.append(text_line(_form(view)))
    top.append(text_line(f"{text['seat']}: ", Ref(f"burg:{page.seat}")))
    towns = tuple(
        text_line(
            Ref(f"burg:{burg}"),
            f" ({_meta(view, view.records[burg], language)}). ",
            *parts([line]),
        )
        for burg, line in page.towns
    )
    blocks = [
        Block("", (*top, para(page.intro))),
        Block(text["governor"], (para([page.governor]),)),
        Block(text["towns"], towns),
        Block(text["mood"], tuple(para([s]) for s in page.signs)),
    ]
    for way in view.ways:
        en = language is Language.EN
        days = f"{'on foot' if en else 'a pie'} {way.foot}, "
        days += f"{'on horse' if en else 'a caballo'} {way.horse}"
        if way.foot == "-":
            days = f"{'by ship' if en else 'en barco'} {way.ship}"
        line = text_line(Ref(f"burg:{way.end}"), f": {way.distance}; {days}")
        blocks.append(Block(text["way"], (line,)))
    if not players:
        lines = tuple(text_line(*parts([s])) for s in page.hooks)
        blocks.append(Block(text["hooks"], lines, secret=True))
    return blocks
