"""Around the town: the dangers and places within a day's travel.

Four to eight places (lairs, ruins, shrines, haunted spots, hideouts, fords...), each with a name,
where it lies, what is there and how dangerous it is. They follow the land of the settlement (its
biome, coast, river, height and cold), its crime, faith and laws. In an Azgaar world the markers
and battles of the map (``world.around``) come first. One or two places tie to the rest of the
lore (the notice board, a legend, the history, the faith, a good the town sells) and one or two
have a secret for the game master. ``docs/AROUND.md`` has the design; the pieces are in
``around_pieces``. All of it is original.

Everything random comes from ``derived_rng(seed, "around")``, after the notice board.
"""

from __future__ import annotations

import random
import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from . import around_pieces as ap
from . import notice_pieces as np
from .dice import derived_rng
from .history import kinds as history_kinds
from .i18n import (
    Language,
    LocalizedText,
    contract_es,
    euphony_es,
    upper_first,
    with_article_es,
)
from .models import AroundPlace, Notice, Settlement, SettlementType
from .notices import tags_of as notice_tags
from .report import Item, Items, Section
from .society_names import FEMININE, MASCULINE
from .trade import _article_en
from .world_around import WorldPlace
from .world_info import using_towns_of

T = SettlementType

HEADING = {Language.EN: "AROUND THE TOWN", Language.ES: "ALREDEDORES"}
MASTER_HEADING = {
    Language.EN: "WHAT IS REALLY OUT THERE",
    Language.ES: "LO QUE HAY ALLÍ DE VERDAD",
}
MASTER_NOTE = {
    Language.EN: "and what is really out there",
    Language.ES: "y lo que hay de verdad ahí fuera",
}
DANGER = {
    Language.EN: {"safe": "safe", "wary": "be wary", "deadly": "deadly"},
    Language.ES: {"safe": "seguro", "wary": "precaución", "deadly": "mortal"},
}
DANGER_LABEL = {Language.EN: "Danger", Language.ES: "Peligro"}
SAID = {
    Language.EN: 'Those who know it say: "{note}"',
    Language.ES: "Quien lo conoce dice: «{note}»",
}
# (least, most) places of a settlement, by type
COUNT = {
    T.VILLAGE: (4, 6), T.TRADING_POST: (4, 6), T.VILLA: (5, 7), T.CITY: (6, 8),
    T.CAPITAL: (6, 8), T.FORTIFICATION: (4, 6),
}  # fmt: skip
CATEGORY_WEIGHT = {
    "lair": 5, "ruin": 4, "shrine": 3, "haunted": 3, "hideout": 2, "hermit": 1, "battlefield": 1,
    "work": 2, "crossing": 1, "gallows": 1, "nature": 2,
}  # fmt: skip
CATEGORY_MOST = 2
LEVELS = ("safe", "wary", "deadly")
SECOND_TIE_CHANCE = 0.7
EXTRA_CHANCE = 0.55
SECOND_SECRET_CHANCE = 0.5
LAWLESS = frozenset({"High", "Very High", "Constant crime", "Habitual crime"})
# The kinds of the water, for the beast of the water of the notice board
WATER_LAIRS = frozenset(
    {"crab_cove", "seal_rocks", "drowned_reef", "eel_pool", "croc_shallows", "marsh_nest"}
)
# The goods that come out of a place, by the kind of that place
GOOD_KINDS = {
    "mine": ("Iron", "Copper", "Tin", "Silver", "Gold", "Coal", "Ore", "Gemstones"),
    "quarry": ("Stone", "Marble"),
    "fishing": ("Fish", "Pearls", "Blubber"),
    "salt_pans": ("Salt",),
    "woodcamp": ("Wood", "Charcoal", "Mahogany"),
}
LEGEND_CATEGORIES = ("ruin", "shrine", "haunted", "nature")
# Hours of walking of an invented place (one day is eight) and how often each
HOURS = (1, 2, 3, 4, 5, 7)
HOUR_WEIGHTS = (3, 4, 3, 3, 2, 1)
_HOURS_TEXT = {
    1: ("An hour", "A una hora"), 2: ("Two hours", "A dos horas"),
    3: ("Three hours", "A tres horas"), 4: ("Half a day", "A media jornada"),
    5: ("Half a day", "A media jornada"), 7: ("A full day", "A una jornada"),
}  # fmt: skip
# The farthest, in kilometres, that each of these words for a marker's distance is said
_KM_TEXT = (
    (4, "Under an hour", "A menos de una hora"), (7, "An hour", "A una hora"),
    (12, "Two hours", "A dos horas"), (18, "Three hours", "A tres horas"),
    (30, "Half a day", "A media jornada"), (float("inf"), "A full day", "A una jornada"),
)  # fmt: skip
# Kilometres in a unit of the map (see the reader's ``around.ts``)
_KM = {
    "km": 1.0, "mi": 1.609, "lg": 4.828, "league": 4.828, "leagues": 4.828, "vr": 1.067,
    "nmi": 1.852, "nlg": 5.556,
}  # fmt: skip
DIRECTIONS = {
    "N": ("north", "al norte"), "NE": ("north-east", "al nordeste"), "E": ("east", "al este"),
    "SE": ("south-east", "al sudeste"), "S": ("south", "al sur"),
    "SW": ("south-west", "al suroeste"), "W": ("west", "al oeste"),
    "NW": ("north-west", "al noroeste"),
}  # fmt: skip
_BY = {
    "road": (", by the road", ", por el camino"),
    "trail": (", by the trail", ", por la senda"),
    "sea": (", by sea", ", por mar"),
}
# The way to an invented place: (the land it needs, English, Spanish)
_WAYS = (
    ("coast", ", along the shore", ", por la orilla del mar"),
    ("river", ", following the river", ", siguiendo el río"),
    ("forest", ", through the woods", ", a través del bosque"),
    ("mountain", ", up the slopes", ", ladera arriba"),
    ("desert", ", over the sands", ", cruzando las arenas"),
    ("swamp", ", across the marsh", ", a través del pantano"),
    ("plains", ", across the open fields", ", a campo abierto"),
    ("farm", ", past the last fields", ", más allá de los últimos campos"),
    ("", ", by the old road", ", por el camino viejo"),
)
_SLOT = re.compile(r"\{([A-Za-z_]+)\}")
_AGREE = re.compile(r"\[([^|\[\]]*)\|([^|\[\]]*)\]")


