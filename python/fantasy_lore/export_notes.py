"""A settlement as a set of linked notes: the one content that the Obsidian and Foundry exports write.

``build_notes`` makes one ``Note`` for the settlement and one for each person, public faction and
notable place (and, for the game master's copy, each hidden faction). A note is a list of blocks;
a line of a block is a list of parts, each a plain string, a ``Ref`` to another note (by key) or
a ``Url``. Nothing here draws dice or writes a format: the text comes from the report and the
paragraphs of the lore, and the secrets are only built when ``players`` is false, so a players'
copy cannot leak them.
"""

from collections import Counter
from dataclasses import dataclass, replace

from .faction_lore import FULL_HEADING as FACTION_HEADING
from .faction_lore import (
    KIND_LABEL,
    KIND_PHRASE,
    TIES_HEADING,
    faction_paragraph,
    known_relations,
    public_factions,
)
from .formatting import settlement_report
from .i18n import Language, district_name, translate
from .models import Faction, Person, Relation, Settlement
from .report import Fields, Items, Lore, Source, lore_groups, master_parts
from .society_lore import (
    FULL_HEADING as PEOPLE_HEADING,
)
from .society_lore import (
    KINSHIP_WORD,
    ROLE_NAME,
    STANDING_NAME,
    person_paragraph,
)

SETTLEMENT = "settlement"
PERSON = "person"
FACTION = "faction"
PLACE = "place"

LABELS = {
    Language.EN: {
        "people": "People", "factions": "Factions", "places": "Notable places",
        "master": "For the game master", "hidden": "Hidden factions",
        "profession": "Profession", "role": "Role", "age": "Age", "family": "Family",
        "district": "District", "place": "Place", "leader": "Leader", "members": "Members",
        "influence": "Influence", "kind": "Kind", "goal": "Aim", "bonds": "Bonds",
        "secret": "Secret", "owner": "Run by", "plan": "Plan", "settlement": "Settlement",
        "belongs": "Belongs to", "relatives": "Relatives", "secret_bonds": "Secret bonds", "hidden_tag": "hidden",
        "of5": "{n} of 5", "years": "years", "woman": "woman", "man": "man", "trait": "Trait",
        "wants": "Wants", "story": "Story", "stands": "Stands in",
    },
    Language.ES: {
        "people": "Gente", "factions": "Facciones", "places": "Lugares destacados",
        "master": "Para el máster", "hidden": "Facciones ocultas",
        "profession": "Profesión", "role": "Cargo", "age": "Edad", "family": "Familia",
        "district": "Distrito", "place": "Lugar", "leader": "Líder", "members": "Miembros",
        "influence": "Influencia", "kind": "Tipo", "goal": "Objetivo", "bonds": "Vínculos",
        "secret": "Secreto", "owner": "A cargo", "plan": "Plano", "settlement": "Asentamiento",
        "belongs": "Pertenece a", "relatives": "Parientes", "secret_bonds": "Vínculos secretos", "hidden_tag": "oculta",
        "of5": "{n} de 5", "years": "años", "woman": "mujer", "man": "hombre", "trait": "Rasgo",
        "wants": "Quiere", "story": "Historia", "stands": "En",
    },
}  # fmt: skip


@dataclass(frozen=True)
class Ref:
    """A link to another note of the set, by its key; ``label`` replaces the note's title."""

    key: str
    label: str | None = None


@dataclass(frozen=True)
class Url:
    label: str
    url: str


Part = str | Ref | Url


@dataclass(frozen=True)
class Line:
    """One line of a block: ``bullet`` makes it a list item; ``sub`` are lines nested under it."""

    parts: tuple[Part, ...]
    bullet: bool = True
    sub: tuple["Line", ...] = ()


def text_line(*parts: Part, bullet: bool = True) -> Line:
    return Line(tuple(parts), bullet)


@dataclass(frozen=True)
class Block:
    """A heading (empty for none) and its lines; ``secret`` blocks are for the game master."""

    heading: str
    lines: tuple[Line, ...]
    secret: bool = False


