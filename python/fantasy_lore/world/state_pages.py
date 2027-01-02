"""The pages of the states of a whole-world run (``history.state`` writes their texts)."""

import json
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Protocol

from ..export import Block, Ref, esc, escape, text_line
from ..history import BurgFacts, StatePage, StateTeller
from ..history.state import Moment, Sentence
from ..i18n import Language, upper_first
from .history import WorldChronicle
from .pages import (
    INDEX_STEM,
    TEXT,
    History,
    Record,
    StateGroup,
    _document,
    file_name,
    html_ways,
    json_ways,
    markdown_ways,
    state_lines,
)
from .travel_pages import NEIGHBOURS, Way, neighbour_ways

LABELS = {
    Language.EN: {
        "history": "History", "provinces": "Its provinces", "towns": "Its towns", "today": "Today",
        "hooks": "Hooks for the game master", "line": "History of the state",
        "founded": "founded in {year}", "unrecorded": "founding not recorded",
    },
    Language.ES: {
        "history": "Historia", "provinces": "Sus provincias", "towns": "Sus poblaciones", "today": "Hoy",
        "hooks": "Ganchos para quien dirige", "line": "Historia del estado",
        "founded": "fundado en {year}", "unrecorded": "sin fecha de fundación",
    },
}  # fmt: skip


class Linked(Protocol):
    """A page whose sentences link to burgs."""

    records: dict[int, Record]


@dataclass
class StateView:
    """A state page ready to be written."""

    page: StatePage
    stem: str
    form: str
    records: dict[int, Record]
    # the ways from its capital to those of its neighbours, and every record of the run
    ways: list[Way]
    everyone: dict[int, Record]
    # the pages of its provinces (name, stem), as ``province_views`` fills it
    provinces: list[tuple[str, str]] = field(default_factory=list)


def chronicles(entries: Sequence) -> dict[str, WorldChronicle]:
    """The chronicle of each state, from the profile of the folder that carries it."""
    found: dict[str, WorldChronicle] = {}
    for entry in entries:
        world = entry.profile.world
        if world is not None and world.state is not None and world.chronicle is not None:
            found.setdefault(world.state.name, world.chronicle)
    return found


def state_views(
    groups: Sequence[StateGroup], entries: Sequence, language: Language
) -> dict[str, StateView]:
    """The page of every state of the groups of a run, by the name of the state."""
    worlds = [e.profile.world for e in entries if e.profile.world is not None]
    era = next((w.calendar.era for w in worlds if w.calendar is not None), None)
    teller = StateTeller([(e.id, e.profile.seed) for e in entries], language, era)
    histories = chronicles(entries)
    views: dict[str, StateView] = {}
    taken: set[str] = set()
    everyone = {r.id: r for g in groups for p in g.provinces for r in p.records}
    for group in groups:
        if group.name is None:
            continue
        records = [r for p in group.provinces for r in p.records]
        records.sort(key=lambda r: (not r.capital, -r.people, r.name.casefold(), r.id))
        towns = [BurgFacts(r.id, r.name, r.people, r.capital, r.founded) for r in records]
        chronicle = histories.get(group.name, WorldChronicle())
        founded = chronicle.founded
        founded_text = None if founded is None else teller.years(founded)
        page = StatePage(group.name, founded, founded_text, towns=towns)
        w = group.world
        assert w is not None and w.state is not None
        faith = w.religion.name if w.religion is not None else None
        deity = w.religion.deity if w.religion is not None else None
        teller.intro(page, w.state.form, w.culture, faith, deity)
        teller.history(page, chronicle, {t.id: t for t in towns})
        teller.today(page, w.neighbours)
        teller.hooks(page, w.neighbours, chronicle.events)
        stem, n = f"state-{_slug(group.name)}", 1
        while stem in taken:
            n += 1
            stem = f"state-{_slug(group.name)}-{n}"
        taken.add(stem)
        form = upper_first(state_lines(group, language)[0])
        views[group.name] = StateView(
            page,
            stem,
            form,
            {r.id: r for r in records},
            neighbour_ways(group, language),
            everyone,
        )
    return views


def _slug(name: str) -> str:
    from .run import slug  # run imports this module

    return slug(name)


