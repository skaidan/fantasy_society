"""Encounter tables: who and what can be met in the streets by day and by night, and on the roads.

Each table has one entry for each face of a die that fits the size of the settlement. Two to four
entries of a table name a thing of the same sheet (a person, faction, place, notice, law, dish,
good, faith, festival, event, place around or hazard of a season); the rest are generic rows that
fit the place, its districts, wealth, crime, siting and biome. At most a quarter of a table is
dangerous. The tables are for the game master: the players' copy has none. ``docs/ENCOUNTERS.md``
has the design; the rows are in ``day``, ``night``, ``roads`` and ``ties``. All of it is original.

Everything random comes from ``derived_rng(seed, "encounters:<type>")``, after the faith.
"""

from __future__ import annotations

import random
import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from ..dice import derived_rng
from ..i18n import (
    Language,
    LocalizedText,
    contract_es,
    district_name,
    euphony_es,
    town_es,
    upper_first,
    with_article_es,
)
from ..laws import law_tags
from ..models import Encounter, Encounters, EncounterTable, Settlement, SettlementType
from ..places.districts import ROLLED, flavour_of
from ..report import Item, Items, Section
from ..trade.prices import CRIME, WEALTH
from ..weather.build import climate_of
from ..world import using_towns_of, world_towns
from .day import DAY
from .night import NIGHT
from .roads import ROAD
from .ties import DAY as DAY_TIES
from .ties import NIGHT as NIGHT_TIES
from .ties import ROAD as ROAD_TIES

HEADING = {Language.EN: "ENCOUNTERS", Language.ES: "ENCUENTROS"}

TABLES = ("day", "night", "road")

LABELS = {
    Language.EN: {"day": "Streets by day", "night": "Streets by night", "road": "Roads around"},
    Language.ES: {"day": "Calles de día", "night": "Calles de noche", "road": "Caminos cercanos"},
}

TONES = {
    "harmless": ("harmless", "tranquilo"),
    "odd": ("odd", "raro"),
    "trouble": ("trouble", "problema"),
    "danger": ("danger", "peligro"),
}

_TONE = {"h": "harmless", "o": "odd", "t": "trouble", "d": "danger"}

T = SettlementType

DICE = {T.VILLAGE: 6, T.TRADING_POST: 8, T.FORTIFICATION: 8, T.VILLA: 10, T.CITY: 12,
        T.CAPITAL: 20}  # fmt: skip

TIES_LEAST, TIES_MOST = 2, 4

BLOCKS = {"day": DAY, "night": NIGHT, "road": ROAD}
TIE_BLOCKS = {"day": DAY_TIES, "night": NIGHT_TIES, "road": ROAD_TIES}

_SLOT = re.compile(r"\{([A-Za-z_]+)\}")


@dataclass(frozen=True)
class Row:
    tone: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    district: tuple[str, ...]  # what one district must be
    both: bool  # a road row for the surface and under it
    en: str
    es: str


@cache
def rows(block: str) -> tuple[Row, ...]:
    found = []
    for line in block.strip().splitlines():
        first, en, es = (part.strip() for part in line.split(" || "))
        tone, *tokens = first.split()
        district: list[str] = []
        need: list[tuple[str, ...]] = []
        for token in tokens:
            if token.startswith("d:"):
                # "d:craftsman|d:industrial" is one district of either kind
                district.append(token.replace("d:", ""))
            elif token not in ("-", "both") and not token.startswith("!"):
                need.append(tuple(token.split("|")))
        avoid = tuple(t[1:] for t in tokens if t.startswith("!"))
        found.append(
            Row(_TONE[tone], tuple(need), avoid, tuple(district), "both" in tokens, en, es)
        )
    return tuple(found)


def _fill(template: str, slots: dict[str, str]) -> str:
    return _SLOT.sub(lambda m: slots[m.group(1)], template)


def fits(row: Row, tags: frozenset[str]) -> bool:
    return all(any(t in tags for t in group) for group in row.need) and not any(
        t in tags for t in row.avoid
    )


def tags_of(s: Settlement) -> frozenset[str]:
    """Everything true of the place that a row may ask for."""
    climate = climate_of(s)
    tags = set(climate.tags) - {"rich", "poor", "lawless", "quiet", "watch", "noenf"}
    if "walls" in law_tags(s):
        tags.add("walls")
    if tags & {"coast", "port", "island", "river"}:
        tags.add("water")
    if climate.year == "wet":
        tags.add("wet")
    crime = CRIME.get(s.crime_rate.label, 1.0)
    if crime != 1.0:
        tags.add("lawless" if crime > 1.0 else "quiet")
    wealth = WEALTH.get(s.wealth.label, 1.0)
    if wealth >= 1.12:
        tags.add("rich")
    elif wealth <= 0.9:
        tags.add("poor")
    tags.add("noenf" if s.law_enforcement.label == "None" else "watch")
    return frozenset(tags)


