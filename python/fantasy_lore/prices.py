"""Prices and market days (content version 20): the choice, the words and the section.

From version 20 every settlement has a price list (about thirty things in six groups), the money
it counts in and the days its market is held. Nothing is drawn: a price is the base price of the
thing times the factors of the place, every factor a fact of the settlement or, in an Azgaar world,
of the map (``docs/PRICES_AND_MARKETS.md`` lists which variable moves which price and by how much).
The same settlement always has the same prices, and two neighbouring burgs differ only where their
facts differ. The one stable hash is for what a settlement may choose freely (the day of the week).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from . import coins as cn
from .coins import currency_of, nice, rate_line, show_both
from .content import stable_pick
from .festivals import SEASON_NAME, SPECIALTY_TAGS, _hamlet, environment
from .i18n import Language, LocalizedText, district_name, upper_first
from .map_rules import lacks
from .models import Currency, District, Market, Price, Prices, Settlement, SettlementType
from .price_items import (
    DEFAULT_SELLS,
    GROUP_NAMES,
    GROUPS,
    ITEMS,
    LOCAL_ITEMS,
    ORDER,
    SELLS,
    SENSITIVITY,
    WEALTH_POWER,
    Item,
)
from .report import Fields, Items, Section
from .report import Item as ReportItem

FROM = 20  # the first content version with prices and market days

HEADING = {Language.EN: "PRICES AND MARKET", Language.ES: "PRECIOS Y MERCADO"}
LABELS = {
    Language.EN: {
        "coins": "Coins", "when": "Market days", "where": "Where", "sells": "Sold most",
        "fair": "Great fair", "cheap": "cheap", "dear": "dear",
    },
    Language.ES: {
        "coins": "Monedas", "when": "Días de mercado", "where": "Dónde", "sells": "Lo que más se vende",
        "fair": "Gran feria", "cheap": "precio bajo", "dear": "precio alto",
    },
}  # fmt: skip

T = SettlementType

# -- the factors of a place --------------------------------------------------------------------

# The cost of living of a settlement with no map of a world, by type (a world uses its people)
TYPE_LEVEL = {
    T.CAPITAL: 1.25, T.CITY: 1.15, T.VILLA: 1.05, T.TRADING_POST: 1.1, T.FORTIFICATION: 1.0,
    T.VILLAGE: 0.9,
}  # fmt: skip
# The wealth labels of the tables, as a factor on the price of a common thing
WEALTH = {
    "No resources": 0.75, "Impoverished": 0.8, "Poor": 0.88, "Fair": 0.95, "Average": 1.0,
    "Moderate": 1.0, "Good": 1.05, "Prosperous": 1.12, "Excellent": 1.15, "Wealthy": 1.2,
    "Rich": 1.2, "Very Wealthy": 1.3, "Extremely Wealthy": 1.4, "Fabulously Rich": 1.5,
}  # fmt: skip
# The crime labels of the tables, as a factor on what runs a risk
CRIME = {
    "Constant crime": 1.3, "Very High": 1.25, "Habitual crime": 1.15, "High": 1.15,
    "Average crime": 1.0, "Moderate": 1.0, "Infrequent crime": 0.97, "Low": 0.97,
    "Scarce crime": 0.95, "Very Low": 0.95,
}  # fmt: skip
# Azgaar's sales tax by the form of the state (the default of the app, ``state.economy.salesTax``)
FORM_TAX = {"monarchy": 0.08, "union": 0.10, "theocracy": 0.05, "republic": 0.05, "anarchy": 0.0}
# The tax of a settlement with no world: by the words of its government
TAX_WORDS = (
    (0.08, ("monarch", "empire", "lord", "lady", "noble", "hereditary", "royal", "absolute",
            "autocra", "prince", "military", "officer", "commander", "captain")),
    (0.0, ("anarch", "commune", "no leader", "no formal", "criminal", "underworld", "autonomous")),
)  # fmt: skip
BASE_TAX = 0.05  # the tax every base price already holds
CHEAP, DEAR = 0.72, 1.35
DESERT_WATER = 1.8
LOW, HIGH = 0.45, 2.6
NOTE_AT = 1.15  # a price this far from the base price gets a note
NOTE_LOW = 0.87

Driver = tuple[float, str, str]
FEW_VISITORS = ("Very Low", "Desert", "Low")
MANY_VISITORS = ("Very High", "Extreme", "Masses", "Crowds")
SMITHS = frozenset({"Blacksmith", "Blacksmiths", "Armor Smith", "Weaponsmith", "Armorer"})
HEALERS = frozenset({"Herbalist", "Healer", "Healers", "Master Healers"})
SCRIBES = frozenset({"Scribe", "Library"})
GUARDS = frozenset({"Guard Companies", "Guard Hire", "Hired Blades"})
GUIDES = frozenset({"Guides", "Caravan Master"})
STABLES = frozenset({"Stable", "Stables"})
CULTURE_TAGS = {
    "naval": ("seafaring",), "nomadic": ("nomad",), "highland": ("highland",),
    "hunting": ("hunter",), "river": ("riverfolk",), "lake": ("lakefolk",),
}  # fmt: skip
TO_KM = {"km": 1.0, "kilometer": 1.0, "kilometers": 1.0, "mi": 1.6, "mile": 1.6, "miles": 1.6,
         "league": 4.8, "leagues": 4.8}  # fmt: skip


@dataclass
class Place:
    """What the factors read of a settlement."""

    tags: frozenset[str]
    level: float
    wealth: float
    tax: float
    risk: float
    imports: list[Driver]
    district: float
    market_district: District | None
    no_market: bool
    flags: dict[str, bool] = field(default_factory=dict)


def _names(s: Settlement) -> set[str]:
    return set(s.shops) | set(s.services)


def _world_tags(s: Settlement) -> set[str]:
    """The tags the Azgaar world adds: the cell, the culture, the buildings and the routes."""
    w = s.world
    if w is None:
        return set()
    tags: set[str] = set(w.features)
    if w.culture_type:
        tags.update(CULTURE_TAGS.get(w.culture_type.strip().lower(), ()))
    if w.temperature is not None:
        if w.temperature <= 0:
            tags.add("cold")
        elif w.temperature >= 26:
            tags.add("hot")
    if w.height is not None and w.height >= 60:
        tags.add("mountain")
    if w.capital_of_state:
        tags.add("capital_state")
    if w.nearby:
        ways = {near.by for near in w.nearby if near.by}
        if "road" in ways:
            tags.add("road")
        if "trail" in ways:
            tags.add("trail")
        if "sea" in ways:
            tags.add("sea_route")
        if not ways:
            tags.add("isolated")
    return tags


def price_tags(s: Settlement) -> frozenset[str]:
    """Everything true of the place that a reason of an item may ask for."""
    env = environment(s)
    tags = set(env.tags) | _world_tags(s)
    names = _names(s)
    families = set(env.places)
    if not (names & SMITHS or "smith" in families):
        tags.add("no_smith")
    tags.add("healers" if names & HEALERS or "healer" in families else "no_healer")
    tags.add("scribes" if names & SCRIBES or "scribe" in families else "no_scribe")
    if names & GUARDS or "guards" in families:
        tags.add("guards")
    if names & GUIDES:
        tags.add("guides")
    if names & STABLES or "stables" in families:
        tags.add("stables")
    if s.worship_places:
        tags.add("temple")
    if s.map is not None and s.map.features.get("walls") and not s.map.mapless:
        tags.add("walls")
    if s.map is not None and not s.map.mapless and s.map.count("market"):
        tags.add("plaza")
    return frozenset(tags)


def _level(s: Settlement) -> float:
    w = s.world
    if w is not None and w.people:
        return min(1.4, max(0.8, 0.8 + 0.18 * math.log10(w.people / 50)))
    return TYPE_LEVEL[s.settlement_type]


def _output(s: Settlement) -> float:
    """What the economy of Azgaar says of the burg's wealth: its gross product for each thousand
    people against a usual two, as a tenth of the power of ten (a factor from 0.9 to 1.15)."""
    w = s.world
    if w is None or not w.people or not w.product or w.product <= 0:
        return 1.0
    per_thousand = w.product / (w.people / 1000)
    return min(1.15, max(0.9, 1 + 0.1 * math.log10(per_thousand / 2)))


def _tax(s: Settlement) -> float:
    w = s.world
    if w is not None and w.sales_tax is not None:
        return w.sales_tax
    if w is not None and w.state is not None and w.state.form:
        found = FORM_TAX.get(w.state.form.strip().lower())
        if found is not None:
            return found
    label = s.leadership.label.lower()
    for rate, words in TAX_WORDS:
        if any(word in label for word in words):
            return rate
    return BASE_TAX


def _capital_distance(s: Settlement) -> float | None:
    """The distance in km to the nearest capital the world lists near the burg, when it says."""
    w = s.world
    if w is None or w.capital_of_state:
        return None
    for near in w.nearby:
        if near.group == "capital" and near.distance is not None and near.unit:
            unit = TO_KM.get(near.unit.strip().lower())
            if unit is not None:
                return near.distance * unit
    return None


def _imports(s: Settlement, tags: frozenset[str]) -> list[Driver]:
    """The factors that move what comes from elsewhere: trade, ports, markets, roads, distance."""
    found: list[Driver] = []
    if "port" in tags:
        found.append((0.88, "the port brings goods in", "el puerto trae mercancías"))
    if "plaza" in tags:
        found.append(
            (0.92, "a market centre brings traders", "un centro de mercado atrae a los mercaderes")
        )
    if "road" in tags:
        found.append((0.94, "the road is busy", "el camino está concurrido"))
    elif "trail" in tags:
        found.append((0.98, "a trail leads here", "aquí llega un sendero"))
    if "sea_route" in tags:
        found.append((0.95, "a sea route brings goods", "una ruta marítima trae mercancías"))
    if "isolated" in tags:
        found.append((1.10, "no road or route leads here", "aquí no llega ningún camino ni ruta"))
    if "trade" in tags:
        found.append(
            (0.92, "trade is the business of the place", "el comercio es el negocio del lugar")
        )
    distance = _capital_distance(s)
    if distance is not None:
        found.append(
            (1 + min(0.12, distance / 2500), "the capital is far", "la capital queda lejos")
        )
    if s.visitor_flow.label in FEW_VISITORS:
        found.append((1.08, "few travellers come this way", "pasan pocos viajeros"))
    elif s.visitor_flow.label in MANY_VISITORS:
        found.append((0.95, "many travellers come by", "pasa mucho viajero"))
    return found


def _market_district(s: Settlement) -> District | None:
    """The district of the map where the market is, when the map says."""
    best = None
    for d in s.districts:
        count = d.buildings.get("market", 0)
        if count and (best is None or count > best.buildings.get("market", 0)):
            best = d
    if best is not None:
        return best
    for d in s.districts:
        if d.id is None and d.name == "Market Square":
            return d
    return None


def place_of(s: Settlement) -> Place:
    tags = price_tags(s)
    market = _market_district(s)
    district = 1.0
    if market is not None:
        district = {"Rich": 1.08, "Poor": 0.93}.get(market.character, 1.0)
    return Place(
        tags=tags,
        level=_level(s),
        wealth=WEALTH.get(s.wealth.label, 1.0) * _output(s),
        tax=_tax(s),
        risk=CRIME.get(s.crime_rate.label, 1.0),
        imports=_imports(s, tags),
        district=district,
        market_district=market,
        no_market=lacks(s, "market"),
    )


# -- the price of one thing --------------------------------------------------------------------


def _reason(item: Item, tags: frozenset[str], reasons: tuple, factor: float) -> Driver | None:
    for tag, en, es in reasons:
        if tag in tags:
            if item.key == "water" and tag == "desert" and factor > 1:
                factor = DESERT_WATER
            return (factor, en, es)
    return None


def drivers_of(item: Item, p: Place) -> list[Driver]:
    """Every factor that moves the price of an item here, each with its reason (English, Spanish)."""
    found: list[Driver] = []
    level = p.level ** SENSITIVITY[item.group]
    found.append(
        (level, "it is a big place and demand is high", "es un lugar grande y la demanda es alta")
        if level >= 1
        else (
            level,
            "it is a small place with little demand",
            "es un lugar pequeño y con poca demanda",
        )
    )
    wealth = p.wealth ** WEALTH_POWER[item.kind]
    found.append(
        (wealth, "the place is rich", "el lugar es rico")
        if wealth >= 1
        else (wealth, "" if item.kind == "l" else "the people are poor", "la gente es pobre")
    )
    for reasons, factor in ((item.cheap, CHEAP), (item.dear, DEAR)):
        hit = _reason(item, p.tags, reasons, factor)
        if hit is not None:
            found.append(hit)
    if item.imported:
        found += p.imports
    if item.risky and p.risk != 1.0:
        found.append(
            (p.risk, "crime makes the road dangerous", "el crimen hace peligroso el camino")
        )
    if item.group in ("lodging", "services") and "capital_state" in p.tags:
        found.append(
            (
                1.08,
                "the capital of the realm draws the rich",
                "la capital del reino atrae a los ricos",
            )
        )
    if item.group == "lodging" and p.district != 1.0:
        found.append(
            (
                p.district,
                "the market district is rich" if p.district > 1 else "the market district is poor",
                "el distrito del mercado es rico"
                if p.district > 1
                else "el distrito del mercado es pobre",
            )
        )
    if p.no_market and item.group in ("food", "gear"):
        found.append(
            (
                1.05,
                "there is no market to bring prices down",
                "no hay mercado que abarate los precios",
            )
        )
    return found


def price_of(item: Item, p: Place) -> tuple[float, Driver | None]:
    """The price in copper before rounding and the driver that gets the note: the strongest one
    that moves the price the way it moved (None when the price is about usual)."""
    drivers = drivers_of(item, p)
    factor = (1 + p.tax) / (1 + BASE_TAX)
    for value, _, _ in drivers:
        factor *= value
    factor = min(HIGH, max(LOW, factor))
    if NOTE_LOW < factor < NOTE_AT:
        return item.base * factor, None
    same = [d for d in drivers if d[1] and (d[0] < 1) == (factor < 1) and d[0] != 1]
    noted = max(same, key=lambda d: abs(math.log(d[0])), default=None)
    return item.base * factor, noted


def local_items(s: Settlement, tags: frozenset[str]) -> list[Item]:
    """Up to two things the place makes, from what it lives from (else from its land)."""
    wanted = list(SPECIALTY_TAGS.get(s.specialty.label, ()))
    for tag, local in (("forest", "wood"), ("mountain", "mine"), ("plains", "farm"),
                       ("valley", "farm"), ("coast", "coast"), ("cold", "cold")):  # fmt: skip
        if tag in tags:
            wanted.append(local)
    found: list[Item] = []
    for tag in wanted:
        for item in LOCAL_ITEMS:
            if item.needs == (tag,) and item not in found and len(found) < 2:
                found.append(item)
    return found


def _fix_order(copper: dict[str, int]) -> None:
    """Whatever the place, the better thing costs more: a good meal more than a meal, a private
    room more than a bed, a horse more than a mule."""
    for lower, higher in ORDER:
        if lower in copper and higher in copper and copper[higher] <= copper[lower]:
            copper[higher] = nice(copper[lower] * 1.5 + 1)


def build_prices(s: Settlement) -> Prices:
    """The prices and the market of a finished settlement (version 20 and later)."""
    p = place_of(s)
    currency = currency_of(s)
    items = [i for i in ITEMS if not i.needs or p.tags & set(i.needs)]
    items += local_items(s, p.tags)
    copper: dict[str, int] = {}
    notes: dict[str, Driver | None] = {}
    for item in items:
        raw, noted = price_of(item, p)
        copper[item.key] = nice(raw)
        notes[item.key] = noted
    _fix_order(copper)
    lines = []
    for group in GROUPS:
        for item in (i for i in items if i.group == group):
            note = notes[item.key]
            usual = cn.nice(item.base)  # a price that rounding left at the usual one has no note
            if note is not None and copper[item.key] == usual:
                note = None
            mood = "" if note is None else ("cheap" if note[0] < 1 else "dear")
            lines.append(
                Price(
                    key=item.key,
                    group=group,
                    name=LocalizedText(item.en, item.es),
                    copper=copper[item.key],
                    shown=show_both(copper[item.key], currency),
                    why=LocalizedText(*(_why(note, lang) for lang in (Language.EN, Language.ES))),
                    mood=mood,
                )
            )
    return Prices(currency=currency, items=lines, market=build_market(s, p, currency))


def _why(note: Driver | None, language: Language) -> str:
    if note is None:
        return ""
    value, en, es = note
    label = LABELS[language]["cheap" if value < 1 else "dear"]
    return f"{label}: {en if language is Language.EN else es}"


# -- the market --------------------------------------------------------------------------------

NONE, MONTHLY, WEEKLY, DAILY = 0, 1, 2, 3
RULES = ("none", "monthly", "weekly", "daily")
ORDINAL_EN = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh")
ORDINAL_ES = ("primer", "segundo", "tercer", "cuarto", "quinto", "sexto", "séptimo")
MOONS = (
    ("at the new moon", "con la luna nueva"),
    ("at the full moon", "con la luna llena"),
    ("on the first day of the month", "el primer día del mes"),
)
# The festivals of version 18 that are also a great fair, in order of priority
FAIR_FESTIVALS = (
    "market_great", "caravan_return", "shearing_fair", "flock_drive", "harvest_last_sheaf",
    "fish_run", "guild_patron", "open_workshops", "true_measures", "horse_race", "ore_first",
)  # fmt: skip
GREAT_FAIR_TYPES = (T.CAPITAL, T.CITY, T.VILLA, T.TRADING_POST)
WHERE = {
    T.CAPITAL: ("in the main square", "en la plaza mayor"),
    T.CITY: ("in the main square", "en la plaza mayor"),
    T.VILLA: ("in the main square", "en la plaza mayor"),
    T.TRADING_POST: ("in the yard beside the road", "en el patio junto al camino"),
    T.FORTIFICATION: ("in the main yard", "en el patio principal"),
    T.VILLAGE: ("in the village square", "en la plaza del pueblo"),
}


def market_level(s: Settlement, p: Place) -> int:
    """How often the market is held: 0 none, 1 monthly, 2 weekly, 3 daily."""
    t = s.settlement_type
    if t in (T.CAPITAL, T.CITY):
        level = DAILY
    elif t is T.VILLA:
        level = WEEKLY
    elif t is T.TRADING_POST:
        level = DAILY if s.visitor_flow.label in ("Crowds", "Masses") else WEEKLY
    elif t is T.FORTIFICATION:
        level = DAILY if s.specialty.label == "Trade checkpoint" else WEEKLY
    else:
        level = MONTHLY if _hamlet(s) else WEEKLY
    w = s.world
    if p.no_market:
        return NONE
    if w is not None and (w.people is not None or "plaza" in w.features):
        level += 1 if "plaza" in w.features else -1
    return min(DAILY, max(NONE, level))


def _day(s: Settlement) -> int:
    return stable_pick(tuple(range(7)), f"{s.seed}/{s.name}/market-day")


def _sells(tags: frozenset[str], specialty: tuple[str, ...]) -> tuple[str, str]:
    order = [t for t in specialty if any(t == x[0] for x in SELLS)]
    order += [x[0] for x in SELLS if x[0] not in order]
    found = [next(x for x in SELLS if x[0] == t) for t in order if t in tags][:2]
    if not found:
        return DEFAULT_SELLS
    first = found[0]
    if len(found) == 1:
        return first[1], first[2]
    return first[1] + "; " + found[1][1], first[2] + "; " + found[1][2]


def _when(level: int, s: Settlement) -> tuple[str, str]:
    day = _day(s)
    if level == DAILY:
        en = "Every day, from first light until dusk"
        es = "Todos los días, desde el alba hasta el anochecer"
        if s.settlement_type in (T.CAPITAL, T.CITY, T.TRADING_POST, T.VILLA):
            en += f"; the big market is on the {ORDINAL_EN[day]} day of the week"
            es += f"; el mercado grande es el {ORDINAL_ES[day]} día de la semana"
        return en, es
    if level == WEEKLY:
        return (
            f"On the {ORDINAL_EN[day]} day of every week",
            f"El {ORDINAL_ES[day]} día de cada semana",
        )
    if level == MONTHLY:
        moon = stable_pick(MOONS, f"{s.seed}/{s.name}/market-moon")
        return (
            f"A small fair once a month, {moon[0]}",
            f"Una pequeña feria una vez al mes, {moon[1]}",
        )
    return (
        "No fixed market: traders sell from carts and doorsteps whenever they pass through",
        "No hay mercado fijo: los mercaderes venden desde sus carros y a pie de puerta cuando pasan",
    )


def _where(s: Settlement, p: Place) -> tuple[str, str]:
    d = p.market_district
    if d is not None:
        en = f"in the district called {district_name(d, Language.EN)}"
        es = f"en el distrito llamado {district_name(d, Language.ES)}"
        return en, es
    return WHERE[s.settlement_type]


def _fair(s: Settlement) -> tuple[str, str, str]:
    """The great fair of the year: tied to a festival of the settlement when one fits."""
    keys = {f.key: f for f in s.festivals}
    for key in FAIR_FESTIVALS:
        if key in keys and s.settlement_type is not T.FORTIFICATION:
            f = keys[key]
            season_en = SEASON_NAME[Language.EN][f.season]
            season_es = SEASON_NAME[Language.ES][f.season]
            return (
                f"A great fair is held every year with {f.name.en} ({season_en})",
                f"Cada año se celebra una gran feria durante «{f.name.es}» ({season_es})",
                key,
            )
    if s.settlement_type in GREAT_FAIR_TYPES:
        season = stable_pick(("spring", "summer", "autumn"), f"{s.seed}/{s.name}/fair-season")
        return (
            f"A great fair is held once a year, in {SEASON_NAME[Language.EN][season]}",
            f"Una vez al año, en {SEASON_NAME[Language.ES][season]}, se celebra una gran feria",
            "",
        )
    return "", "", ""


def build_market(s: Settlement, p: Place, currency: Currency) -> Market:
    level = market_level(s, p)
    when = _when(level, s)
    where = ("", "") if level == NONE else _where(s, p)
    specialty = SPECIALTY_TAGS.get(s.specialty.label, ())
    sells = _sells(p.tags, specialty) if level != NONE else ("", "")
    fair_en, fair_es, festival = _fair(s)
    return Market(
        rule=RULES[level],
        when=LocalizedText(*when),
        where=LocalizedText(*where),
        sells=LocalizedText(*sells),
        fair=LocalizedText(fair_en, fair_es),
        fair_festival=festival,
    )


# -- the sections ------------------------------------------------------------------------------


def _where_text(m: Market, language: Language) -> str:
    return upper_first(m.where.get(language))


def prices_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report: the coins, the prices by group, the market days."""
    if s.prices is None:
        return None
    lab = LABELS[language]
    prices = s.prices
    en = language is Language.EN
    blocks: list = [Fields(((lab["coins"], rate_line(prices.currency, language)),), "padded")]
    for group in GROUPS:
        lines = [x for x in prices.items if x.group == group]
        if not lines:
            continue
        entries = []
        for x in lines:
            text = f"{upper_first(x.name.get(language))}: {x.shown.get(language)}"
            why = x.why.get(language)
            entries.append(ReportItem(f"{text} ({why})" if why else text))
        blocks.append(Items(tuple(entries), GROUP_NAMES[group][0 if en else 1], "colon"))
    m = prices.market
    rows = [(lab["when"], m.when.get(language))]
    if m.where:
        rows.append((lab["where"], _where_text(m, language)))
    if m.sells:
        rows.append((lab["sells"], upper_first(m.sells.get(language))))
    if m.fair:
        rows.append((lab["fair"], m.fair.get(language)))
    blocks.append(Fields(tuple(rows), "padded"))
    return Section(HEADING[language], tuple(blocks))
