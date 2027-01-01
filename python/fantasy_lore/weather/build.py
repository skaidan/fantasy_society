"""Weather through the year: what each season brings here, and what people do about it.

Four entries (spring to winter, the seasons of the festivals; a tropical place has two seasons of
rains and two dry ones) with what the sky and the land do, what people do, one or two hazards and
one to three ties to the rest of the lore (a festival, a dish, a good of trade, a place around, a
notice of the board). For the game master, an omen and an adventure for the worst season. The
climate comes from the biome, the temperature, the water, the height and the precipitation of the
map. ``docs/WEATHER.md`` has the design; the pieces are in ``weather.pieces``. All of it is
original.

Everything random comes from ``derived_rng(seed, "weather")``, after the places around.
"""

from __future__ import annotations

import random
import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from ..around import tags_of as around_tags
from ..dice import derived_rng
from ..festival_kinds import SEASONS
from ..festivals import SEASON_NAME
from ..i18n import (
    Language,
    LocalizedText,
    contract_es,
    euphony_es,
    town_es,
    upper_first,
    with_article_es,
)
from ..models import Settlement, Weather, WeatherSeason
from ..report import Fields, Item, Items, Section
from ..world import using_towns_of, world_towns
from . import pieces as wp

HEADING = {Language.EN: "WEATHER THROUGH THE YEAR", Language.ES: "EL TIEMPO DEL AÑO"}

MASTER_HEADING = {Language.EN: "WEATHER LORE", Language.ES: "SABER DEL TIEMPO"}

MASTER_NOTE = {
    Language.EN: "and what the weather may bring",
    Language.ES: "y lo que puede traer el tiempo",
}

LABELS = {
    Language.EN: {
        "year": "The year", "doing": "What people do", "hazard": "Hazard", "omen": "Omen",
        "adventure": "Adventure in the worst season",
    },
    Language.ES: {
        "year": "El año", "doing": "Qué hace la gente", "hazard": "Peligro", "omen": "Presagio",
        "adventure": "Aventura en la peor estación",
    },
}  # fmt: skip

# The two families of pieces: a settlement under the ground takes none of the surface rows
SURFACE = {
    "sky": wp.SKY, "land": wp.LAND, "doing": wp.DOING, "hazards": wp.HAZARDS, "omens": wp.OMENS,
    "adventures": wp.ADVENTURES, "festival": wp.TIE_FESTIVAL, "seen": wp.TIE_PLACE_SEEN,
}  # fmt: skip

UNDERGROUND = {
    "sky": wp.UNDER_SKY, "land": wp.UNDER_LAND, "doing": wp.UNDER_DOING,
    "hazards": wp.UNDER_HAZARDS, "omens": wp.UNDER_OMENS, "adventures": wp.UNDER_ADVENTURES,
    "festival": wp.UNDER_TIE_FESTIVAL, "seen": wp.UNDER_TIE_PLACE_SEEN,
}  # fmt: skip

EVERY_SEASON = (*SEASONS, "rains", "drys")

UNDER_YEARS = {
    "wet": (
        "Above, every sign points to a wet year.",
        "Arriba todo apunta a un año lluvioso.",
    ),
    "dry": ("Above, every sign points to a dry year.", "Arriba todo apunta a un año seco."),
    "ordinary": (
        "Above, nothing points to a wet year or a dry one.",
        "Arriba nada anuncia un año lluvioso ni uno seco.",
    ),
}

YEARS = {
    "wet": ("By every sign this will be a wet year.", "Todo apunta a un año lluvioso."),
    "dry": ("By every sign this will be a dry year.", "Todo apunta a un año seco."),
    "ordinary": (
        "Nothing points to a wet year or a dry one.",
        "Nada anuncia un año lluvioso ni uno seco.",
    ),
}

# Mean yearly temperature of a biome, in degrees Celsius, when the map does not give one
BIOME_TEMPERATURE = {
    "Marine": 14, "Hot desert": 26, "Cold desert": 6, "Savanna": 24, "Grassland": 11,
    "Tropical seasonal forest": 25, "Temperate deciduous forest": 11, "Tropical rainforest": 26,
    "Temperate rainforest": 9, "Taiga": 1, "Tundra": -6, "Glacier": -15, "Wetland": 12,
}  # fmt: skip

