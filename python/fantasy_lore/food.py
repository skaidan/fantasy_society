"""Eating and drinking (content version 22): the choice, the words and the section.

What a settlement eats and drinks comes from what it can get: its land and water (the biome, the
coast and the temperature of an Azgaar world), the goods it makes and buys (``trade``), its
people and its festivals. Its taverns and inns are those of the map and of the lore, each with a
house speciality and the price of a meal of the price list, moved by its district.
``docs/FOOD_AND_DRINK.md`` has the sources in order of trust and the variables.

Everything random comes from ``derived_rng(seed, "food")``, after the prices and the trade.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import TypeVar

from . import food_lines as fl
from . import food_pieces as fp
from .coins import nice, show_both
from .content import current, visible
from .dice import derived_rng
from .i18n import Language, LocalizedText, town_es, upper_first, with_article_es
from .models import (
    Dish,
    District,
    DrinkServed,
    Eatery,
    Food,
    NotablePlace,
    Settlement,
    SettlementType,
)
from .places import family_of, place_ref
from .prices import CRIME, WEALTH, price_tags
from .report import Item, Items, Section
from .trade import _the_district

FROM = 22  # the first content version with food and drink

HEADING = {Language.EN: "EATING AND DRINKING", Language.ES: "COMER Y BEBER"}
LABELS = {
    Language.EN: {
        "dishes": "What people eat here", "drinks": "What people drink",
        "taverns": "Taverns and inns", "customs": "At table", "speciality": "House speciality",
        "meal": "A meal here", "tavern": "tavern", "inn": "inn", "mug": "A mug costs",
        "bottle": "A bottle costs", "in": "in",
    },
    Language.ES: {
        "dishes": "Qué se come", "drinks": "Qué se bebe", "taverns": "Tabernas y posadas",
        "customs": "En la mesa", "speciality": "Especialidad de la casa",
        "meal": "Una comida aquí", "tavern": "taberna", "inn": "posada", "mug": "La jarra cuesta",
        "bottle": "La botella cuesta", "in": "en",
    },
}  # fmt: skip
T = SettlementType
# (least, most) dishes and drinks of a settlement, by type
DISHES = {
    T.VILLAGE: (3, 4), T.TRADING_POST: (3, 4), T.FORTIFICATION: (3, 4), T.VILLA: (3, 5),
    T.CITY: (4, 6), T.CAPITAL: (5, 6),
}  # fmt: skip
DRINK_COUNT = {
    T.VILLAGE: (2, 3), T.TRADING_POST: (2, 3), T.FORTIFICATION: (2, 3), T.VILLA: (2, 3),
    T.CITY: (3, 4), T.CAPITAL: (3, 4),
}  # fmt: skip
MOST_MADE_UP = 3  # taverns and inns with a made-up name
MOST_PLACES = 6
EATERIES = ("tavern", "inn")
SEA = frozenset({"coast", "port", "island"})
FRESH = frozenset({"river", "riverfolk", "lakefolk", "swamp", "wet"})
DISTRICT_MEAL = {"Rich": 1.5, "Poor": 0.75}
NAME_METHOD, NAME_LOCAL = 0.75, 0.35  # the chance of a way of cooking, of a place name
NAME_PLAIN = 0.15  # the chance that a dish may go by the bare name of what it is
SPECIALITY_DISH = 0.7
# The festivals that are about one thing to eat
FESTIVAL_FOOD = {
    "harvest_last_sheaf": "grain", "bread_share": "grain", "fish_run": "fish",
    "ice_fishing": "fish", "first_mushroom": "fungus", "orchard_blossom": "fruit",
}  # fmt: skip
SWEET_METHODS = frozenset(
    {"spiced", "golden", "toasted", "crisp", "slow", "glazed", "winebraise", "milk", "embers",
     "steam", "oven", "clay", "thick"}
)  # fmt: skip
ONLY_FOR = {"aged": ("cheese", "sausage"), "fresh": ("cheese", "sausage", "salad", "spread")}
# Drinks no house would boast of
PLAIN_DRINKS = frozenset(
    {"small_beer", "watered", "buttermilk", "barley_water", "vinegar_water",
     "apple_must", "honey_water", "moss_tea", "cactus_water", "herb_tea", "mint_tea", "pine_tea",
     "smoke_tea"}
)  # fmt: skip
# A base whose English name goes before the main thing ("cured strips of mutton")
BEFORE = frozenset({"mess", "cured", "terrine", "jerky"})
SWEET_SIDE_FATS = frozenset({"butter"})

_X = TypeVar("_X")


def food_tags(s: Settlement) -> frozenset[str]:
    """The tags of the place, plus ``sea``, ``fresh`` and ``waters`` (there is fish to be had)."""
    tags = set(price_tags(s))
    if s.map is not None and not s.map.mapless:
        if s.map.features.get("river"):
            tags.update(("river", "water"))
        if s.map.features.get("water"):
            tags.add("water")
    if tags & SEA:
        tags.add("sea")
    if tags & FRESH or (s.map is not None and s.map.features.get("water") and "sea" not in tags):
        tags.add("fresh")
    if tags & {"sea", "fresh", "water", "fish"}:
        tags.add("waters")
    return frozenset(tags)


class _Cook:
    """The stream of the section, what the place can get and what was already said."""

    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.rng = derived_rng(s.seed if s.seed is not None else 0, "food")
        self.tags = food_tags(s)
        trade = s.trade
        self.made = {g.good for g in trade.sells} if trade else set()
        self.bought = {g.good for g in (*trade.buys, *trade.through)} if trade else set()
        world = s.world
        # the food of the map comes first: what the burg produces and what it buys
        self.map_goods: list[str] = []
        if world is not None:
            names = [g.name for g in world.goods or ()]
            if world.trade is not None:
                names += [f.good for f in world.trade.imports]
            self.map_goods = list(dict.fromkeys(names))
            self.made.update(g.name for g in world.goods or ())
        wealth = WEALTH.get(s.wealth.label, 1.0)
        self.rich = wealth >= 1.15 or any(d.character == "Rich" for d in s.districts)
        self.poor = wealth <= 0.9 or any(d.character == "Poor" for d in s.districts)
        crime = CRIME.get(s.crime_rate.label, 1.0) > 1.1
        self.flags = {
            x for x, on in (("rich", self.rich), ("poor", self.poor), ("crime", crime)) if on
        }
        self.ingredients = [
            i for i in visible(fp.INGREDIENTS) if self.has(i.need, i.avoid, i.goods)
        ]
        self.used: set[str] = set()  # the keys of ingredients, bases, drinks and lines said
        self.names: set[str] = set()
        self.sweets = 0  # one sweet thing on the table is enough, two in a big town
        self.most_sweets = 2 if s.settlement_type in (T.CITY, T.CAPITAL) else 1

    # -- what there is --------------------------------------------------------------------

    def grows(self, need: tuple[str, ...], avoid: tuple[str, ...]) -> bool:
        return (not need or bool(self.tags & set(need))) and not self.tags & set(avoid)

    def has(self, need: tuple[str, ...], avoid: tuple[str, ...], goods: tuple[str, ...]) -> bool:
        return self.grows(need, avoid) or bool(set(goods) & (self.made | self.bought))

    def weight(self, i: fp.Ingredient, kind: str) -> float:
        w = 3.0 if i.need and self.tags & set(i.need) else 1.0
        if set(i.goods) & self.made:
            w *= 3
        elif set(i.goods) & self.bought:
            w *= 1.5
        if i.dear:
            traded = set(i.goods) & (self.made | self.bought)
            w *= 8 if kind == "rich" else 1.5 if kind == "festival" or traded else 0.0
        if i.cheap:
            w *= 4 if kind == "poor" else 1
        return w

    # -- drawing ---------------------------------------------------------------------------

    def draw(self, pool: Sequence[_X], weights: Sequence[float] | None = None) -> _X:
        return self.rng.choices(pool, weights)[0]

    def line(self, pool: Sequence[fp.Line], extra: frozenset[str] = frozenset()) -> fp.Line:
        """A line that fits and was not said yet; a line of the place counts three times."""
        tags = self.tags | extra
        found = [x for x in pool if not x.need or tags & set(x.need)]
        fresh = [x for x in found if x.en not in self.used] or found
        chosen = self.draw(fresh, [3 if x.need else 1 for x in fresh])
        self.used.add(chosen.en)
        return chosen


# -- the dishes -----------------------------------------------------------------------------------


@dataclass
class _Plate:
    base: fp.Base
    main: fp.Ingredient
    name: LocalizedText


def _marks(base: fp.Base) -> tuple[dict[str, str], dict[str, str]]:
    """The marks of a line about a dish, in English and Spanish."""
    fem, many = base.gender == "f", base.plural_es
    en = {
        "it": "them" if base.plural else "it",
        "them": "them" if base.plural else "it",
        "is": "are" if base.plural else "is",
        "s": "" if base.plural else "s",
        "lo": "",
        "n": "",
        "o": "",
        "el": "",
    }
    es = {
        "lo": ("las" if fem else "los") if many else ("la" if fem else "lo"),
        "n": "n" if many else "",
        "o": ("as" if fem else "os") if many else ("a" if fem else "o"),
        "el": ("ellas" if fem else "ellos") if many else ("ella" if fem else "él"),
        "it": "",
        "them": "",
        "is": "",
        "s": "",
    }
    return en, es


def _say(line: fp.Line, base: fp.Base, **words: LocalizedText) -> LocalizedText:
    en, es = _marks(base)
    en |= {k: v.en for k, v in words.items()}
    es |= {k: v.es for k, v in words.items()}
    return LocalizedText(line.en.format(**en), line.es.format(**es))


def _agree(method: fp.Method, base: fp.Base) -> str:
    """The Spanish of an adjective or participle (its first word) after the noun of the base."""
    first, space, rest = (method.es_f if base.gender == "f" else method.es).partition(" ")
    if base.plural_es:
        first += "s" if first[-1] in "aeiouáéíóú" else "es"
    return first + space + rest


def _method(c: _Cook, base: fp.Base, main: fp.Ingredient) -> fp.Method | None:
    if c.rng.random() > NAME_METHOD:
        return None
    found = []
    for m in visible(fp.METHODS):
        if base.group not in m.groups or main.key in fp.METHOD_SKIPS.get(m.key, ()):
            continue
        if base.sweet and m.key not in SWEET_METHODS:
            continue
        if base.key not in ONLY_FOR.get(m.key, (base.key,)):
            continue
        if m.key == base.key:  # "ember-baked parcels cooked in the embers"
            continue
        if m.key == "stuffed" and base.key in ("noodle", "pudding", "filled"):
            continue
        needs = fp.METHOD_NEEDS.get(m.key)
        if needs == ("cerveza",):
            if not (c.made | c.bought) & {"Beer", "Grain"}:
                continue
        elif needs == ("vino",):
            if not ("valley" in c.tags or "Wine" in c.made | c.bought):
                continue
        elif needs == ("milk",):
            if not any(i.cat == "milk" for i in c.ingredients):
                continue
        elif needs and not c.tags & set(needs):
            continue
        found.append(m)
    return c.draw(found) if found else None


def _local(c: _Cook) -> LocalizedText | None:
    """The name of the place, of a district of the map or of the culture, for a dish."""
    s = c.s
    names = [] if s.name.startswith("Unnamed") else [LocalizedText(s.name, town_es("de", s.name))]
    names += [
        LocalizedText(d.name, with_article_es("de", d.name))
        for d in s.districts
        if d.id is not None
    ]
    if s.world is not None and s.world.culture:
        names.append(LocalizedText(s.world.culture, s.world.culture))
    if not names:
        return None
    return c.draw(names)


def _name(c: _Cook, base: fp.Base, main: fp.Ingredient) -> LocalizedText:
    method = _method(c, base, main)
    en = f"{base.en} {main.en}" if base.key in BEFORE else f"{main.en} {base.en}"
    es = base.es
    after_en = after_es = ""
    if method is not None and method.adjective:
        en = f"{method.en} {en}"
        es = f"{es} {_agree(method, base)}"
    elif method is not None:
        after_en, after_es = f" {method.en}", f" {method.es}"
        if method.es_f:
            after_es = f" {_agree(method, base)}"
    es += f" de {main.es}"
    local = None
    if method is None or method.adjective:
        chance = NAME_LOCAL
        if method is None and c.rng.random() > NAME_PLAIN:
            chance = 1.0  # a bare "goat cheese" would be on half the tables of the world
        if c.rng.random() < chance:
            local = _local(c)
    if local is not None:
        # the Spanish name of a place already carries its "de": a culture goes bare
        en = f"{local.en} {en}"
        es += f" al estilo {local.es}"
    return LocalizedText(upper_first(en + after_en), upper_first(es + after_es))


def _is_sweet(base: fp.Base, main: fp.Ingredient) -> bool:
    return base.sweet or main.cat == "fruit"


def _plate(c: _Cook, kind: str, forced: list[fp.Ingredient] | None = None) -> _Plate | None:
    """A base and its main thing, neither of them served yet, and the name of the dish."""
    pool = forced or c.ingredients
    for main_pool in (
        [i for i in pool if i.key not in c.used],
        pool,
    ):
        weights = [c.weight(i, kind) for i in main_pool]
        usable = [
            (i, w)
            for i, w in zip(main_pool, weights, strict=True)
            if w and any(fp.takes(b, i) for b in visible(fp.BASES))
        ]
        for _ in range(8):
            if not usable:
                break
            main = c.draw([i for i, _ in usable], [w for _, w in usable])
            bases = [b for b in visible(fp.BASES) if fp.takes(b, main)]
            if c.sweets >= c.most_sweets:
                bases = [b for b in bases if not _is_sweet(b, main)]
            if not bases:
                continue
            fresh = [b for b in bases if b.key not in c.used]
            base = c.draw(fresh or bases)
            name = _name(c, base, main)
            if name.en in c.names:
                continue
            c.names.add(name.en)
            c.used.update((main.key, base.key))
            c.sweets += _is_sweet(base, main)
            return _Plate(base, main, name)
    return None


def _sides(c: _Cook, plate: _Plate) -> list[fp.Ingredient]:
    sweet = _is_sweet(plate.base, plate.main)
    cats = fp.SWEET_SIDES if sweet else fp.SAVOURY_SIDES
    found = []
    for i in c.ingredients:
        if i.cat not in cats or i.key == plate.main.key or (i.dear and not c.weight(i, "")):
            continue
        if i.cat == "spice" and (i.key in fp.SWEET_SPICES) != sweet:
            continue
        if sweet and i.cat == "fat" and i.key not in SWEET_SIDE_FATS:
            continue
        found.append(i)
    chosen: list[fp.Ingredient] = []
    while found and len(chosen) < 2:
        one = c.draw(found, [max(c.weight(i, ""), 0.3) for i in found])
        chosen.append(one)
        found = [i for i in found if i is not one and not (one.cat == i.cat == "spice")]
    return chosen


def _contents(c: _Cook, plate: _Plate) -> LocalizedText:
    sides = _sides(c, plate)
    if len(sides) < 2:
        only = sides[0] if sides else None
        if only is None:
            return _say(
                fp.Line(
                    (),
                    "Simply made, with nothing to hide behind",
                    "Se hace{n} sin más, sin nada que disimule",
                ),
                plate.base,
            )
        return _say(
            fp.Line((), "With {a} and little else", "Lleva{n} {a} y poco más"),
            plate.base,
            a=LocalizedText(only.en, only.es),
        )
    a, b = (LocalizedText(x.en, x.es) for x in sides)
    pool = visible(fp.CONTENTS)
    if not all(x.cat in ("herb", "spice", "fat") for x in sides):  # beans do not season
        pool = tuple(x for x in pool if not x.en.startswith("Seasoned"))
    line = c.line(pool)
    return _say(line, plate.base, a=a, b=b, A=LocalizedText(upper_first(a.en), upper_first(a.es)))


def _sentence(*parts: LocalizedText) -> LocalizedText:
    return LocalizedText(
        upper_first("; ".join(p.en for p in parts)) + ".",
        upper_first("; ".join(p.es for p in parts)) + ".",
    )


def _feast_name(name: LocalizedText) -> LocalizedText:
    en = "the " + name.en[4:] if name.en.startswith("The ") else name.en
    return LocalizedText(en, name.es)


def _dishes(c: _Cook) -> list[Dish]:
    s = c.s
    count = c.rng.randint(*DISHES[s.settlement_type])
    kinds: list[str] = []
    if s.festivals:
        kinds.append("festival")
    if c.rich:
        kinds.append("rich")
    if c.poor:
        kinds.append("poor")
    kinds = ["staple"] * max(1, count - len(kinds)) + kinds
    # the food of the map first: each good that is a food has a dish of its own
    wanted = [[i for i in c.ingredients if good in i.goods] for good in c.map_goods]
    wanted = [group for group in wanted if group]
    c.rng.shuffle(wanted)
    found = []
    for kind in kinds:
        forced = wanted.pop() if kind == "staple" and wanted else None
        festival = None
        if kind == "festival":
            feasts = [f for f in s.festivals if f.key in FESTIVAL_FOOD] or s.festivals
            festival = c.draw(feasts)
            cat = FESTIVAL_FOOD.get(festival.key)
            forced = [i for i in c.ingredients if i.cat == cat] or None
        # a second sweet thing may be all the forced things could make: then anything will do
        plate = _plate(c, kind, forced) or (_plate(c, kind) if forced else None)
        if plate is None:
            continue
        contents = _contents(c, plate)
        if festival is not None:
            when = _say(c.line(visible(fp.FESTIVE)), plate.base, f=_feast_name(festival.name))
        else:
            pool = {"staple": fp.STAPLE, "rich": fp.RICH, "poor": fp.POOR}[kind]
            when = _say(c.line(visible(pool)), plate.base)
        found.append(Dish(plate.name, _sentence(contents, when), kind))
    return found


# -- the drinks -----------------------------------------------------------------------------------


def _drink_weight(c: _Cook, d: fl.Drink) -> float:
    w = 3.0 if d.need and c.tags & set(d.need) else 1.0
    if set(d.goods) & c.made:
        w *= 4
    elif set(d.goods) & c.bought:
        w *= 1.5
    if d.family:
        w *= 2
    return w


def _served(c: _Cook, d: fl.Drink) -> DrinkServed:
    when = c.line(visible(fl.DRINK_WHEN))
    parts = [LocalizedText(d.what_en, d.what_es), LocalizedText(when.en, when.es)]
    if not c.grows(d.need, d.avoid) and not set(d.goods) & c.made:
        imported = c.line(visible(fl.IMPORTED))
        parts.append(LocalizedText(imported.en, imported.es))
    text = _sentence(*parts)
    price = LocalizedText()
    if d.family and c.s.prices is not None:
        item = next((p for p in c.s.prices.items if p.key == d.family), None)
        if item is not None:
            label = "mug" if d.family == "ale" else "bottle"
            price = LocalizedText(
                f"{LABELS[Language.EN][label]} {item.shown.en}.",
                f"{LABELS[Language.ES][label]} {item.shown.es}.",
            )
    c.used.add(d.key)
    return DrinkServed(LocalizedText(upper_first(d.en), upper_first(d.es)), text, price)


def _drink_pool(c: _Cook) -> list[fl.Drink]:
    return [d for d in visible(fl.DRINKS) if c.has(d.need, d.avoid, d.goods)]


def _drinks(c: _Cook) -> list[DrinkServed]:
    count = c.rng.randint(*DRINK_COUNT[c.s.settlement_type])
    pool = _drink_pool(c)
    chosen: list[fl.Drink] = []
    wanted = [g for g in c.map_goods if any(g in d.goods for d in pool)]
    c.rng.shuffle(wanted)
    for good in wanted[: count - 1]:
        options = [d for d in pool if good in d.goods and d not in chosen]
        if options and not any(good in d.goods for d in chosen):
            chosen.append(c.draw(options, [_drink_weight(c, d) for d in options]))
    while len(chosen) < count:
        left = [d for d in pool if d not in chosen]
        if not left:
            break
        chosen.append(c.draw(left, [_drink_weight(c, d) for d in left]))
    return [_served(c, d) for d in chosen]


# -- the taverns and inns -------------------------------------------------------------------------


def _tavern_name(c: _Cook, kind: str) -> LocalizedText:
    # a name that says what the house is goes only to a house of that kind
    other_kind = ("Posada", " Inn") if kind == "tavern" else ("Taberna", " Tap")
    patterns = [p for p in visible(fl.PATTERNS) if not any(w in " ".join(p) for w in other_kind)]
    en_pattern, es_pattern = c.draw(patterns)
    noun, other = c.rng.sample(visible(fl.NOUNS), 2)
    adj = c.draw(visible(fl.ADJECTIVES))
    house = c.draw(visible(fl.HOUSES))
    owner = c.draw(visible(fl.OWNERS))
    number = c.draw(visible(fl.NUMBERS))
    (n_en, n_es, gender, ns_en, ns_es) = noun
    fem, m_fem, h_fem = gender == "f", other[2] == "f", house[2] == "f"
    a_es = adj[2] if fem else adj[1]
    as_es = a_es + ("s" if a_es[-1] in "aeiou" else "es")
    as_es = as_es.replace("ónes", "ones")
    en = en_pattern.format(
        N=n_en, M=other[0], A=adj[0], H=house[0], O=owner, Num=number[0], Ns=ns_en
    )
    es = es_pattern.format(
        N=n_es, M=other[1], H=house[1], O=owner, Num=number[1], Ns=ns_es, a=a_es,
        **{"as": as_es},
        el="La" if fem else "El", els="Las" if fem else "Los",
        elm="la" if m_fem else "el", elm2="la" if fem else "el",
        unm="una" if m_fem else "un",
        deN=f"{'de la' if fem else 'del'} {n_es}", **{"del": "de la" if fem else "del"},
        elH="La" if h_fem else "El", aH=adj[2] if h_fem else adj[1],
        delH="de la" if h_fem else "del",
        Old="Vieja" if h_fem else "Viejo", Last="Última" if h_fem else "Último",
    )  # fmt: skip
    return LocalizedText(en, es)


def _eateries(c: _Cook) -> tuple[list[tuple[int, NotablePlace]], list[str], int]:
    """The named taverns and inns, the kinds of the ones to name and how many are left out."""
    s = c.s
    named = [(i, p) for i, p in enumerate(s.notable_places) if family_of(p.kind) in EATERIES]
    if s.map is not None and not s.map.mapless:
        have = {k: s.map.count(k) for k in EATERIES}
    else:
        entries = [*s.shops, *s.services]
        have = {k: sum(family_of(e) == k for e in entries if _is_eatery(e)) for k in EATERIES}
    total = max(sum(have.values()), len(named))
    named = named[:MOST_PLACES]
    made = max(0, min(total, MOST_MADE_UP) - len(named))
    left = dict(have)
    for _, place in named:
        kind = family_of(place.kind)
        left[kind] = max(0, left[kind] - 1)
    kinds: list[str] = []
    for _ in range(made):
        options = [k for k in EATERIES if left[k]] or list(EATERIES)
        kind = c.draw(options, [left[k] or 1 for k in options])
        left[kind] = max(0, left[kind] - 1)
        kinds.append(kind)
    return named, kinds, total - len(named) - len(kinds)


def _is_eatery(entry: str) -> bool:
    try:
        return family_of(entry) in EATERIES
    except KeyError:
        return False


def _made_up_district(c: _Cook, kind: str, taken: dict[tuple[int, str], int]) -> int | None:
    districts = c.s.districts
    if any(d.buildings for d in districts):
        where = [
            (i, d.buildings.get(kind, 0) - taken.get((i, kind), 0)) for i, d in enumerate(districts)
        ]
        where = [(i, n) for i, n in where if n > 0]
        if not where:
            return None
        index = c.draw([i for i, _ in where], [n for _, n in where])
        taken[index, kind] = taken.get((index, kind), 0) + 1
        return index
    return c.rng.randrange(len(districts)) if districts else None


def _wealth_of(d: District | None) -> str:
    return d.character if d is not None else ""


def _speciality(c: _Cook, wealth: str) -> tuple[LocalizedText, LocalizedText]:
    """A dish of the house (or one of its drinks) and what is in it."""
    if c.rng.random() < SPECIALITY_DISH:
        kind = {"Rich": "rich", "Poor": "poor"}.get(wealth, "staple")
        plate = _plate(c, kind)
        if plate is not None:
            return plate.name, _sentence(_contents(c, plate))
    pool = [d for d in _drink_pool(c) if d.key not in PLAIN_DRINKS]
    fresh = [d for d in pool if d.key not in c.used]
    if not fresh:  # no house repeats what another drink already was
        return _speciality_dish(c)
    d = c.draw(fresh, [_drink_weight(c, x) for x in fresh])
    c.used.add(d.key)
    return (
        LocalizedText(upper_first(d.en), upper_first(d.es)),
        _sentence(LocalizedText(d.what_en, d.what_es)),
    )


def _speciality_dish(c: _Cook) -> tuple[LocalizedText, LocalizedText]:
    plate = _plate(c, "staple")
    assert plate is not None  # there is always something to cook: salt, garlic, barley
    return plate.name, _sentence(_contents(c, plate))


def _meal(c: _Cook, wealth: str) -> LocalizedText:
    prices = c.s.prices
    if prices is None:
        return LocalizedText()
    meal = next((p for p in prices.items if p.key == "meal"), None)
    if meal is None:
        return LocalizedText()
    factor = DISTRICT_MEAL.get(wealth, 1.0)
    return meal.shown if factor == 1.0 else show_both(nice(meal.copper * factor), prices.currency)


def _taverns(c: _Cook) -> tuple[list[Eatery], int]:
    s = c.s
    named, kinds, more = _eateries(c)
    taken: dict[tuple[int, str], int] = {}
    taken_names = {p.name.en for p in s.notable_places}
    entries: list[tuple[str, int | None, int | None, LocalizedText]] = []
    for index, place in named:
        kind = family_of(place.kind)
        name = LocalizedText(
            place_ref(place, Language.EN, start=True), place_ref(place, Language.ES, start=True)
        )
        entries.append((kind, index, place.district, name))
        if place.district is not None:
            taken[place.district, kind] = taken.get((place.district, kind), 0) + 1
    for kind in kinds:
        name = _tavern_name(c, kind)
        while name.en in taken_names:
            name = _tavern_name(c, kind)
        taken_names.add(name.en)
        entries.append((kind, None, _made_up_district(c, kind, taken), name))
    found = []
    for kind, place_index, district, name in entries:
        d = s.districts[district] if district is not None else None
        wealth = _wealth_of(d)
        speciality, text = _speciality(c, wealth)
        # the district says who can pay; with none, the wealth of the whole place does
        money = frozenset({"Rich": ("rich",), "Poor": ("poor",), "": c.flags}.get(wealth, ()))
        tags = c.tags - {"rich", "poor"} | (money - {"crime"}) | (c.flags & {"crime"})
        pool = [x for x in visible(fl.CROWD) if not x.need or tags & set(x.need)]
        fresh = [x for x in pool if x.en not in c.used] or pool
        crowd = c.draw(fresh, [3 if x.need else 1 for x in fresh])
        c.used.add(crowd.en)
        where = LocalizedText()
        if d is not None:
            where = LocalizedText(_the_district(d, Language.EN), _the_district(d, Language.ES))
        found.append(
            Eatery(
                name=name,
                kind=kind,
                speciality=speciality,
                text=text,
                crowd=_sentence(LocalizedText(crowd.en, crowd.es)),
                price=_meal(c, wealth),
                place=place_index,
                district=where,
            )
        )
    return found, more


# -- at table -------------------------------------------------------------------------------------


def _customs(c: _Cook, taken: str) -> list[LocalizedText]:
    """Customs and taboos from the faith, the culture and the festivals of the place."""
    s = c.s
    world = s.world
    tags = set(c.tags) | c.flags
    words: dict[str, LocalizedText] = {}
    if world is not None and world.religion is not None:
        tags.add("religion")
        name = world.religion.name
        words["rel"] = LocalizedText(name, name)
        words["derel"] = LocalizedText("", with_article_es("de", name))
        meats = [i for i in c.ingredients if i.cat == "meat" and i.en.lower() not in taken]
        if meats:
            meat = c.draw(meats)
            words["x"] = LocalizedText(meat.en, meat.es)
            words["xes"] = words["x"]
        if world.religion.deity:
            tags.add("deity")
            words["deity"] = LocalizedText(world.religion.deity, world.religion.deity)
    if world is not None and world.culture:
        tags.add("culture")
        words["c"] = LocalizedText(world.culture, world.culture)
    if s.festivals:
        tags.add("fest")
        words["f"] = _feast_name(c.draw(s.festivals).name)
    if any(i.cat == "grain" for i in c.ingredients):
        tags.add("grain")
    pool = [
        x
        for x in visible(fl.CUSTOMS)
        if set(x.need) <= tags and ("{x}" not in x.en or "x" in words)
    ]
    found: list[LocalizedText] = []
    for _ in range(c.draw((0, 1, 2), (1, 2, 2))):
        if not pool:
            break
        line = c.draw(
            pool, [4 if {"religion", "culture", "deity"} & set(x.need) else 1 for x in pool]
        )
        pool = [x for x in pool if x is not line]
        en = {k: v.en for k, v in words.items()}
        es = {k: v.es for k, v in words.items()}
        found.append(
            LocalizedText(
                upper_first(line.en.format(**en)) + ".", upper_first(line.es.format(**es)) + "."
            )
        )
    return found


def build_food(s: Settlement) -> Food:
    """The food of a finished settlement, after its prices and trade (version 22 and later)."""
    assert current() >= FROM
    c = _Cook(s)
    dishes = _dishes(c)
    drinks = _drinks(c)
    taverns, more = _taverns(c)
    served = " ".join(
        [d.name.en + d.text.en for d in dishes] + [t.speciality.en + t.text.en for t in taverns]
    ).lower()
    return Food(dishes, drinks, taverns, more, _customs(c, served))


# -- the sections ---------------------------------------------------------------------------------


def speciality_line(e: Eatery, language: Language) -> str:
    return f"{LABELS[language]['speciality']}: {e.speciality.get(language)}. {e.text.get(language)}"


def _eatery_item(e: Eatery, language: Language) -> Item:
    lab = LABELS[language]
    where = f", {lab['in']} {e.district.get(language)}" if e.district else ""
    details = [speciality_line(e, language), e.crowd.get(language)]
    if e.price:
        details.append(f"{lab['meal']}: {e.price.get(language)}.")
    return Item(f"{e.name.get(language)} ({lab[e.kind]}{where})", tuple(details))


def more_line(more: int, language: Language) -> str:
    if language is Language.EN:
        return (
            f"And {more} more tavern or inn." if more == 1 else f"And {more} more taverns and inns."
        )
    return f"Y {more} taberna o posada más." if more == 1 else f"Y {more} tabernas y posadas más."


def food_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report: the dishes, the drinks, the taverns and the customs."""
    food = s.food
    if food is None:
        return None
    lab = LABELS[language]
    blocks: list = []
    blocks.append(
        Items(
            tuple(Item(d.name.get(language), (d.text.get(language),)) for d in food.dishes),
            lab["dishes"],
            "colon",
        )
    )
    blocks.append(
        Items(
            tuple(
                Item(
                    d.name.get(language),
                    tuple(x for x in (d.text.get(language), d.price.get(language)) if x),
                )
                for d in food.drinks
            ),
            lab["drinks"],
            "colon",
        )
    )
    if food.taverns:
        items = [_eatery_item(e, language) for e in food.taverns]
        if food.more:
            items.append(Item(more_line(food.more, language)))
        blocks.append(Items(tuple(items), lab["taverns"], "colon"))
    if food.customs:
        blocks.append(
            Items(tuple(Item(c.get(language)) for c in food.customs), lab["customs"], "colon")
        )
    return Section(HEADING[language], tuple(blocks))