def index_line(view: StateView, language: Language) -> str:
    """ "founded in 900 of the Test Era", or that no founding is recorded."""
    text = LABELS[language]
    year = view.page.founded_text
    return text["unrecorded"] if year is None else text["founded"].format(year=year)


def index_links(views: dict[str, StateView], language: Language) -> dict[str, History]:
    """What the index says of each state page."""
    title = LABELS[language]["line"]
    return {
        name: History(v.stem, f"{title}: {name}", index_line(v, language), v.page.founded)
        for name, v in views.items()
    }


# -- the formats -----------------------------------------------------------------------------------


def _html(sentence: Sentence, view: Linked) -> str:
    return "".join(
        esc(part)
        if isinstance(part, str)
        else f'<a href="{file_name(view.records[part].stem, "html")}">'
        f"{esc(view.records[part].name)}</a>"
        for part in sentence
    )


def _markdown(sentence: Sentence, view: Linked) -> str:
    return "".join(
        escape(part)
        if isinstance(part, str)
        else f"[{escape(view.records[part].name)}]"
        f"({file_name(view.records[part].stem, 'markdown')})"
        for part in sentence
    )


def _plain(sentence: Sentence, view: Linked) -> str:
    return "".join(p if isinstance(p, str) else view.records[p].name for p in sentence)


def _join(sentences: Sequence[Sentence], view: Linked, write) -> str:
    return " ".join(write(s, view) for s in sentences)


def _html_page(view: StateView, language: Language, players: bool) -> str:
    page, text = view.page, LABELS[language]
    body = [
        f'<nav class="top"><a href="{file_name(INDEX_STEM, "html")}">'
        f"{esc(TEXT[language]['back'])}</a></nav>",
        f"<h1>{esc(page.name)}</h1>",
    ]
    if view.form:
        body.append(f'<p class="meta">{esc(view.form)}</p>')
    body.append(f"<p>{_join(page.intro, view, _html)}</p>")
    if page.eras:
        body.append(f"<h2>{esc(text['history'])}</h2>")
        if page.lead:
            body.append(f"<p>{_html(page.lead, view)}</p>")
        for heading, moments in page.eras:
            body.append(f"<h3>{esc(heading)}</h3><ul>")
            body += [
                f"<li><strong>{esc(m.when)}:</strong> {_join(m.sentences, view, _html)}</li>"
                for m in moments
            ]
            body.append("</ul>")
    if view.provinces:
        items = "".join(
            f'<li><a href="{file_name(stem, "html")}">{esc(name)}</a></li>'
            for name, stem in view.provinces
        )
        body.append(f'<h2>{esc(text["provinces"])}</h2><ul class="index">{items}</ul>')
    body.append(f'<h2>{esc(text["towns"])}</h2><ul class="index">')
    body += [f"<li>{_html((t.id,), view)}</li>" for t in page.towns]
    body.append("</ul>")
    body.append(f"<h2>{esc(text['today'])}</h2>")
    body += [f"<p>{_html(s, view)}</p>" for s in page.now]
    if view.ways:
        body.append(html_ways(NEIGHBOURS[language], view.ways, view.everyone, language, False))
    if not players:
        body.append(f"<h2>{esc(text['hooks'])}</h2><ul>")
        body += [f"<li>{_html(s, view)}</li>" for s in page.hooks]
        body.append("</ul>")
    return _document(page.name, language, "\n".join(body))