@dataclass(frozen=True)
class Note:
    key: str
    kind: str
    title: str
    blocks: tuple[Block, ...]
    tags: tuple[str, ...] = ()
    secret: bool = False  # the whole note is for the game master


@dataclass(frozen=True)
class NoteSet:
    language: Language
    players: bool
    notes: tuple[Note, ...]  # the settlement first, then people, factions, places

    def by_key(self) -> dict[str, Note]:
        return {n.key: n for n in self.notes}


def _paras(text: str, secret: bool = False, heading: str = "") -> Block:
    """A text of the lore as paragraphs (a list stays a list)."""
    lines: list[Line] = []
    for kind, group in lore_groups(text):
        if kind == "list":
            lines += [text_line(g) for g in group]
        else:
            lines.append(text_line("\n".join(group), bullet=False))
    return Block(heading, tuple(lines), secret)


def _fact(label: str, *parts: Part) -> Line:
    return text_line(f"{label}: ", *parts)


def person_key(person: Person) -> str:
    return f"person:{person.id}"


def faction_key(faction: Faction) -> str:
    return f"faction:{faction.id}"


def place_key(index: int) -> str:
    return f"place:{index}"


def _end(s: Settlement, kind: str, ident: str) -> Part:
    return Ref(person_key_of(ident) if kind == "person" else f"faction:{ident}")


def person_key_of(ident: str) -> str:
    return f"person:{ident}"


def _relation_line(s: Settlement, r: Relation, mine: tuple[str, str], language: Language) -> Line:
    """A bond seen from one end: its kind, who is at the other end, and why."""
    other = (
        (r.target, r.target_type)
        if (r.source, r.source_type) == mine
        else (r.source, r.source_type)
    )
    label = KIND_LABEL[language][r.kind]
    return text_line(f"{label}: ", _end(s, other[1], other[0]), f". {r.reason.get(language)}")


def _bonds(
    s: Settlement, relations: list[Relation], mine: tuple[str, str], lang: Language
) -> list[Line]:
    return [
        _relation_line(s, r, mine, lang)
        for r in relations
        if mine in ((r.source, r.source_type), (r.target, r.target_type))
    ]


def _faction_kind(faction: Faction, language: Language) -> str:
    return KIND_PHRASE[language][faction.kind].split(" ", 1)[1]


def _person_note(
    s: Settlement, index: int, language: Language, players: bool, known: list[Relation]
) -> Note:
    p = s.society.people[index]
    lab = LABELS[language]
    sex = lab["woman"] if p.gender == "f" else lab["man"]
    facts: list[Line] = [
        _fact(lab["profession"], p.profession.get(language)),
        _fact(lab["role"], ROLE_NAME[language][p.role]),
        _fact(lab["age"], f"{p.age} {lab['years']} ({sex})"),
    ]
    if p.place is not None:
        facts.append(_fact(lab["place"], Ref(place_key(p.place))))
    if p.district is not None:
        facts.append(_fact(lab["district"], district_name(s.districts[p.district], language)))
    family = next(f for f in s.society.families if f.id == p.family)
    kin = [
        text_line(
            Ref(person_key_of(m.person)) if m.person and m.person != p.id else m.name,
            f", {KINSHIP_WORD[language][m.kinship][1 if m.gender == 'f' else 0]}",
        )
        for m in family.members
        if m.person != p.id
    ]
    facts.append(
        _fact(lab["family"], f"{family.surname} ({STANDING_NAME[language][family.standing]})")
    )
    belongs: list[Line] = []
    for f in public_factions(s):
        if f.leader == p.id:
            belongs.append(text_line(Ref(faction_key(f)), f" ({lab['leader'].lower()})"))
        elif p.id in f.members:
            belongs.append(text_line(Ref(faction_key(f))))
    blocks = [
        Block("", tuple(facts)),
        _paras(person_paragraph(s, index, language)),
    ]
    if kin:
        blocks.append(Block(lab["relatives"], tuple(kin)))
    if belongs:
        blocks.append(Block(lab["belongs"], tuple(belongs)))
    bonds = _bonds(s, known, (p.id, "person"), language)
    if bonds:
        blocks.append(Block(lab["bonds"], tuple(bonds)))
    if not players:
        secret = [text_line(_up(p.secret.get(language)) + ".", bullet=False)]
        hidden = [
            text_line(
                Ref(faction_key(f)), f" ({lab['leader'].lower()})" if f.leader == p.id else ""
            )
            for f in s.society.factions
            if not f.public and (f.leader == p.id or p.id in f.members)
        ]
        secret_rel = _bonds(
            s, [r for r in s.society.relations if not r.known], (p.id, "person"), language
        )
        blocks.append(Block(lab["secret"], tuple(secret), True))
        if hidden:
            blocks.append(Block(lab["hidden"], tuple(hidden), True))
        if secret_rel:
            blocks.append(Block(lab["secret_bonds"], tuple(secret_rel), True))
    return Note(person_key(p), PERSON, p.name, tuple(blocks), ("person", p.role))