@dataclass(frozen=True)
class Kind:
    key: str
    category: str
    level: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    noun: tuple[str, str]
    gender: str
    what: tuple[str, str]


@dataclass(frozen=True)
class Line:
    head: tuple[str, ...]
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str


def _conditions(tokens: Sequence[str]) -> tuple[tuple[tuple[str, ...], ...], tuple[str, ...]]:
    need = tuple(tuple(t.split("|")) for t in tokens if t != "-" and not t.startswith("!"))
    return need, tuple(t[1:] for t in tokens if t.startswith("!"))


def fits(piece: Kind | Line, tags: frozenset[str]) -> bool:
    return all(any(t in tags for t in group) for group in piece.need) and not any(
        t in tags for t in piece.avoid
    )


@cache
def kinds() -> tuple[Kind, ...]:
    found = []
    for row in ap.KINDS.strip().splitlines():
        head, noun, name, en, es = (part.strip() for part in row.split(" || "))
        key, category, level, *conditions = head.split()
        noun_es, gender = name.split("|")
        need, avoid = _conditions(conditions)
        found.append(Kind(key, category, level, need, avoid, (noun, noun_es), gender, (en, es)))
    return tuple(found)


@cache
def lines(block: str, heads: int = 0) -> tuple[Line, ...]:
    found = []
    for row in block.strip().splitlines():
        first, en, es = (part.strip() for part in row.split(" || "))
        tokens = first.split()
        need, avoid = _conditions(tokens[heads:])
        found.append(Line(tuple(tokens[:heads]), need, avoid, en, es))
    return tuple(found)


