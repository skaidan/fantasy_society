"""Travel between burgs: the choice, the days, the price and the section.

Only a burg of an Azgaar world with routes has it: the map gives the nearest burgs along its
roads, trails and sea routes (``world.travel``), and this module turns the distances into days
(``docs/TRAVEL.md`` has the speeds), adds the price of the trip from the sheet's price list and a
line or two of colour. The colour draws from ``derived_rng(seed, "travel")``.
"""

from __future__ import annotations

import math
import random
from collections.abc import Sequence

from ..dice import derived_rng
from ..festivals import SEASON_NAME
from ..i18n import Language, LocalizedText, contract_es, euphony_es, town_es, upper_first
from ..models import Journey, Settlement
from ..report import Item, Items, Section
from ..trade import nice, show_both
from ..world import TravelLeg, WorldTravel, using_towns_of
from . import pieces as tp

HEADING = {Language.EN: "TRAVEL", Language.ES: "VIAJES"}

# Kilometres in a unit of the map (the reader's ``around.ts``)
KM = {
    "km": 1.0, "mi": 1.609, "lg": 4.828, "league": 4.828, "leagues": 4.828, "vr": 1.067,
    "nmi": 1.852, "nlg": 5.556,
}  # fmt: skip

# Kilometres a day: on foot and on horse by kind of way, and by ship
FOOT = {"road": 30.0, "trail": 24.0}
HORSE = {"road": 60.0, "trail": 45.0}
SHIP = 150.0

# What the land does to the pace of walkers and riders; open land and forest do not slow them
PACE = {"mountain": 0.6, "swamp": 0.6, "desert": 0.75, "cold": 0.75}

# The part of the land legs that a hard ground needs to give the road its line
HARD_SHARE = 0.25

# The hazards of the weather that stop a traveller, by what the way is
CLOSING = {
    "sea": ("storm", "fog"),
    "mountain": ("snow", "avalanche", "ice", "landslide", "rockfall"),
    "desert": ("sandstorm",),
    "": ("flood", "mud", "snow", "ice"),
}
HAZARD_ROWS = {
    "snow": "snow", "avalanche": "snow", "ice": "snow", "flood": "water", "mud": "water",
    "sandstorm": "sand", "storm": "sea", "fog": "sea", "landslide": "rock", "rockfall": "rock",
}  # fmt: skip

KIND_NAMES = {
    Language.EN: {"road": "road", "trail": "trail", "sea": "sea"},
    Language.ES: {"road": "camino", "trail": "senda", "sea": "mar"},
}


def land_days(legs: Sequence[TravelLeg], speeds: dict[str, float], km: float) -> float:
    """The days of the legs by land at these speeds; ``km`` is the kilometres in a map unit."""
    return sum(
        leg.distance * km / (speeds[leg.by] * PACE.get(leg.ground or "", 1.0))
        for leg in legs
        if leg.by != "sea"
    )


def half_days(days: float) -> float:
    """Days as a traveller counts them: to the half, and at least half a day; 0 stays 0."""
    return max(0.5, math.floor(days * 2 + 0.5) / 2) if days > 0 else 0.0


def main_way(legs: Sequence[TravelLeg]) -> tuple[str, str]:
    """(kind, ground) of the line that tells the way: the sea when it is half of the trip or more,
    else the kind that covers most, over a hard ground when it is a quarter or more of the land."""
    total = sum(leg.distance for leg in legs)
    land = [leg for leg in legs if leg.by != "sea"]
    walked = sum(leg.distance for leg in land)
    if total - walked >= total / 2:
        return "sea", ""

    def length(key: str, value: str) -> float:
        return sum(leg.distance for leg in land if getattr(leg, key) == value)

    kind = max(("road", "trail"), key=lambda k: length("by", k))
    hard = max(PACE, key=lambda g: length("ground", g))
    if length("ground", hard) >= walked * HARD_SHARE:
        return kind, hard
    open_land = sum(leg.distance for leg in land if leg.ground is None)
    return kind, "forest" if length("ground", "forest") > open_land else "open"