def _up(text: str) -> str:
    return text[:1].upper() + text[1:]


def _faction_note(
    s: Settlement,
    faction: Faction,
    index: int,
    language: Language,
    known: list[Relation],
    used: Counter[str],
) -> Note:
    lab = LABELS[language]
    people = {p.id: p for p in s.society.people}
    title = faction.name.get(language)
    facts = [
        _fact(lab["kind"], _faction_kind(faction, language)),
        _fact(lab["influence"], lab["of5"].format(n=faction.influence)),
        _fact(lab["leader"], Ref(person_key_of(faction.leader))),
    ]
    members = [text_line(Ref(person_key_of(m))) for m in faction.members if m in people]
    if faction.public:
        blocks = [
            Block("", tuple(facts)),
            _paras(faction_paragraph(s, faction, index, language, used)),
        ]
        if members:
            blocks.append(Block(lab["members"], tuple(members)))
        bonds = _bonds(s, known, (faction.id, "faction"), language)
        if bonds:
            blocks.append(Block(lab["bonds"], tuple(bonds)))
        return Note(faction_key(faction), FACTION, title, tuple(blocks), ("faction",))
    # a hidden faction: all of it is for the game master
    facts.append(_fact(lab["goal"], faction.goal.get(language)))
    blocks = [Block("", tuple(facts), True)]
    if members:
        blocks.append(Block(lab["members"], tuple(members), True))
    secret = _bonds(
        s, [r for r in s.society.relations if not r.known], (faction.id, "faction"), language
    )
    if secret:
        blocks.append(Block(lab["secret_bonds"], tuple(secret), True))
    return Note(faction_key(faction), FACTION, title, tuple(blocks), ("faction", "secret"), True)


def _place_note(s: Settlement, index: int, language: Language) -> Note:
    place = s.notable_places[index]
    lab = LABELS[language]
    kind = translate(place.kind, language, place.group)
    facts = [_fact(lab["kind"], kind)]
    if place.district is not None:
        facts.append(_fact(lab["district"], district_name(s.districts[place.district], language)))
    owners = [
        text_line(Ref(person_key(p)), f", {p.profession.get(language)}")
        for p in s.society.people
        if p.place == index
    ]
    blocks = [
        Block("", tuple(facts)),
        Block(
            "",
            (
                text_line(place.trait.get(language), bullet=False),
                text_line(place.story.get(language), bullet=False),
            ),
        ),
    ]
    if owners:
        blocks.append(Block(lab["owner"], tuple(owners)))
    if place.plan is not None:
        blocks.append(
            Block("", (text_line(Url(translate("Plan", language), place.plan), bullet=False),))
        )
    return Note(
        place_key(index), PLACE, place.name.get(language), tuple(blocks), ("place", place.group)
    )


