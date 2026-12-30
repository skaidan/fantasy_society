"""Trade goods (content version 21): what a settlement makes and sells, buys and moves on.

In an Azgaar world with an economy the map says it: the burg's goods, the flows of its market and
what is dear and cheap there. Without one, the partners are the burgs near it, by the routes that
join them; alone, they are places of its land, never named towns. The settlement's own facts fill
what the map leaves. ``docs/TRADE.md`` has the sources in order of trust and the slots.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from . import trade_texts as tx
from .content import current, visible
from .dice import derived_rng
from .festivals import environment
from .i18n import (
    Language,
    LocalizedText,
    contract_es,
    district_name,
    euphony_es,
    join_list,
    lower_first,
    town_es,
    upper_first,
    with_article_es,
)
from .models import District, Settlement, SettlementType, Trade, TradeGood, TradeNote, TradePartner
from .prices import CRIME, price_tags
from .report import Item, Items, Section
from .trade_goods import GoodName, good_name
from .world_economy import WorldFlow
from .world_info import WorldNearby, WorldTrade

FROM = 21  # the first content version with trade goods

HEADING = {Language.EN: "TRADE", Language.ES: "COMERCIO"}
LABELS = {
    Language.EN: {"sells": "Makes and sells", "buys": "Buys", "through": "Passes through",
                  "notes": "Trade note"},
    Language.ES: {"sells": "Hace y vende", "buys": "Compra", "through": "De paso",
                  "notes": "Apunte comercial"},
}  # fmt: skip

T = SettlementType
MOST = 5  # goods sold, and goods bought
LEAST = 2
COUNT = {
    T.VILLAGE: (2, 3), T.TRADING_POST: (2, 4), T.VILLA: (2, 4), T.CITY: (3, 5),
    T.CAPITAL: (3, 5), T.FORTIFICATION: (2, 3),
}  # fmt: skip
# The goods the price list makes here (``price_items.LOCAL_ITEMS``): the place sells them
PRICED_LOCAL = {
    "local_farm": "Grain", "local_herd": "Wool", "local_fish": "Fish", "local_mine": "Ore",
    "local_wood": "Wood", "local_craft": "Tools", "local_faith": "Candles",
    "local_learning": "Books", "local_war": "Arms", "local_court": "Garments",
    "local_art": "Paintings", "local_food": "Beer", "local_inn": "Beer", "local_coast": "Salt",
    "local_cold": "Furs",
}  # fmt: skip
# Imported things of the price list: dear here means the place has to buy them
PRICED_IMPORT = {
    "wine": "Wine", "fine_wine": "Wine", "dagger": "Arms", "sword": "Arms", "shield": "Arms",
    "mail": "Arms", "bow": "Arms", "rope": "Ropes",
}  # fmt: skip

# What a place can make, by one of its tags: (goods, tags that forbid them)
MAKES: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "farm": (("Grain", "Vegetables", "Cheese", "Honey", "Preserved food"), ()),
    "herd": (("Wool", "Cattle", "Leather", "Cheese", "Horses"), ("underground",)),
    "mine": (("Iron", "Copper", "Tin", "Stone", "Coal", "Salt", "Silver"), ()),
    "wood": (("Wood", "Charcoal", "Tar", "Barrels"), ()),
    "fish": (("Fish", "Preserved food"), ()),
    "craft": (("Tools", "Ceramics", "Cloth", "Barrels", "Ropes", "Garments"), ()),
    "faith": (("Candles", "Relics", "Incense"), ()),
    "learning": (("Books", "Paper", "Ink"), ()),
    "war": (("Arms", "Tack", "Horses"), ()),
    "court": (("Garments", "Jewelry"), ()),
    "art": (("Paintings", "Jewelry"), ()),
    "food": (("Beer", "Cheese", "Preserved food"), ()),
    "inn": (("Beer", "Preserved food"), ()),
    "coast": (("Fish", "Salt"), ()),
    "port": (("Ropes", "Sails", "Boats"), ()),
    "forest": (("Wood", "Game", "Honey", "Herbs", "Charcoal"), ()),
    "mountain": (("Stone", "Wool", "Cheese", "Iron"), ()),
    "plains": (("Grain", "Cattle", "Horses"), ("desert", "tundra", "cold", "mountain")),
    "valley": (("Wine", "Fruit", "Honey"), ("cold", "tundra")),
    "desert": (("Dates", "Salt", "Camels"), ("cold",)),
    "cold": (("Furs",), ()),
    "swamp": (("Herbs", "Fish"), ()),
    "river": (("Fish", "Clay"), ()),
    "underground": (("Stone", "Gemstones", "Iron"), ()),
    "village": (("Vegetables", "Honey", "Cheese", "Cloth"), ("desert", "tundra", "underground")),
    "urban": (("Cloth", "Ceramics", "Leather", "Soap"), ()),
    "post": (("Tack", "Preserved food"), ()),
    "fort": (("Tack", "Leather"), ()),
}  # fmt: skip
STRONG = (
    "farm",
    "herd",
    "mine",
    "wood",
    "fish",
    "craft",
    "faith",
    "learning",
    "war",
    "court",
    "art",
    "food",
)  # what a settlement lives from weighs twice as much as its land
ANYWHERE = ("Cloth", "Ceramics", "Leather", "Tools", "Beer")

# What a place lacks: (good, tags that call for it: any, or none for everywhere, tags that forbid)
NEEDS: tuple[tuple[str, tuple[str, ...], tuple[str, ...]], ...] = (
    ("Salt", (), ("coast", "mine", "desert")),
    ("Iron", (), ("mine",)),
    ("Cloth", (), ("craft", "herd")),
    ("Tools", (), ("craft", "mine")),
    ("Wine", (), ("valley",)),
    ("Ceramics", (), ("craft",)),
    ("Oil", (), ()),
    ("Grain", ("desert", "mountain", "tundra", "cold", "underground", "urban", "war", "swamp"),
     ("farm",)),
    ("Wood", ("desert", "tundra", "underground", "mine", "port", "urban"), ("wood", "forest")),
    ("Stone", ("urban",), ("mine", "mountain", "underground")),
    ("Cattle", ("urban",), ("herd", "plains")),
    ("Wool", ("cold", "urban"), ("herd", "mountain")),
    ("Fruit", ("urban", "cold", "desert"), ("valley",)),
    ("Spices", ("court", "trade", "big"), ()),
    ("Silk", ("court", "big"), ()),
    ("Jewelry", ("court",), ("art",)),
    ("Incense", ("faith", "temple"), ()),
    ("Paper", ("learning", "court", "faith"), ()),
    ("Ink", ("learning",), ()),
    ("Arms", ("war", "border", "citadel"), ("craft",)),
    ("Horses", ("war", "border"), ("herd", "plains", "underground")),
    ("Hemp", ("port", "fish", "coast"), ()),
    ("Tar", ("port", "coast"), ("forest", "wood")),
    ("Ropes", ("port", "fish", "mine"), ("craft",)),
    ("Coal", ("craft", "cold"), ("mine", "forest", "desert")),
    ("Dyes", ("craft",), ()),
    ("Glass", ("urban",), ()),
    ("Candles", ("temple", "underground", "urban"), ("faith",)),
    ("Cheese", ("urban", "war"), ("farm", "herd", "village")),
)  # fmt: skip
PASSING = ("Spices", "Silk", "Salt", "Dyes", "Wine", "Furs", "Amber", "Incense", "Tin", "Wool",
           "Cloth", "Tea", "Iron", "Sugar")  # fmt: skip
CROSSINGS = frozenset({"port", "post", "crossroads", "capital", "capital_state"})

# Where a settlement with no market of its own trades: English, Spanish (a feminine noun)
SQUARE = {
    T.CAPITAL: ("the main square", "la plaza mayor"),
    T.CITY: ("the main square", "la plaza mayor"),
    T.VILLA: ("the main square", "la plaza mayor"),
    T.TRADING_POST: ("the yard beside the road", "la explanada junto al camino"),
    T.FORTIFICATION: ("the main yard", "la explanada principal"),
    T.VILLAGE: ("the village square", "la plaza del pueblo"),
}


# the own square or market, when the section has named it already: English, Spanish (feminine)
_AGAIN = (
    ("the same market", "la misma plaza"),
    ("the market", "la plaza"),
    ("the same square", "esa misma plaza"),
)


class _Writer:
    """The stream of the section, what it already said and the words of the place."""

    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.rng = derived_rng(s.seed if s.seed is not None else 0, "trade")
        self.tags = set(price_tags(s))
        market = s.prices.market if s.prices is not None else None
        districts = [d for d in s.districts if market is None or d.name != "Market Square"]
        self.district = self.rng.choice(districts) if districts else None
        if self.district is not None:
            self.tags.add("district")
        self.used: set[tx.Line] = set()
        self.squares = 0  # how many lines have named the own square or market
        self.ways: dict[str, str] = {}  # a river partner's English name: "down" or "up" of it

    def fits(self, line: tx.Line, extra: tuple[str, ...] = ()) -> bool:
        tags = self.tags | set(extra)
        if any(word in tags for word in line.avoid):
            return False
        return all(any(word in tags for word in group) for group in line.need)

    def pick(self, pool: tuple[tx.Line, ...], extra: tuple[str, ...] = ()) -> tx.Line:
        """A line that fits and was not said yet; a line of the place counts three times."""
        found = [x for x in visible(pool) if self.fits(x, extra)]
        fresh = [x for x in found if x not in self.used] or found
        line = self.rng.choices(fresh, [3 if x.need else 1 for x in fresh])[0]
        self.used.add(line)
        return line

    def words(self, good: GoodName | None = None) -> dict[str, dict[Language, str]]:
        """The marks of a line, in both languages."""
        plural = good is not None and good.plural
        many = good is not None and good.plural_es
        fem = good is not None and good.gender == "f"
        marks = {
            "it": ("them" if plural else "it", ""),
            "It": ("They" if plural else "It", ""),
            "is": ("are" if plural else "is", ""),
            "has": ("have" if plural else "has", ""),
            "s": ("" if plural else "s", ""),
            "es": ("" if plural else "es", ""),
            "lo": ("", ("las" if fem else "los") if many else ("la" if fem else "lo")),
            "n": ("", "n" if many else ""),
            "o": ("", ("as" if fem else "os") if many else ("a" if fem else "o")),
        }
        marks |= {
            "el": ("", ("ellas" if fem else "ellos") if many else ("ella" if fem else "él")),
            "le": ("", "les" if many else "le"),
            "ser": ("", "son" if many else "es"),
            "pl": ("", "s" if many else ""),
            "much": ("many" if plural else "much", ""),
            "good": (good.en, good.es) if good is not None else ("", ""),
        }
        found = {k: {Language.EN: en, Language.ES: es} for k, (en, es) in marks.items()}
        d = self.district
        found["district"] = {lang: _the_district(d, lang) for lang in Language}
        es = with_article_es("de", found["district"][Language.ES])
        found["of_district"] = {Language.EN: "", Language.ES: es}
        return found


def _the_district(d: District | None, language: Language) -> str:
    """ "the Merchant District", "el barrio militar"; a name of a map stays as it is."""
    if d is None:
        return ""
    name = district_name(d, language)
    if d.id is not None:
        called = "the district called" if language is Language.EN else "el distrito llamado"
        return f"{called} {name}"
    if language is Language.EN:
        return f"the {name}"
    article = "los" if name.startswith("Barrios") else "la" if name.startswith("Plaza") else "el"
    return f"{article} {lower_first(name)}"


def _say(line: tx.Line, language: Language, words: dict[str, dict[Language, str]]) -> str:
    text = line.en if language is Language.EN else line.es
    return text.format(**{key: value[language] for key, value in words.items()})


def _partner_words(partners: list[TradePartner]) -> dict[str, dict[Language, str]]:
    """The partners of a line, "to A, B and C" / "a A, B y C"."""
    en = [p.name.en for p in partners]
    es = [p.name.es for p in partners]

    def after(word: str) -> str:
        before = town_es if partners[0].kind == "burg" else with_article_es
        return join_list([before(word, es[0]), *es[1:]], Language.ES)

    names = {Language.EN: join_list(en, Language.EN), Language.ES: join_list(es, Language.ES)}
    return {
        "name": names,
        "to": {Language.EN: f"to {names[Language.EN]}", Language.ES: after("a")},
        "from_": {Language.EN: f"from {names[Language.EN]}", Language.ES: after("de")},
    }


def _join(language: Language, text: str) -> str:
    if language is Language.EN:
        return text
    return euphony_es(contract_es(text))


def _line(language: Language, name: str, clauses: list[str]) -> str:
    body = "; ".join(lower_first(c) for c in clauses)
    return _join(language, f"{upper_first(name)}: {body}.")


# -- the partners --------------------------------------------------------------------------------

Deal = tuple[TradePartner, str]  # the partner and the route: road, trail, sea, river or ""


def _own(w: _Writer) -> TradePartner:
    """The square where the place sells what goes nowhere, or the market of the map it belongs to."""
    s = w.s
    market = s.world.market if s.world is not None else None
    if market is not None:
        if market.is_center:
            name = LocalizedText("its own square", "su propia plaza")
            return TradePartner("own", name, market.center.id)
        centre = market.center
        return TradePartner(
            "own",
            LocalizedText(f"the market of {centre.name}", f"la plaza {_of(centre.name)}"),
            centre.id,
        )
    en, es = SQUARE[s.settlement_type]
    return TradePartner("own", LocalizedText(en, es), None)


def _of(name: str) -> str:
    return "del mercado " + town_es("de", name)


def _near_partner(n: WorldNearby) -> Deal:
    return TradePartner("burg", LocalizedText(n.name, n.name), n.id), n.by or ""


class _Partners:
    """Hands out partners, a different one each time while there are some left."""

    def __init__(self, w: _Writer) -> None:
        self.rng = w.rng
        world = w.s.world
        self.deals: list[Deal] = []
        self.weights: list[float] = []
        if world is not None and world.nearby:
            for n in world.nearby:
                self.deals.append(_near_partner(n))
                weight = {"road": 3.0, "sea": 3.0 if world.port else 1.0, "trail": 2.0}
                big = 2.0 if n.group in ("capital", "city") else 1.0
                self.weights.append(weight.get(n.by or "", 1.0) * big)
        else:
            for spot in visible(tx.PLACES):
                if w.fits(spot.line):
                    name = LocalizedText(spot.line.en, spot.line.es)
                    route, _, way = spot.route.partition(" ")
                    if way:
                        w.ways[spot.line.en] = way
                    self.deals.append((TradePartner("place", name), route))
                    self.weights.append(3.0 if spot.line.need else 1.0)
        self.left: list[int] = []

    def next(self, avoid: TradePartner | None = None) -> Deal:
        ok = [i for i, d in enumerate(self.deals) if d[0] != avoid]
        fresh = [i for i in ok if i in self.left]
        if not fresh:
            self.left = list(range(len(self.deals)))
            fresh = ok
        i = self.rng.choices(fresh, [self.weights[i] for i in fresh])[0]
        self.left.remove(i)
        return self.deals[i]


def _flow_deal(w: _Writer, burg_id: int, name: str) -> Deal:
    """The partner market of a flow of the map: the town at its centre, by the route to it."""
    world = w.s.world
    assert world is not None
    market = world.market
    if burg_id == world.id or (market is not None and burg_id == market.center.id):
        return _own(w), ""
    near = next((n for n in world.nearby if n.id == burg_id), None)
    route = near.by if near is not None and near.by else ""
    return TradePartner("burg", LocalizedText(name, name), burg_id), route


def _by_good(w: _Writer, flows: tuple[WorldFlow, ...]) -> dict[str, list[Deal]]:
    """Every partner market of each good, the largest first; the goods by their largest flow."""
    totals: dict[str, dict[tuple[str, int | None], tuple[float, Deal]]] = {}
    for f in sorted(flows, key=lambda f: (-f.amount, f.good)):
        deal = _flow_deal(w, f.partner.id, f.partner.name)
        key = (deal[0].kind, deal[0].burg)
        found = totals.setdefault(f.good, {})
        found[key] = (found.get(key, (0, deal))[0] + f.amount, deal)
    return {
        good: [d for _, d in sorted(found.values(), key=lambda x: (-x[0], x[1][0].name.en))]
        for good, found in totals.items()
    }


# -- the goods -----------------------------------------------------------------------------------


def _weighted(rng: random.Random, weights: dict[str, float], count: int) -> list[str]:
    found: list[str] = []
    left = dict(weights)
    while left and len(found) < count:
        good = rng.choices(list(left), list(left.values()))[0]
        del left[good]
        found.append(good)
    return found


def _makes(w: _Writer) -> dict[str, float]:
    weights: dict[str, float] = {}
    for tag, (goods, forbidden) in MAKES.items():
        if tag not in w.tags or w.tags & set(forbidden):
            continue
        weight = 4.0 if tag in STRONG else 2.0 if tag not in ("village", "urban") else 1.0
        for good in goods:
            weights[good] = weights.get(good, 0.0) + weight
    for good in ANYWHERE:
        weights.setdefault(good, 0.2)
    if not w.tags & {"coast", "port", "river", "water"}:
        weights.pop("Fish", None)
    return weights


def _needs(w: _Writer) -> dict[str, float]:
    return {
        good: 3.0 if wanted else 1.0
        for good, wanted, forbidden in NEEDS
        if (not wanted or w.tags & set(wanted)) and not w.tags & set(forbidden)
    }


def _priced(s: Settlement) -> tuple[list[str], list[str]]:
    """What the price list says is made here, and the imported things it says are dear."""
    made: list[str] = []
    dear: list[str] = []
    for item in s.prices.items if s.prices is not None else []:
        good = PRICED_LOCAL.get(item.key)
        if good is not None and good not in made:
            made.append(good)
        good = PRICED_IMPORT.get(item.key)
        if good is not None and item.mood == "dear" and good not in dear:
            dear.append(good)
    return made, [g for g in dear if g not in made]


@dataclass
class _Pick:
    good: str
    tags: tuple[str, ...]
    deals: list[Deal]  # the largest first
    short: bool = False  # made here, and bought as well
    sources: list[Deal] | None = None  # what passes through comes from here


Picks = tuple[list[_Pick], list[_Pick], list[_Pick]]  # sold, bought, passing through


def _has_economy(s: Settlement) -> bool:
    w = s.world
    if w is None:
        return False
    trade: WorldTrade | None = w.trade
    return bool(w.goods) or (trade is not None and bool(trade.exports or trade.imports))


def _from_map(w: _Writer) -> Picks:
    """The goods and partners of an Azgaar world with an economy."""
    world = w.s.world
    assert world is not None
    goods = sorted(world.goods or (), key=lambda g: (-g.amount, g.name))
    tags = {g.name: g.tags for g in goods}
    produced = [g.name for g in goods]
    trade = world.trade
    exports = _by_good(w, trade.exports) if trade is not None else {}
    imports = _by_good(w, trade.imports) if trade is not None else {}
    passing = [g for g in exports if g in imports and g not in produced][:2]
    through = [_Pick(g, tags.get(g, ()), exports[g], sources=imports[g]) for g in passing]
    sold = [g for g in exports if g not in passing]
    sold += [g for g in produced if g not in sold]
    sells = [_Pick(g, tags.get(g, ()), exports.get(g) or [(_own(w), "")]) for g in sold[:MOST]]
    buys = [
        _Pick(g, tags.get(g, ()), deals, short=g in produced)
        for g, deals in imports.items()
        if g not in passing
    ][:MOST]
    # what the map leaves empty comes from the place itself, and trades in its own market
    taken = set(sold) | set(imports)
    spare = _weighted(w.rng, {g: v for g, v in _makes(w).items() if g not in taken}, MOST)
    for good in spare[: max(0, LEAST - len(sells))]:
        sells.append(_Pick(good, (), [(_own(w), "")]))
        taken.add(good)
    market = world.market
    dear = [g for g in (market.dear if market is not None else ()) if g not in taken]
    spare = dear + _weighted(
        w.rng, {g: v for g, v in _needs(w).items() if g not in taken and g not in dear}, MOST
    )
    for good in spare[: max(0, LEAST - len(buys))]:
        buys.append(_Pick(good, (), [(_own(w), "")]))
    return sells, buys, through


def _from_place(w: _Writer) -> Picks:
    """The goods of the facts of the place; partners near it, or the places of its land."""
    s = w.s
    low, high = COUNT[s.settlement_type]
    partners = _Partners(w)
    priced, dear = _priced(s)
    weights = _makes(w)
    for good in dear:
        weights.pop(good, None)
    count = max(w.rng.randint(low, high), len(priced))
    sold = priced + _weighted(
        w.rng, {g: v for g, v in weights.items() if g not in priced}, count - len(priced)
    )
    needs = {g: v for g, v in _needs(w).items() if g not in sold}
    count = w.rng.randint(low, high)
    bought = dear[:MOST]
    bought += _weighted(
        w.rng, {g: v for g, v in needs.items() if g not in bought}, max(0, count - len(bought))
    )
    sells = [_Pick(g, (), [partners.next()]) for g in sold[:MOST]]
    buys = [_Pick(g, (), [partners.next()]) for g in bought]
    through: list[_Pick] = []
    world = s.world
    roads = sum(n.by == "road" for n in world.nearby) if world is not None else 0
    if (w.tags & CROSSINGS or roads >= 3) and len(partners.deals) > 1:
        free = {g: 1.0 for g in PASSING if g not in sold and g not in bought}
        for good in _weighted(w.rng, free, w.rng.choice((0, 1, 1, 2))):
            source = partners.next()
            through.append(_Pick(good, (), [partners.next(source[0])], sources=[source]))
    return sells, buys, through


# -- the words ------------------------------------------------------------------------------------


def _good(w: _Writer, slot: str, p: _Pick) -> TradeGood:
    name = good_name(p.good, p.tags)
    partners = [d[0] for d in p.deals]
    sources = [d[0] for d in p.sources or []]
    routes = {d[1] for d in p.deals}
    route = routes.pop() if len(routes) == 1 else ""  # lines of a route need all to share it
    words = w.words(name) | _partner_words(partners)
    words["square"] = words["name"]
    own = [x.kind for x in partners] == ["own"]
    if own:
        # named in full once; a line after that says which square it is in fewer words
        if w.squares:
            again = w.rng.choice(_AGAIN)
            words["square"] = {Language.EN: again[0], Language.ES: again[1]}
        w.squares += 1
    extra: tuple[str, ...] = (f"r:{route}",) if route else ()
    if partners[0].name.en in w.ways:
        extra += (f"way:{w.ways[partners[0].name.en]}",)
    if len(partners) > 1 or len(sources) > 1:
        extra += ("many",)
    if name.family == "livestock":
        extra += ("beasts",)  # they walk: no carts, packs or loads
    lines: list[tx.Line] = []
    captive = name.family == "captive"
    if slot == "sells":
        lines.append(w.pick(tx.MAKE[name.family]))
        if captive:
            lines.append(w.pick(tx.CAPTIVE_OWN if own else tx.CAPTIVE_SEND, extra))
        else:
            lines.append(w.pick(tx.OWN if own else tx.SEND, extra))
    elif slot == "buys":
        if p.short:
            lines.append(w.pick(tx.SHORT))
        if captive:
            lines.append(w.pick(tx.CAPTIVE_BUY_OWN if own else tx.CAPTIVE_BUY, extra))
        else:
            lines.append(w.pick(tx.BUY_OWN if own else tx.BUY, extra))
    else:
        source = _partner_words(sources)
        words["other"] = words["name"]
        words["name"] = source["name"]
        words["from_"] = source["from_"]
        lines.append(w.pick(tx.THROUGH, extra))
    text = [
        _line(
            language,
            name.en if language is Language.EN else name.es,
            [_say(x, language, words) for x in lines],
        )
        for language in (Language.EN, Language.ES)
    ]
    return TradeGood(
        good=p.good,
        name=LocalizedText(name.en, name.es),
        partners=partners,
        sources=sources,
        route=route,
        text=LocalizedText(*text),
    )


# -- the notes ------------------------------------------------------------------------------------


def _article_en(name: str) -> str:
    """ "The Grey Star" in the middle of a sentence is "the Grey Star"."""
    return "the " + name[4:] if name.startswith("The ") else name


def _faction_words(name: LocalizedText) -> dict[str, dict[Language, str]]:
    name = LocalizedText(_article_en(name.en), name.es)
    return {
        "name": {Language.EN: name.en, Language.ES: name.es},
        "of": {Language.EN: f"of {name.en}", Language.ES: with_article_es("de", name.es)},
        "from_f": {Language.EN: f"from {name.en}", Language.ES: with_article_es("de", name.es)},
        "to_f": {Language.EN: f"to {name.en}", Language.ES: with_article_es("a", name.es)},
    }


def _note(
    w: _Writer, line: tx.Line, words: dict[str, dict[Language, str]], secret: bool = False
) -> TradeNote:
    text = [_join(lang, _say(line, lang, words)) for lang in (Language.EN, Language.ES)]
    return TradeNote(LocalizedText(*(upper_first(t) for t in text)), secret)


def _map_note(w: _Writer) -> TradeNote | None:
    """What the market of the map holds dear and cheap, and the tax of the state."""
    world = w.s.world
    if world is None:
        return None
    text: dict[Language, list[str]] = {Language.EN: [], Language.ES: []}
    market = world.market
    if market is not None and (market.dear or market.cheap):
        pool = (
            tx.DEAR_CHEAP
            if market.dear and market.cheap
            else tx.DEAR_ONLY
            if market.dear
            else tx.CHEAP_ONLY
        )
        line = w.pick(pool)
        for lang in text:
            names = []
            for goods in (market.dear, market.cheap):
                found = [good_name(g) for g in goods[:3]]
                names.append(
                    join_list([g.en if lang is Language.EN else g.es for g in found], lang)
                )
            text[lang].append(
                line_of(line, lang).format(market=market.center.name, dear=names[0], cheap=names[1])
            )
    if world.sales_tax is not None:
        percent = round(world.sales_tax * 100)
        line = w.pick(tx.TAX if percent else tx.NO_TAX)
        for lang in text:
            shown = f"{percent}%" if lang is Language.EN else f"{percent} %"
            text[lang].append(line_of(line, lang).format(tax=shown))
    if not text[Language.EN]:
        return None
    return TradeNote(
        LocalizedText(*(_join(lang, " ".join(text[lang])) for lang in (Language.EN, Language.ES)))
    )


def line_of(line: tx.Line, language: Language) -> str:
    return line.en if language is Language.EN else line.es


def _notes(w: _Writer) -> list[TradeNote]:
    """One or two notes: who holds the trade (for the game master only when that is a secret),
    and what the map says of the market or a custom of the place."""
    s = w.s
    env = environment(s)
    crime = CRIME.get(s.crime_rate.label, 1.0) > 1.1
    hidden = sorted(
        (f for f in s.society.factions if not f.public and f.kind in tx.HOLDER),
        key=lambda f: (-f.influence, f.id),
    )
    holder: TradeNote | None = None
    kinds: list[str] = [k for k in ("merchants", "guild") if k in env.factions]
    kinds = kinds or [k for k in ("noble", "temple") if k in env.factions]
    if kinds:
        kind = w.rng.choice(kinds)
        words = _faction_words(env.factions[kind][0].name)
        holder = _note(w, w.pick(tx.HOLDER[kind]), words)
    secret: TradeNote | None = None
    if hidden:
        secret = _note(w, w.pick(tx.HIDDEN), _faction_words(hidden[0].name), True)
    elif "criminal" in env.factions:
        words = _faction_words(env.factions["criminal"][0].name)
        secret = _note(w, w.pick(tx.HOLDER["criminal"]), words, True)
    elif crime:
        secret = _note(w, w.pick(tx.SECRET), {}, True)
    custom = _note(w, w.pick(tx.NOTE), {})
    first = secret or holder or custom
    second = _map_note(w) or (holder if secret is not None else None)
    if second is None and first is not custom:
        second = custom
    return [first] if second is None else [first, second]


def build_trade(s: Settlement) -> Trade:
    """The trade of a finished settlement, after its prices (version 21 and later)."""
    assert current() >= FROM
    w = _Writer(s)
    sells, buys, through = _from_map(w) if _has_economy(s) else _from_place(w)
    return Trade(
        sells=[_good(w, "sells", p) for p in sells],
        buys=[_good(w, "buys", p) for p in buys],
        through=[_good(w, "through", p) for p in through],
        notes=_notes(w),
    )


def partner_ids(trade: Trade | None) -> list[int]:
    """The ids of the burgs of the world that the trade names, in the order it names them."""
    if trade is None:
        return []
    found = []
    for good in (*trade.sells, *trade.buys, *trade.through):
        for partner in (*good.sources, *good.partners):
            if partner.burg is not None:
                found.append(partner.burg)
    return list(dict.fromkeys(found))


SECRET_HEADING = {Language.EN: "TRADE SECRETS", Language.ES: "LO QUE NO CUENTA EL COMERCIO"}
# What the heading of the game master's part adds when there is one
SECRET_NOTE = {
    Language.EN: "and what goes on behind the trade",
    Language.ES: "y lo que hay detrás del comercio",
}


def trade_master(s: Settlement, language: Language) -> str:
    """The secret notes on the trade, for the game master; nothing without them."""
    notes = s.trade.notes if s.trade is not None else []
    lines = [f"- {n.text.get(language)}" for n in notes if n.secret]
    return f"{SECRET_HEADING[language]}:\n" + "\n".join(lines) if lines else ""


# -- the section ----------------------------------------------------------------------------------


def trade_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report: what is made and sold, bought, passing through and the
    public notes (the secret ones are told to the game master, see ``trade_master``)."""
    if s.trade is None:
        return None
    lab = LABELS[language]
    blocks = []
    for key in ("sells", "buys", "through"):
        goods = getattr(s.trade, key)
        if goods:
            entries = tuple(Item(g.text.get(language)) for g in goods)
            blocks.append(Items(entries, lab[key], "colon"))
    notes = [n for n in s.trade.notes if not n.secret]
    if notes:
        entries = tuple(Item(n.text.get(language)) for n in notes)
        blocks.append(Items(entries, lab["notes"], "colon"))
    return Section(HEADING[language], tuple(blocks))