BIOME_LAND = {
    "Hot desert": ("desert",), "Cold desert": ("desert",), "Savanna": ("grass",),
    "Grassland": ("grass", "plains"), "Tropical seasonal forest": ("forest",),
    "Temperate deciduous forest": ("forest",), "Tropical rainforest": ("forest",),
    "Temperate rainforest": ("forest",), "Taiga": ("forest",), "Tundra": ("tundra",),
    "Glacier": ("tundra",), "Wetland": ("swamp",),
}  # fmt: skip

TROPICAL = frozenset({"Savanna", "Tropical seasonal forest", "Tropical rainforest"})

WET_BIOMES = frozenset({"Tropical rainforest", "Temperate rainforest", "Wetland"})

# Yearly precipitation of Azgaar (hundreds of millimetres) that makes a year dry or wet
DRY_PRECIPITATION, WET_PRECIPITATION = 5, 12

TROPICAL_SEASONS = {"spring": "drys", "summer": "rains", "autumn": "rains", "winter": "drys"}

TROPICAL_TITLES = {
    "spring": ("the end of the dry season", "el final de la estación seca"),
    "summer": ("the rains", "las lluvias"),
    "autumn": ("the last rains", "las últimas lluvias"),
    "winter": ("the dry season", "la estación seca"),
}

# How likely each season is to carry the hazard, by the band of temperature (or the tropics)
HAZARD_WEIGHTS = {
    "frozen": {"spring": 2, "summer": 1, "autumn": 2, "winter": 6},
    "cold": {"spring": 2, "summer": 1, "autumn": 3, "winter": 5},
    "mild": {"spring": 3, "summer": 3, "autumn": 3, "winter": 3},
    "hot": {"spring": 2, "summer": 6, "autumn": 2, "winter": 1},
    "tropic": {"spring": 2, "summer": 5, "autumn": 5, "winter": 2},
}

SECOND_HAZARD_CHANCE = 0.55

TIE_COUNT = ((1, 2, 3), (3, 5, 2))

# The hazards that cut roads: they stop trade and close the way to a place
ROAD_HAZARDS = frozenset(
    {
        "snow",
        "flood",
        "mud",
        "storm",
        "avalanche",
        "landslide",
        "fog",
        "sandstorm",
        "ice",
        "rockfall",
    }
)

# The notices of the board that a hazard gives a hurry to
NOTICE_HELP = {
    "frost": ("labour_timber", "labour_harvest"),
    "cold": ("labour_timber",),
    "drought": ("labour_well", "delivery_beasts"),
    "fire": ("labour_timber",),
}

# An errand on the road is better done before a road hazard
ERRANDS = (
    "escort_road", "delivery_parcel", "delivery_news", "delivery_beasts", "escort_pilgrim",
    "guide", "caravan_hands", "lost_caravan",
)  # fmt: skip

NOTICE_HELP.update(
    {
        "snow": (*ERRANDS, "labour_timber", "labour_harvest"),
        "flood": (*ERRANDS, "labour_wall", "labour_well"),
        "storm": (*ERRANDS, "escort_sea", "labour_wall", "labour_harvest", "labour_timber"),
        **{
            key: ERRANDS
            for key in ("mud", "avalanche", "landslide", "fog", "sandstorm", "ice", "rockfall")
        },
    }
)

_SLOT = re.compile(r"\{([A-Za-z_]+)\}")


@dataclass(frozen=True)
class Line:
    head: tuple[str, ...]  # the seasons, or nothing
    kind: str  # the hazard or the adventure it is for
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str


@cache
def lines(block: str, heads: str = "") -> tuple[Line, ...]:
    """The rows of a block. ``heads`` says what stands before the conditions: ``s`` the seasons,
    ``k`` the kind."""
    found = []
    for row in block.strip().splitlines():
        first, en, es = (part.strip() for part in row.split(" || "))
        tokens = first.split()
        head = tuple(tokens.pop(0).split(",")) if "s" in heads else ()
        if head == ("all",):
            head = EVERY_SEASON
        kind = tokens.pop(0) if "k" in heads else ""
        need = tuple(tuple(t.split("|")) for t in tokens if t != "-" and not t.startswith("!"))
        avoid = tuple(t[1:] for t in tokens if t.startswith("!"))
        found.append(Line(head, kind, need, avoid, en, es))
    return tuple(found)


def fits(line: Line, tags: frozenset[str]) -> bool:
    return all(any(t in tags for t in group) for group in line.need) and not any(
        t in tags for t in line.avoid
    )