class _Writer:
    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.rng: random.Random = derived_rng(s.seed if s.seed is not None else 0, "travel")
        self.used: set[str] = set()

    def fresh(self, block: str, key: str, state: str | None = None) -> LocalizedText | None:
        """A row of the block under this key, not told yet in this settlement."""
        pool = [r for r in tp.rows(block) if r[0] == key]
        if state is None:
            pool = [r for r in pool if "{" not in r[1]]
        if not pool:
            return None
        left = [r for r in pool if r[1] not in self.used] or pool
        row = self.rng.choice(left)
        self.used.add(row[1])
        return LocalizedText(row[1], row[2])

    def filled(self, line: LocalizedText, **slots: tuple[str, str]) -> LocalizedText:
        en = line.en.format(**{k: v[0] for k, v in slots.items()})
        es = line.es.format(**{k: v[1] for k, v in slots.items()})
        return LocalizedText(upper_first(en), upper_first(euphony_es(contract_es(es))))

    def border(self, way: WorldTravel) -> LocalizedText:
        own = self.s.world.state.name if self.s.world and self.s.world.state else None
        state = way.state if way.state != own else None
        key = "state" if state and self.rng.random() < 0.7 else "any"
        line = self.fresh(tp.BORDERS, key, state if key == "state" else None)
        assert line is not None
        if state is None:
            return line
        return self.filled(
            line,
            state=(state, state),
            de_state=(f"of {state}", town_es("de", state)),
        )

    def season(self, kind: str, ground: str) -> LocalizedText | None:
        """The line of the first season of the weather that closes this kind of way."""
        weather = self.s.weather
        if weather is None:
            return None
        closing = CLOSING.get(kind if kind == "sea" else ground, CLOSING[""])
        found = [e for e in weather.seasons if e.hazard in closing]
        if not found:
            return None
        entry = self.rng.choice(found)
        line = self.fresh(tp.SEASONS, HAZARD_ROWS[entry.hazard], "")
        assert line is not None
        return self.filled(
            line,
            season=(
                SEASON_NAME[Language.EN][entry.season],
                SEASON_NAME[Language.ES][entry.season],
            ),
        )

    def colour(self, way: WorldTravel, main: tuple[str, str]) -> list[LocalizedText]:
        kind, ground = main
        if kind == "sea":
            first = self.fresh(tp.SEA, "sea")
        else:
            first = self.fresh(tp.ROADS, f"{kind} {ground}")
        assert first is not None
        extra: list[LocalizedText] = []
        if way.border:
            extra.append(self.border(way))
        if way.inn:
            inn = self.fresh(tp.INNS, "inn", "")
            assert inn is not None
            extra.append(self.filled(inn, inn=(way.inn, way.inn)))
        season = self.season(kind, ground)
        # a season closes a way now and then; with an inn and a border the line is full
        if season is not None and len(extra) < 2 and self.rng.random() < 0.6:
            extra.append(season)
        lines = [first]
        if extra:
            lines.append(
                LocalizedText(" ".join(x.en for x in extra), " ".join(x.es for x in extra))
            )
        return lines

    def cost(self, ship_days: float, horse_days: float) -> tuple[int, int]:
        """(passage, nights on the road on horseback) in copper, 0 when the list has none."""
        if self.s.prices is None:
            return 0, 0
        price = {p.key: p.copper for p in self.s.prices.items}
        passage = price.get("boat", 0) * math.ceil(ship_days)
        nights = math.ceil(horse_days) - 1
        lodging = 0
        if nights > 0 and "bed" in price and "stabling" in price:
            lodging = (price["bed"] + price["stabling"]) * nights
        return passage, lodging

    def journey(self, way: WorldTravel) -> Journey | None:
        km = KM.get(way.unit.lower())
        if km is None:
            return None
        ship = half_days(sum(x.distance for x in way.legs if x.by == "sea") * km / SHIP)
        horse = half_days(land_days(way.legs, HORSE, km))
        journey = Journey(
            id=way.id,
            name=way.name,
            distance=way.distance,
            unit=way.unit,
            by=[k for k in ("road", "trail", "sea") if any(x.by == k for x in way.legs)],
            border=way.border,
            foot_days=half_days(land_days(way.legs, FOOT, km)),
            horse_days=horse,
            ship_days=ship,
            state=way.state or "",
            inn=way.inn or "",
            lines=self.colour(way, main_way(way.legs)),
        )
        passage, lodging = self.cost(ship, horse)
        if self.s.prices is not None:
            currency = self.s.prices.currency
            if passage:
                journey.passage = show_both(nice(passage), currency)
            if lodging:
                journey.lodging = show_both(nice(lodging), currency)
        return journey

    def build(self) -> list[Journey]:
        world = self.s.world
        ways = world.travel if world is not None else ()
        return [j for way in ways if (j := self.journey(way)) is not None]