def district_tags(s: Settlement) -> list[frozenset[str]]:
    return [frozenset((flavour_of(d), d.character.lower())) for d in s.districts]


@dataclass(frozen=True)
class Thing:
    """Something of the sheet that an entry can name."""

    kind: str  # the block of rows it is told with
    x: tuple[str, str]
    extra: tuple[tuple[str, tuple[str, str]], ...] = ()


def _lower_article(name: str) -> str:
    """The article of a name mid-sentence ("the Old Stones", "las Piedras Viejas")."""
    article, space, rest = name.partition(" ")
    if article in ("The", "El", "La", "Los", "Las") and space:
        return f"{article.lower()} {rest}"
    return name


class _Writer:
    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.rng: random.Random = derived_rng(
            s.seed if s.seed is not None else 0, f"encounters:{s.settlement_type.value}"
        )
        self.tags = tags_of(s)
        self.districts = district_tags(s)
        self.visits = [0] * len(self.districts)
        self.used: set[str] = set()  # rows already told
        self.named: set[tuple[str, str]] = set()  # things already named
        self.towns = (s.name, *world_towns(s.world))

    # -- the words -----------------------------------------------------------------------------

    def name(self, text: LocalizedText) -> tuple[str, str]:
        """A name of the sheet in the middle of a sentence."""
        en, es = (t if t.startswith(self.towns) else _lower_article(t) for t in (text.en, text.es))
        return en, es

    def common(self, text: LocalizedText) -> tuple[str, str]:
        """A common noun of the sheet (a dish, a good), without its capital."""
        en, es = (
            t if t.startswith(self.towns) else t[:1].lower() + t[1:] for t in (text.en, text.es)
        )
        return en, es

    def district_words(self, index: int) -> tuple[str, str]:
        d = self.s.districts[index]
        en, es = district_name(d, Language.EN), district_name(d, Language.ES)
        if d.id is None and d.name in ROLLED:
            return f"in the {en}", f"en {ROLLED[d.name][1].lower()} {es}"
        return f"in {en}", f"en {es}"

    def text(self, en: str, es: str, slots: dict[str, tuple[str, str]]) -> LocalizedText:
        name = self.s.name
        found = [{"town": name}, {"town": name}]
        for slot, pair in slots.items():
            for i in (0, 1):
                found[i][slot] = pair[i]
        a, b = (_fill(t, d) for t, d in zip((en, es), found, strict=True))
        return LocalizedText(upper_first(a), upper_first(euphony_es(contract_es(b))))

    # -- the ties ------------------------------------------------------------------------------

    def things(self, table: str) -> dict[str, list[Thing]]:
        """What this table can name, by the block of rows that tells it."""
        s = self.s
        found: dict[str, list[Thing]] = {}

        def add(kind: str, x: tuple[str, str], **extra: tuple[str, str]) -> None:
            if kind in TIE_BLOCKS[table] and (kind, x[0]) not in self.named:
                found.setdefault(kind, []).append(Thing(kind, x, tuple(extra.items())))

        for p in s.society.people:
            if p.age >= 18:
                add("person", (p.name, p.name), job=(p.profession.en, p.profession.es))
        for f in s.society.factions:
            if f.public:
                add("faction", self.name(f.name))
        for place in s.notable_places:
            add("place", self.name(place.name))
        if s.notices is not None:
            for n in s.notices.items:
                kind = "notice" if s.notices.written else "word"
                add(kind, (n.title.en, n.title.es))
        for rule in s.laws.rules if s.laws is not None else []:
            add("law", (rule.law.en, rule.law.es))
        if s.food is not None:
            for dish in s.food.dishes:
                add("food", self.common(dish.name))
        if s.trade is not None:
            for good in (*s.trade.sells, *s.trade.buys):
                add("good", self.common(good.name))
        if s.faith is not None:
            add("faith", self.name(s.faith.name))
            for day in s.faith.holy_days:
                if not day.festival:
                    add("holyday", self.name(day.name))
        for festival in s.festivals:
            add("festival", self.name(festival.name))
        if s.history is not None:
            for event in s.history.events:
                add("history", (event.text.en, event.text.es))
        for place_ in s.around:
            x = self.name(place_.name)
            add("around", x)
            if place_.level != "safe":
                add("danger", x)
            if place_.category == "shrine":
                add("shrine", x)
        if s.weather is not None and "underground" not in self.tags:
            for season in s.weather.seasons:
                if season.hazard:
                    title = season.title
                    add(
                        "weather",
                        (season.hazard_text.en, season.hazard_text.es),
                        y=(title.en.lower(), title.es.lower()),
                    )
        return found

    def tie(self, table: str, thing: Thing) -> Encounter | None:
        pool = [
            r
            for r in rows(TIE_BLOCKS[table][thing.kind])
            if r.en not in self.used and fits(r, self.tags)
        ]
        if not pool:
            return None
        row = self.rng.choice(pool)
        self.used.add(row.en)
        self.named.add((thing.kind, thing.x[0]))
        en, es = thing.x
        of = town_es("de", es) if es.startswith(self.towns) else with_article_es("de", es)
        to = town_es("a", es) if es.startswith(self.towns) else with_article_es("a", es)
        slots = {"x": thing.x, "de_x": (f"of {en}", of), "a_x": (f"to {en}", to)}
        slots.update(thing.extra)
        return Encounter(
            tone=row.tone,
            text=self.text(row.en, row.es, slots),
            tie=thing.kind,
            about=LocalizedText(en, es),
        )

    def ties(self, table: str, die: int) -> list[Encounter]:
        wanted = self.rng.randint(TIES_LEAST, min(TIES_MOST, die // 2))
        things = self.things(table)
        kinds = sorted(things)
        self.rng.shuffle(kinds)
        found: list[Encounter] = []
        # one of each kind before a kind is named twice
        while kinds and len(found) < wanted:
            kind = kinds.pop(0)
            pool = things[kind]
            thing = pool.pop(self.rng.randrange(len(pool)))
            if (entry := self.tie(table, thing)) is not None:
                if entry.tone == "danger" and _dangers(found) >= die // 4:
                    continue
                found.append(entry)
                if pool:
                    kinds.append(kind)
        return found

    # -- the generic rows ----------------------------------------------------------------------

    def pool(self, table: str) -> list[tuple[Row, list[int]]]:
        """The rows that fit, each with the districts it can happen in."""
        under = table == "road" and "underground" in self.tags
        found = []
        for row in rows(BLOCKS[table]):
            if row.en in self.used or not fits(row, self.tags):
                continue
            if under and not (row.both or ("underground",) in row.need):
                continue
            where = [
                i
                for i, tags in enumerate(self.districts)
                if all(any(t in tags for t in group.split("|")) for group in row.district)
            ]
            if row.district and not where:
                continue
            found.append((row, where if row.district else []))
        return found

    def generic(self, table: str, count: int, dangers: int) -> list[Encounter]:
        pool = self.pool(table)
        found: list[Encounter] = []
        while pool and len(found) < count:
            weights = [3 if r.district else 2 if r.need else 1 for r, _ in pool]
            row, where = pool.pop(self.rng.choices(range(len(pool)), weights)[0])
            if row.tone == "danger":
                if dangers <= 0:
                    continue
                dangers -= 1
            slots = {}
            district = None
            if where:
                least = min(self.visits[i] for i in where)
                district = self.rng.choice([i for i in where if self.visits[i] == least])
                self.visits[district] += 1
                slots["In_d"] = self.district_words(district)
            self.used.add(row.en)
            found.append(
                Encounter(tone=row.tone, text=self.text(row.en, row.es, slots), district=district)
            )
        return found

    # -- the whole -----------------------------------------------------------------------------

    def table(self, table: str) -> EncounterTable:
        die = DICE[self.s.settlement_type]
        entries = self.ties(table, die)
        entries += self.generic(table, die - len(entries), die // 4 - _dangers(entries))
        self.rng.shuffle(entries)
        return EncounterTable(die=die, entries=entries)

    def build(self) -> Encounters:
        return Encounters(*(self.table(t) for t in TABLES))


def _dangers(entries: Sequence[Encounter]) -> int:
    return sum(e.tone == "danger" for e in entries)


def build_encounters(s: Settlement) -> Encounters:
    """The encounter tables of a finished settlement, after its faith."""
    with using_towns_of(s):
        return _Writer(s).build()


# -- the sections ------------------------------------------------------------------------------


def encounter_tables(s: Settlement, language: Language) -> list[tuple[str, tuple[str, ...]]]:
    """The three tables as (label with its die, one line for each face)."""
    tables = s.encounters
    assert tables is not None
    column = 0 if language is Language.EN else 1
    found = []
    for name in TABLES:
        table: EncounterTable = getattr(tables, name)
        lines = tuple(
            f"{face} ({TONES[e.tone][column]}): {e.text.get(language)}"
            for face, e in enumerate(table.entries, 1)
        )
        found.append((f"{LABELS[language][name]} (d{table.die})", lines))
    return found


def encounters_report_section(
    s: Settlement, language: Language, *, players: bool = False
) -> Section | None:
    """The section of the full report; the tables are for the game master only."""
    if players or s.encounters is None:
        return None
    blocks = tuple(
        Items(tuple(Item(x) for x in lines), label, "colon")
        for label, lines in encounter_tables(s, language)
    )
    return Section(HEADING[language], blocks)