@dataclass(frozen=True)
class Climate:
    """What the weather reads of a settlement: the tags of its pieces (without the year)."""

    tags: frozenset[str]
    band: str  # frozen, cold, mild or hot
    tropical: bool
    year: str | None  # "wet" or "dry" when the land or the precipitation fixes it

    @property
    def underground(self) -> bool:
        return "underground" in self.tags

    @property
    def family(self) -> dict[str, str]:
        """The blocks of pieces the weather of this settlement is written with."""
        return UNDERGROUND if self.underground else SURFACE


def climate_of(s: Settlement) -> Climate:
    world = s.world
    tags = set(around_tags(s)) - {"cold", "hot", "wet", "dry", "snow"}
    biome = world.biome if world is not None else None
    if biome in BIOME_LAND or biome == "Marine":
        tags -= {"desert", "tundra", "swamp", "forest"}
        tags.update(BIOME_LAND.get(biome or "", ()))
    temperature = world.temperature if world is not None else None
    if temperature is None:
        temperature = BIOME_TEMPERATURE.get(biome or "")
    if temperature is None:
        if "tundra" in tags:
            temperature = -6
        elif "desert" in tags:
            temperature = 26
        else:
            temperature = 5 if "mountain" in tags else 12
    if temperature <= -3:
        band = "frozen"
    elif temperature <= 7:
        band = "cold"
    else:
        band = "mild" if temperature < 20 else "hot"
    if biome == "Hot desert" or (biome is None and "desert" in tags):
        band = "hot"
        tags.discard("mountain")
    tropical = band == "hot" and (biome in TROPICAL or (biome == "Wetland" and temperature >= 22))
    year = None
    precipitation = world.precipitation if world is not None else None
    if "desert" in tags:
        year = "dry"
    elif biome in WET_BIOMES or "swamp" in tags:
        year = "wet"
    elif precipitation is not None and precipitation <= DRY_PRECIPITATION:
        year = "dry"
    elif precipitation is not None and precipitation >= WET_PRECIPITATION:
        year = "wet"
    tags.add(band)
    if band in ("frozen", "cold"):
        tags.update(("snowy", "freeze"))
    elif "mountain" in tags and band != "hot":
        tags.add("snowy")
    return Climate(frozenset(tags), band, tropical, year)


def _pick_year(climate: Climate, s: Settlement, rng: random.Random) -> str:
    if climate.year is not None:
        return climate.year
    world = s.world
    if world is not None and world.precipitation is not None:
        return rng.choice(("wet", "dry"))
    return rng.choices(("wet", "dry", "ordinary"), (1, 1, 2))[0]


def _lower_article(name: str) -> str:
    """The article of a name mid-sentence ("the Old Stones", "las Piedras Viejas")."""
    article, space, rest = name.partition(" ")
    if article in ("The", "El", "La", "Los", "Las") and space:
        return f"{article.lower()} {rest}"
    return name


def _fill(template: str, slots: dict[str, str]) -> str:
    return _SLOT.sub(lambda m: slots[m.group(1)], template)