def build_travel(s: Settlement) -> list[Journey]:
    """The journeys from a finished settlement, after its prices and its weather."""
    with using_towns_of(s):
        return _Writer(s).build()


# -- the words ---------------------------------------------------------------------------------


def days_text(days: float, language: Language) -> str:
    """ "half a day", "1 day", "2 and a half days" / "medio día", "día y medio"."""
    whole, half = int(days), days % 1 > 0
    if language is Language.EN:
        if not whole:
            return "half a day"
        if half:
            return "a day and a half" if whole == 1 else f"{whole} and a half days"
        return "1 day" if whole == 1 else f"{whole} days"
    if not whole:
        return "medio día"
    if half:
        return "día y medio" if whole == 1 else f"{whole} días y medio"
    return "1 día" if whole == 1 else f"{whole} días"


def distance_text(distance: float, unit: str, language: Language) -> str:
    number = f"{distance:g}" if distance < 100 else f"{distance:.0f}"
    if language is Language.ES:
        number = number.replace(".", ",")
    return f"{number} {unit}"


def kinds_text(by: Sequence[str], language: Language) -> str:
    names = [KIND_NAMES[language][k] for k in by]
    if language is Language.EN:
        return "by " + " and ".join([", ".join(names[:-1]), names[-1]] if names[1:] else names)
    return "por " + " y ".join([", ".join(names[:-1]), names[-1]] if names[1:] else names)


def time_text(journey: Journey, language: Language) -> str:
    """The days of the journey on foot and on horse, with those aboard."""
    ship = journey.ship_days
    en = language is Language.EN
    if not journey.foot_days:
        return (
            f"By ship: {days_text(ship, language)}."
            if en
            else (f"En barco: {days_text(ship, language)}.")
        )
    foot = days_text(journey.foot_days + ship, language)
    horse = days_text(journey.horse_days + ship, language)
    found = f"On foot: {foot}. On horse: {horse}." if en else f"A pie: {foot}. A caballo: {horse}."
    if ship:
        aboard = days_text(ship, language)
        found += f" Of that, by ship: {aboard}." if en else f" De ello, en barco: {aboard}."
    return found


def cost_text(journey: Journey, language: Language) -> str:
    parts = []
    en = language is Language.EN
    if journey.passage.en:
        price = journey.passage.get(language)
        parts.append(f"passage, {price}" if en else f"pasaje, {price}")
    if journey.lodging.en:
        price = journey.lodging.get(language)
        parts.append(
            f"beds and stabling for a rider, {price}"
            if en
            else f"cama y cuadra para quien va a caballo, {price}"
        )
    if not parts:
        return ""
    return f"{'Cost' if en else 'Coste'}: {'; '.join(parts)}."


def journey_lines(journey: Journey, language: Language) -> tuple[str, ...]:
    """The distance and the ways, the days, the price and the colour of one destination."""
    border = ""
    if journey.border:
        border = ", crossing a border" if language is Language.EN else ", cruzando una frontera"
    way = (
        f"{distance_text(journey.distance, journey.unit, language)} "
        f"{kinds_text(journey.by, language)}{border}."
    )
    found = [way, time_text(journey, language)]
    cost = cost_text(journey, language)
    if cost:
        found.append(cost)
    return (*found, *(line.get(language) for line in journey.lines))


def travel_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report; nothing without a world with routes."""
    if not s.travel:
        return None
    items = tuple(Item(j.name, journey_lines(j, language)) for j in s.travel)
    return Section(HEADING[language], (Items(items),))