def _markdown_page(view: StateView, language: Language, players: bool) -> str:
    page, text = view.page, LABELS[language]
    out = [
        f"[{escape(TEXT[language]['back'])}]({file_name(INDEX_STEM, 'markdown')})",
        "",
        f"# {escape(page.name)}",
        "",
    ]
    if view.form:
        out += [f"*{escape(view.form)}*", ""]
    out += [_join(page.intro, view, _markdown), ""]
    if page.eras:
        out += [f"## {escape(text['history'])}", ""]
        if page.lead:
            out += [_markdown(page.lead, view), ""]
        for heading, moments in page.eras:
            out += [f"### {escape(heading)}", ""]
            out += [
                f"- **{escape(m.when)}:** {_join(m.sentences, view, _markdown)}" for m in moments
            ]
            out.append("")
    if view.provinces:
        out += [f"## {escape(text['provinces'])}", ""]
        out += [
            f"- [{escape(name)}]({file_name(stem, 'markdown')})" for name, stem in view.provinces
        ]
        out.append("")
    out += [f"## {escape(text['towns'])}", ""]
    out += [f"- {_markdown((t.id,), view)}" for t in page.towns]
    out += ["", f"## {escape(text['today'])}", ""]
    for sentence in page.now:
        out += [_markdown(sentence, view), ""]
    if view.ways:
        out += markdown_ways(NEIGHBOURS[language], view.ways, view.everyone, language, False)
    if not players:
        out += [f"## {escape(text['hooks'])}", ""]
        out += [f"- {_markdown(s, view)}" for s in page.hooks]
    return "\n".join(out).rstrip("\n") + "\n"


def _json_moment(moment: Moment, view: StateView) -> dict:
    return {
        "year": moment.year,
        "when": moment.when,
        "text": _join(moment.sentences, view, _plain),
        "towns": sorted({p for s in moment.sentences for p in s if isinstance(p, int)}),
    }


def _json_page(view: StateView, language: Language, players: bool) -> str:
    page = view.page
    data: dict = {"name": page.name, "language": language.value, "form": view.form}
    if page.founded is not None:
        data["founded"] = page.founded
    data["introduction"] = [_plain(s, view) for s in page.intro]
    if page.lead:
        data["before"] = _plain(page.lead, view)
    data["history"] = [
        {"heading": heading, "events": [_json_moment(m, view) for m in moments]}
        for heading, moments in page.eras
    ]
    data["towns"] = [
        {"id": t.id, "name": t.name, "file": file_name(view.records[t.id].stem, "json")}
        for t in page.towns
    ]
    if view.provinces:
        data["provinces"] = [
            {"name": name, "file": file_name(stem, "json")} for name, stem in view.provinces
        ]
    data["today"] = [_plain(s, view) for s in page.now]
    if view.ways:
        data["travel"] = json_ways(view.ways, False)
    if not players:
        data["hooks"] = [_plain(s, view) for s in page.hooks]
    data["links"] = {"index": file_name(INDEX_STEM, "json")}
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def state_page(view: StateView, fmt: str, language: Language, players: bool) -> str:
    """The text of the file of a state page."""
    write = {"html": _html_page, "markdown": _markdown_page, "json": _json_page}[fmt]
    return write(view, language, players)


# -- the notes of an Obsidian vault or a Foundry journal ---------------------------------------------


def note_blocks(view: StateView, language: Language, players: bool) -> list[Block]:
    """The blocks of the note of a state."""
    page, text = view.page, LABELS[language]

    def parts(sentences: Sequence[Sentence]) -> list:
        found: list = []
        for sentence in sentences:
            if found:
                found.append(" ")
            found += [p if isinstance(p, str) else Ref(f"burg:{p}") for p in sentence]
        return found

    def para(sentences: Sequence[Sentence]):
        return text_line(*parts(sentences), bullet=False)

    blocks = [Block("", (para(page.intro),))]
    if page.lead:
        blocks.append(Block(text["history"], (para([page.lead]),)))
    for heading, moments in page.eras:
        lines = tuple(text_line(f"{m.when}: ", *parts(m.sentences)) for m in moments)
        blocks.append(Block(f"{text['history']}. {heading}", lines))
    blocks.append(Block(text["today"], tuple(para([s]) for s in page.now)))
    if view.ways:
        en = language is Language.EN
        rows = []
        for way in view.ways:
            end = Ref(f"burg:{way.end}") if way.end in view.everyone else way.end_name
            days = f"{'on foot' if en else 'a pie'} {way.foot}, "
            days += f"{'on horse' if en else 'a caballo'} {way.horse}"
            if way.foot == "-":
                days = f"{'by ship' if en else 'en barco'} {way.ship}"
            rows.append(text_line(end, f": {way.distance}; {days}"))
        blocks.append(Block(NEIGHBOURS[language], tuple(rows)))
    if not players:
        lines = tuple(text_line(*parts([s])) for s in page.hooks)
        blocks.append(Block(text["hooks"], lines, secret=True))
    return blocks