def _report_blocks(s: Settlement, language: Language, players: bool) -> list[Block]:
    """The sections of the report that are not told in a note of their own."""
    report = settlement_report(s, language, players=players)
    own = {
        *PEOPLE_HEADING[language],
        translate("NOTABLE PLACES", language),
        *_faction_headings(language),
    }
    blocks: list[Block] = []
    for section in report.sections:
        if section.title in own:
            continue
        lines: list[Line] = []
        title = section.title
        for block in section.blocks:
            if isinstance(block, Fields):
                lines += [text_line(f"{k}: {v}") for k, v in block.rows]
            elif isinstance(block, Items):
                if block.label is not None and block.heading != "none":
                    if block.items or block.empty is None:
                        lines.append(text_line(block.label + ":", bullet=False))
                    else:
                        lines.append(text_line(f"{block.label}: {block.empty}"))
                for item in block.items:
                    sub = tuple(text_line(d) for d in item.details)
                    if item.plan is not None:
                        sub += (text_line(Url(item.plan[0], item.plan[1])),)
                    lines.append(Line((item.text,), True, sub))
            elif isinstance(block, Source):
                lines.append(text_line(f"{block.label}: ", Url(block.url, block.url)))
            elif isinstance(block, Lore):
                if lines:
                    blocks.append(Block(title, tuple(lines)))
                    title = ""
                    lines = []
                blocks.append(_paras(block.narrative, heading=title))
                title = ""
                if block.master:
                    heading, rest = master_parts(block.master)
                    blocks.append(_paras(rest, True, heading.rstrip(":")))
        if lines:
            blocks.append(Block(title, tuple(lines)))
    return blocks


def _faction_headings(language: Language) -> tuple[str, ...]:
    return (*FACTION_HEADING[language], TIES_HEADING[language])


def build_notes(settlement: Settlement, language: Language, *, players: bool = False) -> NoteSet:
    """The notes of one settlement in one language (see the module text)."""
    s = settlement
    lab = LABELS[language]
    known = known_relations(s)
    people = s.society.people
    public = public_factions(s)
    hidden = [] if players else [f for f in s.society.factions if not f.public]
    notes: list[Note] = []

    index_blocks: list[Block] = []
    if people:
        index_blocks.append(
            Block(
                lab["people"],
                tuple(
                    text_line(Ref(person_key(p)), f", {p.profession.get(language)}") for p in people
                ),
            )
        )
    if public:
        index_blocks.append(
            Block(lab["factions"], tuple(text_line(Ref(faction_key(f))) for f in public))
        )
    if s.notable_places:
        index_blocks.append(
            Block(
                lab["places"],
                tuple(text_line(Ref(place_key(i))) for i in range(len(s.notable_places))),
            )
        )
    if hidden:
        index_blocks.append(
            Block(lab["hidden"], tuple(text_line(Ref(faction_key(f))) for f in hidden), True)
        )
    report = settlement_report(s, language, players=players)
    notes.append(
        Note(
            "settlement",
            SETTLEMENT,
            s.name,
            tuple(_report_blocks(s, language, players) + index_blocks),
            ("settlement", report.kind),
        )
    )
    notes += [_person_note(s, i, language, players, known) for i in range(len(people))]
    used: Counter[str] = Counter()
    notes += [_faction_note(s, f, i, language, known, used) for i, f in enumerate(public)]
    notes += [_faction_note(s, f, 0, language, known, used) for f in hidden]
    notes += [_place_note(s, i, language) for i in range(len(s.notable_places))]
    back = _fact(lab["settlement"], Ref("settlement"))
    notes = [notes[0]] + [
        replace(n, blocks=(replace(n.blocks[0], lines=(back, *n.blocks[0].lines)), *n.blocks[1:]))
        for n in notes[1:]
    ]
    # what is for the game master comes last in every note
    notes = [replace(n, blocks=tuple(sorted(n.blocks, key=lambda b: b.secret))) for n in notes]
    return NoteSet(language, players, tuple(notes))


def note_heads(
    settlement: Settlement, language: Language, *, players: bool = False
) -> tuple[tuple[str, str, str], ...]:
    """The ``(key, kind, title)`` of every note ``build_notes`` makes, in its order, without
    building the text: what a link from another settlement needs to know."""
    s = settlement
    public = public_factions(s)
    hidden = [] if players else [f for f in s.society.factions if not f.public]
    return (
        ("settlement", SETTLEMENT, s.name),
        *((person_key(p), PERSON, p.name) for p in s.society.people),
        *((faction_key(f), FACTION, f.name.get(language)) for f in (*public, *hidden)),
        *((place_key(i), PLACE, p.name.get(language)) for i, p in enumerate(s.notable_places)),
    )