def tags_of(s: Settlement) -> frozenset[str]:
    """Everything true of the place that a piece may ask for."""
    tags = set(notice_tags(s))
    world = s.world
    # a burg the world says is inland has no sea
    if world is not None and world.coast is False and not world.island:
        tags.discard("coast")
    if s.crime_rate.label in LAWLESS:
        tags.add("lawless")
    if s.laws is not None and any(
        word in p.sentence.en.lower() for p in s.laws.penalties for word in ("gallows", "hang")
    ):
        tags.add("hangs")
    return frozenset(tags)


def _km(distance: float, unit: str) -> float:
    return distance * _KM.get(unit.lower(), 1.0)


def _category(marker: str) -> tuple[str, str, str, str]:
    """(category, level, line, línea) of a marker type."""
    table = {line.head[0]: line for line in lines(ap.MARKERS, 3)}
    line = table.get(marker) or table["other"]
    return line.head[1], line.head[2], line.en, line.es


def _fill(template: str, slots: dict[str, str]) -> str:
    return _SLOT.sub(lambda m: slots[m.group(1)], template)


class _Writer:
    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.tags = tags_of(s)
        self.rng: random.Random = derived_rng(s.seed if s.seed is not None else 0, "around")
        self.used: set[str] = set()  # names and lines already told

    def fresh(self, pool: Sequence[Line]) -> Line:
        left = [p for p in pool if p.en not in self.used] or list(pool)
        line = self.rng.choices(left, [3 if p.need else 1 for p in left])[0]
        self.used.add(line.en)
        return line

    def name(self, kind: Kind) -> LocalizedText:
        article = "La" if kind.gender == "f" else "El"
        while True:
            pattern = self.fresh([p for p in lines(ap.NAMES) if fits(p, self.tags)])
            adjective = self.rng.choice(lines(ap.ADJECTIVES))
            old = "viejo {person}" in pattern.es
            person = self.rng.choice(MASCULINE if old else (*MASCULINE, *FEMININE))
            text = []
            for i, template in enumerate((pattern.en, pattern.es)):
                word = adjective.en.title() if i == 0 else adjective.es
                word = _AGREE.sub(lambda m: m.group(2 if kind.gender == "f" else 1), word)
                noun = kind.noun[i] if i == 0 else upper_first(kind.noun[i])
                adj = word if i == 0 else upper_first(word)
                text.append(
                    _fill(template, {"N": noun, "El": article, "person": person, "adj": adj})
                )
            name = LocalizedText(*text)
            if name.en not in self.used:
                self.used.add(name.en)
                return name

    def way(self, kind: Kind) -> tuple[str, str]:
        wanted = {t for group in kind.need for t in group}
        found = [w for w in _WAYS if not w[0] or w[0] in self.tags]
        own = [w for w in found if w[0] in wanted]
        if own and self.rng.random() < 0.8:
            return own[0][1], own[0][2]
        if self.rng.random() < 0.35:
            return "", ""
        _, en, es = self.rng.choice(found)
        return en, es

    def danger(self, category: str, level: str) -> LocalizedText:
        pool = [
            p for p in lines(ap.DANGERS, 2) if p.head == (category, level) and fits(p, self.tags)
        ]
        line = self.fresh(pool)
        return LocalizedText(line.en, line.es)

    def place(self, kind: Kind, taken: set[str]) -> AroundPlace:
        """An invented place of a kind."""
        free = [d for d in DIRECTIONS if d not in taken]
        direction = self.rng.choice(free or list(DIRECTIONS))
        taken.add(direction)
        hours = self.rng.choices(HOURS, HOUR_WEIGHTS)[0]
        way = self.way(kind)
        where = [f"{_HOURS_TEXT[hours][i]} {DIRECTIONS[direction][i]}{way[i]}" for i in range(2)]
        what = list(kind.what)
        if self.rng.random() < EXTRA_CHANCE:
            extra = self.fresh(
                [
                    p
                    for p in lines(ap.EXTRAS, 1)
                    if p.head[0] == kind.category and fits(p, self.tags)
                ]
            )
            what = [f"{what[0]} {extra.en}", f"{what[1]} {extra.es}"]
        return AroundPlace(
            key=kind.key,
            category=kind.category,
            level=kind.level,
            name=self.name(kind),
            where=LocalizedText(*where),
            what=LocalizedText(*what),
            danger=self.danger(kind.category, kind.level),
            direction=direction,
            hours=hours,
        )

    def marker(self, place: WorldPlace) -> AroundPlace:
        """A marker or a battle of the map, told in the voice of the town."""
        category, level, en, es = _category(place.type)
        km = _km(place.distance, place.unit)
        words = next(row for row in _KM_TEXT if km <= row[0])
        by = _BY.get(place.by or "", ("", ""))
        where = [
            f"{words[1 + i]} {DIRECTIONS[place.direction][i]} "
            f"({place.distance:g} {place.unit}){by[i]}"
            for i in range(2)
        ]
        what = LocalizedText(en, es)
        tie = ""
        if place.type == "battle" and place.year is not None:
            slots = {"name": place.name, "year": str(place.year), "war": place.war or ""}
            pair = ap.TIE_WAR if place.war else ap.TIE_BATTLE
            told = [_fill(t, slots) for t in pair]
            what = LocalizedText(f"{told[0]} {en}", f"{told[1]} {es}")
            tie = "history"
        return AroundPlace(
            key=place.type,
            category=category,
            level=level,
            name=LocalizedText(place.name, place.name),
            where=LocalizedText(*where),
            what=what,
            danger=self.danger("marker", level),
            direction=place.direction,
            distance=place.distance,
            unit=place.unit,
            marker=True,
            tie=tie,
            note=place.note or "",
        )

    # -- the ties ------------------------------------------------------------------------------

    def notice_wish(self) -> tuple[Notice, list[Kind], str] | None:
        """A notice of the board that points somewhere: it, the kinds it could point at and the
        animal of a beast."""
        board = self.s.notices
        if board is None:
            return None
        found: list[tuple[Notice, list[Kind], str]] = []
        for n in board.items:
            beast = ""
            if n.key.startswith("beast_"):
                water = n.key == "beast_water"
                pool = [
                    k for k in kinds() if k.category == "lair" and (k.key in WATER_LAIRS) == water
                ]
                beast = _beast_of(n)
            elif n.key.startswith("investigate"):
                pool = [k for k in kinds() if k.category in ("haunted", "ruin")]
            else:
                continue
            pool = [k for k in pool if fits(k, self.tags)]
            if pool:
                found.append((n, pool, beast))
        found.sort(key=lambda f: not f[0].key.startswith("beast_"))
        return found[0] if found else None

    def wishes(self) -> list[tuple[str, list[Kind], object]]:
        """The ties this settlement can make: (tie, kinds that can carry it, what it is about)."""
        s = self.s
        here = {k.key: k for k in kinds() if fits(k, self.tags)}
        found: list[tuple[str, list[Kind], object]] = []
        if s.legends:
            legend = self.rng.choice(s.legends)
            pool = [k for k in here.values() if k.category in LEGEND_CATEGORIES]
            found.append(("legend", pool, s.notable_places[legend.place].name))
        fought = _fighting(s)
        if fought is not None:
            fields = [k for k in kinds() if k.key in ("old_field", "siege_works")]
            found.append(("history", [k for k in fields if k.key in here] or fields[:1], fought))
        deity = s.world.religion.deity if s.world and s.world.religion else None
        if deity or s.worship_places:
            pool = [here[k] for k in ("faith_shrine", "way_shrine", "grove") if k in here]
            found.append(("faith", pool, deity))
        for good in s.trade.sells if s.trade is not None else []:
            key = next((k for k, goods in GOOD_KINDS.items() if good.good in goods), None)
            if key in here:
                found.append(("trade", [here[key]], good.name))
                break
        self.rng.shuffle(found)
        return [f for f in found if f[1]]

    def tie_text(self, tie: str, about: object) -> LocalizedText:
        if tie == "notice":
            assert isinstance(about, Notice)
            pair = ap.TIE_NOTICE
            slots = [{"title": about.title.en}, {"title": about.title.es}]
        elif tie == "legend":
            assert isinstance(about, LocalizedText)
            pair = ap.TIE_LEGEND
            name = about.es
            if not name.startswith(("El ", "La ", "Los ", "Las ")):
                name = f"El lugar que llaman {name}"
            en = _article_en(about.en)
            if not about.en.startswith("The "):
                en = f"the place called {en}"
            slots = [
                {"place": en},
                {"de_place": with_article_es("de", name)},
            ]
        elif tie == "history":
            assert isinstance(about, LocalizedText)
            pair = ap.TIE_HISTORY
            slots = [{"when": f"({about.en})"}, {"when": f"({about.es})"}]
        elif tie == "faith":
            if about:
                pair, slots = ap.TIE_DEITY, [{"deity": str(about)}] * 2
            else:
                pair, slots = ap.TIE_FAITH, [{}, {}]
        else:
            assert isinstance(about, LocalizedText)
            pair = ap.TIE_GOOD
            slots = [{"good": about.en.lower()}, {"good": about.es.lower()}]
        texts = [_fill(t, found) for t, found in zip(pair, slots, strict=True)]
        return LocalizedText(texts[0], euphony_es(contract_es(texts[1])))

    def tie(self, place: AroundPlace, tie: str, about: object) -> None:
        place.tie = tie
        place.tie_text = self.tie_text(tie, about)

    # -- the whole -----------------------------------------------------------------------------

    def build(self) -> list[AroundPlace]:
        s = self.s
        count = self.rng.randint(*COUNT[s.settlement_type])
        world = s.world.around if s.world is not None else ()
        # the map's places come first; one is left for what is made up
        found = [self.marker(p) for p in world[: count - 1]]
        taken_keys: set[str] = set()
        taken_ways: set[str] = {p.direction for p in found}
        wanted = 1 + (self.rng.random() < SECOND_TIE_CHANCE)
        wanted -= sum(1 for p in found if p.tie)

        notice = self.notice_wish()
        wishes = self.wishes()
        if notice is not None:
            wishes.insert(0, ("notice", notice[1], notice[0]))
        for tie, pool, about in wishes:
            if wanted <= 0:
                break
            if tie == "history" and any(p.tie == "history" for p in found):
                continue
            keys = {k.key for k in pool}
            suits = {k.category for k in pool}
            place = next((p for p in found if p.marker and not p.tie and p.category in suits), None)
            if place is None:
                if len(found) >= count:
                    continue
                left = [k for k in pool if k.key in keys - taken_keys]
                if not left:
                    continue
                kind = self.rng.choice(left)
                taken_keys.add(kind.key)
                place = self.place(kind, taken_ways)
                found.append(place)
            self.tie(place, tie, about)
            if tie == "notice":
                assert isinstance(about, Notice) and notice is not None
                about.place = place.name
                if notice[2] and not place.marker:
                    beast = _beast_words(notice[2])
                    what = [t.format(beast=b) for t, b in zip(ap.NOTICE_LAIR, beast, strict=True)]
                    # instead of the kind's own line, which may speak of another animal
                    place.what = LocalizedText(*what)
            wanted -= 1

        while len(found) < count:
            pool = [
                k
                for k in kinds()
                if k.key not in taken_keys
                and fits(k, self.tags)
                and sum(p.category == k.category for p in found) < CATEGORY_MOST
            ]
            if not pool:
                break
            categories = sorted({k.category for k in pool})
            # every land has something that bites
            if "lair" in categories and not any(p.category == "lair" for p in found):
                category = "lair"
            else:
                category = self.rng.choices(categories, [CATEGORY_WEIGHT[c] for c in categories])[0]
            choices = [k for k in pool if k.category == category]
            # the dogs gone wild are for a land with nothing else that bites
            choices = [k for k in choices if k.key != "dog_quarry"] or choices
            kind = self.rng.choice(choices)
            taken_keys.add(kind.key)
            found.append(self.place(kind, taken_ways))
        self.secrets(found)
        return found

    def secrets(self, found: list[AroundPlace]) -> None:
        count = 1 + (self.rng.random() < SECOND_SECRET_CHANCE)
        order = list(found)
        self.rng.shuffle(order)
        order.sort(key=lambda p: p.level == "safe")
        for place in order[:count]:
            heads = [place.category, "marker"] if place.marker else [place.category]
            pool = [p for p in lines(ap.SECRETS, 1) if p.head[0] in heads and fits(p, self.tags)]
            if pool:
                line = self.fresh(pool)
                place.secret = LocalizedText(line.en, line.es)


