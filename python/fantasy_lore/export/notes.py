"""A settlement as a set of linked notes: the one content that the Obsidian and Foundry exports write.

``build_notes`` makes one ``Note`` for the settlement and one for each district, person, public faction and
notable place (and, for the game master's copy, each hidden faction). A note is a list of blocks;
a line of a block is a list of parts, each a plain string, a ``Ref`` to another note (by key) or
a ``Url``. Nothing here draws dice or writes a format: the text comes from the report and the
paragraphs of the lore, and the secrets are only built when ``players`` is false, so a players'
copy cannot leak them.
"""

from collections import Counter
from dataclasses import dataclass, replace

from ..around import HEADING as AROUND_HEADING
from ..around import detail_lines
from ..encounters import HEADING as ENCOUNTERS_HEADING
from ..encounters import encounter_tables
from ..factions import FULL_HEADING as FACTION_HEADING
from ..factions import (
    KIND_LABEL,
    KIND_PHRASE,
    TIES_HEADING,
    faction_paragraph,
    known_relations,
    public_factions,
)
from ..faith import HEADING as FAITH_HEADING
from ..faith import MASTER_HEADING as FAITH_MASTER
from ..faith import faith_blocks
from ..faith import master_lines as faith_master_lines
from ..food import speciality_line
from ..formatting import settlement_report
from ..glance import glance_line, glance_lines
from ..i18n import Language, district_name, translate
from ..legends import HEADING as LEGENDS_HEADING
from ..legends import SAYS, legend_of, legend_story
from ..maps import NOUNS, Noun
from ..models import Faction, Notice, Person, Relation, Settlement
from ..notices import HEADING as NOTICES_HEADING
from ..notices import signed_line, text_of, where_line
from ..pickers import settlement_key
from ..places import KIND_EN, KIND_ES, districts_with_places, flavour_of
from ..report import Fields, Items, Lore, Source, lore_groups, master_parts
from ..society import FULL_HEADING as PEOPLE_HEADING
from ..society import KINSHIP_WORD, ROLE_NAME, STANDING_NAME, person_paragraph
from ..weather import HEADING as WEATHER_HEADING
from ..weather import LABELS as WEATHER_LABELS
from ..weather import MASTER_HEADING as WEATHER_MASTER
from ..weather import master_lines, season_lines
from ..world import using_towns_of

SETTLEMENT = "settlement"

PERSON = "person"

FACTION = "faction"

PLACE = "place"

DISTRICT = "district"

WEATHER = "weather"

WEATHER_KEY = "weather"

FAITH = "faith"

FAITH_KEY = "faith"

ENCOUNTERS = "encounters"

ENCOUNTERS_KEY = "encounters"