class _Writer:
    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.rng = derived_rng(s.seed if s.seed is not None else 0, "weather")
        self.climate = climate_of(s)
        self.blocks = self.climate.family
        self.year = _pick_year(self.climate, s, self.rng)
        year = () if self.year == "ordinary" else (self.year,)
        self.tags = self.climate.tags | frozenset(year)
        self.used: set[str] = set()

    def key(self, season: str) -> str:
        """The head of the rows of a season."""
        return TROPICAL_SEASONS[season] if self.climate.tropical else season

    def names_a_town(self, name: str) -> bool:
        """Whether a name starts with the name of a town, whose capitals stay."""
        return name.startswith((self.s.name, *world_towns(self.s.world)))

    def in_sentence(self, name: str) -> str:
        """A name of the lore in the middle of a sentence."""
        return name if self.names_a_town(name) else _lower_article(name)

    def season_tags(self, season: str) -> frozenset[str]:
        return self.tags | {season, self.key(season)}

    def pick(self, pool: Sequence[Line]) -> Line:
        left = [p for p in pool if p.en not in self.used] or list(pool)
        line = self.rng.choices(left, [1 + len(p.need) for p in left])[0]
        self.used.add(line.en)
        return line

    def text(self, line: Line, extra: dict[str, tuple[str, str]] | None = None) -> LocalizedText:
        name = self.s.name
        slots = [
            {"town": name, "de_town": f"of {name}"},
            {"town": name, "de_town": town_es("de", name)},
        ]
        for slot, pair in (extra or {}).items():
            for i in (0, 1):
                slots[i][slot] = pair[i]
        en, es = (_fill(t, found) for t, found in zip((line.en, line.es), slots, strict=True))
        return LocalizedText(upper_first(en), upper_first(euphony_es(contract_es(es))))

    def season_lines(self, block: str, season: str) -> list[Line]:
        key, tags = self.key(season), self.season_tags(season)
        return [p for p in lines(block, "s") if key in p.head and fits(p, tags)]

    def season(self, season: str) -> WeatherSeason:
        sky = self.text(self.pick(self.season_lines(self.blocks["sky"], season)))
        land = self.text(self.pick(self.season_lines(self.blocks["land"], season)))
        doing = self.text(self.pick(self.season_lines(self.blocks["doing"], season)))
        title = [upper_first(SEASON_NAME[lang][season]) for lang in (Language.EN, Language.ES)]
        if self.climate.tropical:
            title = [f"{t} ({TROPICAL_TITLES[season][i]})" for i, t in enumerate(title)]
        return WeatherSeason(
            season=season,
            title=LocalizedText(*title),
            sky=LocalizedText(f"{sky.en} {land.en}", f"{sky.es} {land.es}"),
            doing=doing,
        )

    def hazards(self, entries: list[WeatherSeason]) -> list[WeatherSeason]:
        """One or two seasons get a hazard; the first is the worst of the year."""
        count = 1 + (self.rng.random() < SECOND_HAZARD_CHANCE)
        weights = HAZARD_WEIGHTS["tropic" if self.climate.tropical else self.climate.band]
        found: list[WeatherSeason] = []
        while len(found) < count:
            taken = {e.hazard for e in found}
            pools = {}
            for entry in entries:
                if entry in found:
                    continue
                tags = self.season_tags(entry.season)
                pool = [
                    p
                    for p in lines(self.blocks["hazards"], "sk")
                    if self.key(entry.season) in p.head and p.kind not in taken and fits(p, tags)
                ]
                if pool:
                    pools[entry.season] = (entry, pool)
            if not pools:
                break
            season = self.rng.choices(list(pools), [weights[x] for x in pools])[0]
            entry, pool = pools[season]
            line = self.pick(pool)
            entry.hazard = line.kind
            entry.hazard_text = self.text(line)
            found.append(entry)
        return found

    # -- the ties ------------------------------------------------------------------------------

    def tie(self, entry: WeatherSeason, kind: str, block: str, extra: dict) -> None:
        pool = [p for p in lines(block) if fits(p, self.season_tags(entry.season))]
        entry.tie = kind
        entry.tie_text = self.text(self.pick(pool), extra)

    def ties(self, entries: list[WeatherSeason], hazardous: list[WeatherSeason]) -> None:
        s = self.s
        wanted = self.rng.choices(*TIE_COUNT)[0]
        kinds = ["festival", "food", "good", "place", "notice"]
        self.rng.shuffle(kinds)
        for kind in kinds:
            if wanted <= 0:
                break
            free = [e for e in entries if not e.tie]
            if kind == "festival":
                choices = [(e, f) for e in free for f in s.festivals if f.season == e.season]
                if choices:
                    entry, festival = self.rng.choice(choices)
                    en = self.in_sentence(festival.name.en)
                    es = self.in_sentence(festival.name.es)
                    of = town_es("de", es) if self.names_a_town(es) else with_article_es("de", es)
                    extra = {"F_lower": (en, es), "de_F": ("", of)}
                    self.tie(entry, kind, self.blocks["festival"], extra)
                    wanted -= 1
            elif kind == "food" and s.food is not None and free:
                served = [d.name for d in s.food.dishes] + [d.name for d in s.food.drinks]
                if served:
                    item = self.rng.choice(served)
                    low = [
                        t if self.names_a_town(t) else t[:1].lower() + t[1:]
                        for t in (item.en, item.es)
                    ]
                    self.tie(self.rng.choice(free), kind, wp.TIE_FOOD, {"x": (low[0], low[1])})
                    wanted -= 1
            elif kind == "good" and s.trade is not None and free:
                goods = [*s.trade.sells, *s.trade.buys]
                if goods:
                    name = self.rng.choice(goods).name
                    extra = {"good": (name.en.lower(), name.es.lower())}
                    closed = [e for e in hazardous if not e.tie and e.hazard in ROAD_HAZARDS]
                    if closed:
                        self.tie(closed[0], kind, wp.TIE_GOOD_STOPS, extra)
                    else:
                        open_ = [e for e in free if not e.hazard] or free
                        self.tie(self.rng.choice(open_), kind, wp.TIE_GOOD_MOVES, extra)
                    wanted -= 1
            elif kind == "place" and s.around and free:
                name = self.rng.choice(s.around).name
                extra = {"place": (self.in_sentence(name.en), self.in_sentence(name.es))}
                closed = [e for e in hazardous if not e.tie and e.hazard in ROAD_HAZARDS]
                open_ = [e for e in free if not e.hazard]
                if closed:
                    self.tie(closed[0], kind, wp.TIE_PLACE_CLOSED, extra)
                    wanted -= 1
                elif open_:
                    self.tie(self.rng.choice(open_), kind, self.blocks["seen"], extra)
                    wanted -= 1
            elif kind == "notice" and s.notices is not None:
                helps = [
                    (e, n)
                    for e in hazardous
                    if not e.tie
                    for n in s.notices.items
                    if n.key in NOTICE_HELP.get(e.hazard, ())
                ]
                if helps:
                    entry, notice = self.rng.choice(helps)
                    extra = {"title": (notice.title.en, notice.title.es)}
                    block = wp.TIE_NOTICE if s.notices.written else wp.TIE_WORD
                    self.tie(entry, kind, block, extra)
                    wanted -= 1

    # -- the whole -----------------------------------------------------------------------------

    def build(self) -> Weather:
        entries = [self.season(season) for season in SEASONS]
        hazardous = self.hazards(entries)
        self.ties(entries, hazardous)
        omen = self.text(self.pick([p for p in lines(self.blocks["omens"]) if fits(p, self.tags)]))
        worst = hazardous[0]
        pool = [
            p
            for p in lines(self.blocks["adventures"], "k")
            if (p.kind == "any" or worst.hazard in p.kind.split(",")) and fits(p, self.tags)
        ]
        # what is written for the hazard itself is told more often than what suits any
        pool = [p for p in pool for _ in range(1 if p.kind == "any" else 4)]
        adventure = self.text(self.pick(pool))
        return Weather(
            year_key=self.year,
            year=LocalizedText(*(UNDER_YEARS if self.climate.underground else YEARS)[self.year]),
            seasons=entries,
            omen=omen,
            worst=worst.season,
            adventure=adventure,
        )