def _beast_words(key: str) -> tuple[str, str]:
    for block in (np.BEASTS, np.WATER_BEASTS):
        for row in block.strip().splitlines():
            _, en, es = (part.strip() for part in row.split(" || "))
            if en == key:
                return en, es
    raise KeyError(key)


def _beast_of(notice: Notice) -> str:
    """The animal (in English) that the text of a beast notice speaks of, else nothing."""
    text = notice.text.en.lower()
    for block in (np.BEASTS, np.WATER_BEASTS):
        for row in block.strip().splitlines():
            en = row.split(" || ")[1].strip()
            if en in text:
                return en
    return ""


def _fighting(s: Settlement) -> LocalizedText | None:
    """When the town's history last tells of a fight (not one of the map's far battles)."""
    if s.history is None:
        return None
    themes = {k.key: k.theme for k in history_kinds()}
    for event in reversed(s.history.events):
        if not event.world and themes.get(event.key) in ("war", "siege"):
            when = event.when
            return LocalizedText(
                when.en[:1].lower() + when.en[1:], when.es[:1].lower() + when.es[1:]
            )
    return None


def build_around(s: Settlement) -> list[AroundPlace]:
    """The places around a finished settlement, after its notice board."""
    with using_towns_of(s):
        return _Writer(s).build()