LABELS = {
    Language.EN: {
        "glance": "At a glance", "people": "People", "factions": "Factions", "places": "Notable places",
        "master": "For the game master", "hidden": "Hidden factions",
        "profession": "Profession", "role": "Role", "age": "Age", "family": "Family",
        "district": "District", "place": "Place", "leader": "Leader", "members": "Members",
        "influence": "Influence", "kind": "Kind", "goal": "Aim", "bonds": "Bonds",
        "secret": "Secret", "owner": "Run by", "plan": "Plan", "settlement": "Settlement",
        "belongs": "Belongs to", "relatives": "Relatives", "secret_bonds": "Secret bonds", "hidden_tag": "hidden",
        "of5": "{n} of 5", "years": "years", "woman": "woman", "man": "man", "trait": "Trait",
        "wants": "Wants", "story": "Story", "stands": "Stands in",
        "districts": "Districts", "character": "Character", "population": "Population",
        "buildings": "Buildings", "present": "Present in", "inhabitants": "inhabitants",
        "legend": "Legend", "legend_truth": "The truth of the legend",
        "out_there": "What is really out there",
    },
    Language.ES: {
        "glance": "De un vistazo", "people": "Gente", "factions": "Facciones", "places": "Lugares destacados",
        "master": "Para el máster", "hidden": "Facciones ocultas",
        "profession": "Profesión", "role": "Cargo", "age": "Edad", "family": "Familia",
        "district": "Distrito", "place": "Lugar", "leader": "Líder", "members": "Miembros",
        "influence": "Influencia", "kind": "Tipo", "goal": "Objetivo", "bonds": "Vínculos",
        "secret": "Secreto", "owner": "A cargo", "plan": "Plano", "settlement": "Asentamiento",
        "belongs": "Pertenece a", "relatives": "Parientes", "secret_bonds": "Vínculos secretos", "hidden_tag": "oculta",
        "of5": "{n} de 5", "years": "años", "woman": "mujer", "man": "hombre", "trait": "Rasgo",
        "wants": "Quiere", "story": "Historia", "stands": "En",
        "districts": "Distritos", "character": "Carácter", "population": "Población",
        "buildings": "Edificios", "present": "Presente en", "inhabitants": "habitantes",
        "legend": "Leyenda", "legend_truth": "La verdad de la leyenda",
        "out_there": "Lo que hay allí de verdad",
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
    notes: tuple[Note, ...]  # the settlement first, then districts, people, factions, places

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


def around_key(index: int) -> str:
    return f"around:{index}"


def district_key(index: int) -> str:
    return f"district:{index}"


def person_districts(s: Settlement, p: Person) -> list[int]:
    """The districts the model ties a person to: where they live and where the place they run
    stands (when the two differ both are told)."""
    found = [] if p.district is None else [p.district]
    if p.place is not None:
        there = s.notable_places[p.place].district
        if there is not None and there not in found:
            found.append(there)
    return found


def faction_districts(s: Settlement, faction: Faction) -> list[int]:
    """The districts where the leader or a member of a faction lives or works, in order."""
    people = {p.id: p for p in s.society.people}
    found: list[int] = []
    for ident in (faction.leader, *faction.members):
        if ident in people:
            found += [d for d in person_districts(s, people[ident]) if d not in found]
    return sorted(found)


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
    for d in person_districts(s, p):
        facts.append(_fact(lab["district"], Ref(district_key(d))))
    family = next(f for f in s.society.families if f.id == p.family)
    kin = []
    for m in family.members:
        if m.person == p.id:
            continue
        word = KINSHIP_WORD[language][m.kinship][1 if m.gender == "f" else 0]
        # who has no note of their own has their look, voice and habit here
        told = () if m.person else glance_line(m.glance, language, players=players)
        tail = f", {word}" + (f". {told[0]}" if told else "")
        kin.append(text_line(Ref(person_key_of(m.person)) if m.person else m.name, tail))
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
    traits = glance_lines(p.glance, language, players=players)
    if traits:
        blocks.append(Block(lab["glance"], tuple(text_line(t, bullet=False) for t in traits)))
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
    where = [text_line(Ref(district_key(d))) for d in faction_districts(s, faction)]
    if faction.public:
        blocks = [
            Block("", tuple(facts)),
            _paras(faction_paragraph(s, faction, index, language, used)),
        ]
        if members:
            blocks.append(Block(lab["members"], tuple(members)))
        if where:
            blocks.append(Block(lab["present"], tuple(where)))
        bonds = _bonds(s, known, (faction.id, "faction"), language)
        if bonds:
            blocks.append(Block(lab["bonds"], tuple(bonds)))
        return Note(faction_key(faction), FACTION, title, tuple(blocks), ("faction",))
    # a hidden faction: all of it is for the game master
    facts.append(_fact(lab["goal"], faction.goal.get(language)))
    blocks = [Block("", tuple(facts), True)]
    if members:
        blocks.append(Block(lab["members"], tuple(members), True))
    if where:
        blocks.append(Block(lab["present"], tuple(where), True))
    secret = _bonds(
        s, [r for r in s.society.relations if not r.known], (faction.id, "faction"), language
    )
    if secret:
        blocks.append(Block(lab["secret_bonds"], tuple(secret), True))
    return Note(faction_key(faction), FACTION, title, tuple(blocks), ("faction", "secret"), True)


def _place_note(s: Settlement, index: int, language: Language, players: bool) -> Note:
    place = s.notable_places[index]
    lab = LABELS[language]
    kind = translate(place.kind, language, place.group)
    facts = [_fact(lab["kind"], kind)]
    if place.district is not None:
        facts.append(_fact(lab["district"], Ref(district_key(place.district))))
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
    for eatery in s.food.taverns if s.food is not None else []:
        if eatery.place == index:
            blocks.append(Block("", (text_line(speciality_line(eatery, language), bullet=False),)))
    legend = legend_of(s, index)
    if legend is not None:
        said = f"{SAYS[language]} {legend.saying.get(language)}"
        blocks.append(
            Block(
                lab["legend"],
                (
                    text_line(legend_story(legend, language), bullet=False),
                    text_line(said, bullet=False),
                ),
            )
        )
        if not players:
            blocks.append(
                Block(
                    lab["legend_truth"],
                    (text_line(legend.truth.get(language), bullet=False),),
                    True,
                )
            )
    return Note(
        place_key(index), PLACE, place.name.get(language), tuple(blocks), ("place", place.group)
    )


def _around_note(s: Settlement, index: int, language: Language, players: bool) -> Note:
    """One place around the town: where it lies, what is there and its danger; the secret is for
    the game master, and a players' copy has no note of the map's author."""
    place = s.around[index]
    if players:
        place = replace(place, note="")
    lines = tuple(text_line(line, bullet=False) for line in detail_lines(place, language))
    blocks = [Block("", lines)]
    if not players and place.secret.get(language):
        secret = text_line(place.secret.get(language), bullet=False)
        blocks.append(Block(LABELS[language]["out_there"], (secret,), True))
    return Note(
        around_key(index), PLACE, place.name.get(language), tuple(blocks), ("place", "around")
    )


def _weather_note(s: Settlement, language: Language, players: bool) -> Note:
    """The weather of the whole year; the omen and the adventure are for the game master."""
    weather = s.weather
    assert weather is not None
    year = _fact(WEATHER_LABELS[language]["year"], weather.year.get(language))
    blocks = [Block("", (replace(year, bullet=False),))]
    blocks += [
        Block(
            entry.title.get(language),
            tuple(text_line(line, bullet=False) for line in season_lines(entry, language)),
        )
        for entry in weather.seasons
    ]
    if not players:
        lines = tuple(text_line(line) for line in master_lines(s, language))
        blocks.append(Block(WEATHER_MASTER[language].capitalize(), lines, True))
    title = WEATHER_HEADING[language].capitalize()
    return Note(WEATHER_KEY, WEATHER, title, tuple(blocks), ("weather",))


def _faith_note(s: Settlement, language: Language, players: bool) -> Note:
    """The faith of the place; its secret and hook are for the game master."""
    blocks = [
        Block(label, tuple(text_line(line, bullet=False) for line in lines))
        for label, lines in faith_blocks(s, language)
    ]
    if not players:
        lines = tuple(text_line(line) for line in faith_master_lines(s, language))
        blocks.append(Block(FAITH_MASTER[language].capitalize(), lines, True))
    title = FAITH_HEADING[language].capitalize()
    return Note(FAITH_KEY, FAITH, title, tuple(blocks), ("faith",))


def _encounters_note(s: Settlement, language: Language) -> Note:
    """The three encounter tables; a players' copy has no such note."""
    blocks = [
        Block(label, tuple(text_line(line) for line in lines))
        for label, lines in encounter_tables(s, language)
    ]
    title = ENCOUNTERS_HEADING[language].capitalize()
    return Note(ENCOUNTERS_KEY, ENCOUNTERS, title, tuple(blocks), ("encounters",))


# The building types of a city profile that maps.lore has no noun for
MORE_NOUNS = {
    "common_house": Noun(
        "common house", "common houses", "casa corriente", "casas corrientes", True
    ),
    "tenement": Noun("tenement", "tenements", "vecindad", "vecindades", True),
    "temple": Noun("temple", "temples", "templo", "templos", False),
    "tavern": Noun("tavern", "taverns", "taberna", "tabernas", True),
    "inn": Noun("inn", "inns", "posada", "posadas", True),
    "warehouse": Noun("warehouse", "warehouses", "almacén", "almacenes", False),
    "mill": Noun("mill", "mills", "molino", "molinos", False),
    "forge": Noun("forge", "forges", "fragua", "fraguas", True),
    "other": Noun("other building", "other buildings", "otro edificio", "otros edificios", False),
}


def _building_line(key: str, count: int, language: Language) -> Line:
    noun = NOUNS.get(key) or MORE_NOUNS.get(key)
    if noun is None:
        name = key.replace("_", " ")
    elif language is Language.EN:
        name = noun.en if count == 1 else noun.en_pl
    else:
        name = noun.es if count == 1 else noun.es_pl
    return text_line(f"{name}: {count}")


def _district_note(
    s: Settlement, index: int, language: Language, players: bool, paragraph: str
) -> Note:
    """What the model says of a district: its kind, wealth and size, its paragraph, the places
    that stand in it, the people who live or work there and the factions whose leader or members
    do (a faction is never tied to a district by anything else)."""
    d = s.districts[index]
    lab = LABELS[language]
    kinds = KIND_EN if language is Language.EN else KIND_ES
    facts = [_fact(lab["kind"], kinds[flavour_of(d)][1])]
    if d.character != "Moderate":
        facts.append(
            _fact(lab["character"], translate(d.character, language, "district_character"))
        )
    size = translate(d.population, language, "district_population")
    if d.inhabitants is not None:
        size += f" ({d.inhabitants} {lab['inhabitants']})"
    facts.append(_fact(lab["population"], size))
    blocks = [Block("", tuple(facts)), _paras(paragraph)]
    counts = [_building_line(k, n, language) for k, n in d.buildings.items() if n]
    if counts:
        total = sum(d.buildings.values())
        blocks.append(Block(f"{lab['buildings']} ({total})", tuple(counts)))
    places = [
        text_line(Ref(place_key(i)), f", {translate(p.kind, language, p.group)}")
        for i, p in enumerate(s.notable_places)
        if p.district == index
    ]
    if places:
        blocks.append(Block(lab["places"], tuple(places)))
    people = [
        text_line(Ref(person_key(p)), f", {p.profession.get(language)}")
        for p in s.society.people
        if index in person_districts(s, p)
    ]
    if people:
        blocks.append(Block(lab["people"], tuple(people)))
    factions = [f for f in s.society.factions if index in faction_districts(s, f)]
    shown = [text_line(Ref(faction_key(f))) for f in factions if f.public]
    if shown:
        blocks.append(Block(lab["factions"], tuple(shown)))
    secret = [text_line(Ref(faction_key(f))) for f in factions if not f.public]
    if secret and not players:
        blocks.append(Block(lab["hidden"], tuple(secret), True))
    return Note(
        district_key(index),
        DISTRICT,
        district_name(d, language),
        tuple(blocks),
        ("district", flavour_of(d)),
    )


def _district_paragraphs(s: Settlement, language: Language) -> list[str]:
    with using_towns_of(s):
        return districts_with_places(s.districts, language, s.notable_places, settlement_key(s))


def _report_blocks(s: Settlement, language: Language, players: bool) -> list[Block]:
    """The sections of the report that are not told in a note of their own."""
    report = settlement_report(s, language, players=players)
    own = {
        *PEOPLE_HEADING[language],
        translate("NOTABLE PLACES", language),
        LEGENDS_HEADING[language],  # the local legends: told by the notes of the places
        *_faction_headings(language),
        translate("DISTRICTS", language),  # told by the notes of the districts
    }
    blocks: list[Block] = []
    for section in report.sections:
        if section.title == NOTICES_HEADING[language]:
            blocks.append(_notices_block(s, language))
            continue
        if section.title == AROUND_HEADING[language]:
            links = tuple(
                text_line(Ref(around_key(i)), f", {p.where.get(language)}")
                for i, p in enumerate(s.around)
            )
            blocks.append(Block(section.title, links))
            continue
        if section.title == WEATHER_HEADING[language]:
            blocks.append(Block(section.title, (text_line(Ref(WEATHER_KEY)),)))
            continue
        if section.title == FAITH_HEADING[language]:
            blocks.append(Block(section.title, (text_line(Ref(FAITH_KEY)),)))
            continue
        if section.title == ENCOUNTERS_HEADING[language]:
            blocks.append(Block(section.title, (text_line(Ref(ENCOUNTERS_KEY)),)))
            continue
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


def _poster_ref(s: Settlement, n: Notice) -> str | None:
    """The note of who posted a notice, when it has one."""
    if n.poster_kind == "person":
        return person_key_of(n.poster_id)
    if n.poster_kind == "faction":
        return f"faction:{n.poster_id}"
    if n.poster_kind == "tavern":
        for i, place in enumerate(s.notable_places):
            if place.name.en == n.signed.en:
                return place_key(i)
    return None


def _notices_block(s: Settlement, language: Language) -> Block:
    """The notice board, with a link to who posted each notice."""
    board = s.notices
    assert board is not None
    lines = [text_line(where_line(board, language), bullet=False)]
    for n in board.items:
        signed = signed_line(n, language)
        key = _poster_ref(s, n)
        parts: tuple[Part, ...] = (signed,)
        if key is not None:
            name = n.signed.get(language)
            head, _, rest = signed.partition(name)
            parts = (head, Ref(key, name), rest)
        leads = n.place.get(language)
        if leads:
            index = next(i for i, p in enumerate(s.around) if p.name.get(language) == leads)
            last = str(parts[-1])
            parts = (*parts[:-1], last.removesuffix(leads), Ref(around_key(index), leads))
        sub = (text_line(text_of(n, language)), Line(parts))
        lines.append(Line((n.title.get(language),), True, sub))
    return Block(NOTICES_HEADING[language], tuple(lines))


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
    if s.districts:
        index_blocks.append(
            Block(
                lab["districts"],
                tuple(text_line(Ref(district_key(i))) for i in range(len(s.districts))),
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
    if s.districts:
        paragraphs = _district_paragraphs(s, language)
        notes += [
            _district_note(s, i, language, players, paragraphs[i]) for i in range(len(s.districts))
        ]
    notes += [_person_note(s, i, language, players, known) for i in range(len(people))]
    used: Counter[str] = Counter()
    notes += [_faction_note(s, f, i, language, known, used) for i, f in enumerate(public)]
    notes += [_faction_note(s, f, 0, language, known, used) for f in hidden]
    notes += [_place_note(s, i, language, players) for i in range(len(s.notable_places))]
    notes += [_around_note(s, i, language, players) for i in range(len(s.around))]
    if s.weather is not None:
        notes.append(_weather_note(s, language, players))
    if s.faith is not None:
        notes.append(_faith_note(s, language, players))
    if s.encounters is not None and not players:
        notes.append(_encounters_note(s, language))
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
        *(
            (district_key(i), DISTRICT, district_name(d, language))
            for i, d in enumerate(s.districts)
        ),
        *((person_key(p), PERSON, p.name) for p in s.society.people),
        *((faction_key(f), FACTION, f.name.get(language)) for f in (*public, *hidden)),
        *((place_key(i), PLACE, p.name.get(language)) for i, p in enumerate(s.notable_places)),
        *((around_key(i), PLACE, p.name.get(language)) for i, p in enumerate(s.around)),
        *(
            [(WEATHER_KEY, WEATHER, WEATHER_HEADING[language].capitalize())]
            if s.weather is not None
            else []
        ),
        *(
            [(FAITH_KEY, FAITH, FAITH_HEADING[language].capitalize())]
            if s.faith is not None
            else []
        ),
        *(
            [(ENCOUNTERS_KEY, ENCOUNTERS, ENCOUNTERS_HEADING[language].capitalize())]
            if s.encounters is not None and not players
            else []
        ),
    )