def build_weather(s: Settlement) -> Weather:
    """The weather of a finished settlement, after the places around it."""
    with using_towns_of(s):
        return _Writer(s).build()


# -- the sections ------------------------------------------------------------------------------


def season_lines(entry: WeatherSeason, language: Language) -> tuple[str, ...]:
    """What one season brings: the sky and the land, what people do, the hazard and the tie."""
    lab = LABELS[language]
    found = [entry.sky.get(language), f"{lab['doing']}: {entry.doing.get(language)}"]
    if entry.hazard:
        name = wp.HAZARD_NAMES[entry.hazard][0 if language is Language.EN else 1]
        found.append(f"{lab['hazard']} ({name.lower()}): {entry.hazard_text.get(language)}")
    if entry.tie:
        found.append(entry.tie_text.get(language))
    return tuple(found)


def weather_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report; what is for the game master is not here."""
    weather = s.weather
    if weather is None:
        return None
    items = tuple(Item(e.title.get(language), season_lines(e, language)) for e in weather.seasons)
    year = Fields(((LABELS[language]["year"], weather.year.get(language)),))
    return Section(HEADING[language], (year, Items(items)))


def master_lines(s: Settlement, language: Language) -> tuple[str, ...]:
    """The omen and the adventure of the worst season, for the game master."""
    weather = s.weather
    if weather is None:
        return ()
    lab = LABELS[language]
    season = SEASON_NAME[language][weather.worst]
    return (
        f"{lab['omen']}: {weather.omen.get(language)}",
        f"{lab['adventure']} ({season}): {weather.adventure.get(language)}",
    )


def weather_master(s: Settlement, language: Language) -> str:
    found = [f"- {line}" for line in master_lines(s, language)]
    return f"{MASTER_HEADING[language]}:\n" + "\n".join(found) if found else ""