# -- the sections ------------------------------------------------------------------------------


def detail_lines(place: AroundPlace, language: Language) -> tuple[str, ...]:
    """Where it lies, what is there (with what the map and the lore say) and the danger."""
    what = [place.what.get(language)]
    if place.note:
        what.append(SAID[language].format(note=place.note))
    if place.tie_text.get(language):
        what.append(place.tie_text.get(language))
    level = DANGER[language][place.level]
    return (
        f"{place.where.get(language)}.",
        " ".join(what),
        f"{DANGER_LABEL[language]}: {level}. {place.danger.get(language)}",
    )


def around_report_section(
    s: Settlement, language: Language, *, players: bool = False
) -> Section | None:
    """The section of the full report; the players' copy has no note of the map's author."""
    if not s.around:
        return None
    items = []
    for place in s.around:
        shown = place
        if players and place.note:
            shown = AroundPlace(**{**vars(place), "note": ""})
        items.append(Item(place.name.get(language), detail_lines(shown, language)))
    return Section(HEADING[language], (Items(tuple(items)),), "around")


def around_master(s: Settlement, language: Language) -> str:
    """What really is out there, for the game master; nothing without a secret."""
    found = [
        f"- {p.name.get(language)}: {p.secret.get(language)}"
        for p in s.around
        if p.secret.get(language)
    ]
    return f"{MASTER_HEADING[language]}:\n" + "\n".join(found) if found else ""
