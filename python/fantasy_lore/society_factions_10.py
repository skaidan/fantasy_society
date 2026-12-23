"""The kinds of faction of content version 10: where each can appear and who can lead it.

Thirty-six kinds (``faction_goals.NEW_KINDS``) join the fourteen of the first versions (their texts are in ``faction_goals_10``,
their names and phrases come with them). A kind has a predicate on the data of the settlement
(``eligible``), a score for each person (``fit``: the leader is the person who fits best), a
weight and a way to be public or hidden. Like the older kinds they read labels of the tables and
the type, never a description, and they claim nothing the map could deny.
"""

import random
from dataclasses import dataclass, field

from .map_rules import lacks
from .models import Settlement, SettlementType
from .society_notables_10 import CALLING

T = SettlementType

# Kinds that are always hidden, and the chance that each of the others is
ALWAYS_HIDDEN = frozenset({"smugglers", "cult", "heretics", "spies", "relic_dealers"})
HIDDEN_CHANCE = {
    "gamblers": 0.7, "forbidden": 0.7, "beggars": 0.25, "gravediggers": 0.3, "youth_gang": 0.4,
    "loyalists": 0.5, "followers": 0.4,
}  # fmt: skip
# Kinds that follow the crime rate of the settlement, like a band of criminals
CRIME_KINDS = frozenset({"smugglers", "gamblers"})
# The weight of the kinds that do not follow the crime rate (the common ones weigh 2 to 3)
WEIGHT = {
    "mercenaries": 1.5, "cult": 1, "rival_house": 2, "artists": 1.5, "beggars": 1.5,
    "heretics": 1, "healers": 1.5, "moneylenders": 1.5, "charity": 2, "reformers": 1.5,
    "foreigners": 1.5, "hunters": 2, "spies": 1, "forbidden": 1, "monster_hunters": 1,
    "wardens": 1.5, "carters": 1.5, "brewers": 1.5, "widows": 1, "duellists": 1, "troupe": 1.5,
    "pilgrims": 1.5, "ratcatchers": 1, "gravediggers": 1, "alchemists": 1.5, "youth_gang": 1,
    "debtors": 1.5, "loyalists": 1, "followers": 1, "relic_dealers": 1, "knights": 1,
    "midwives": 1.5, "watchmen": 1.5, "letterwriters": 1.5,
}  # fmt: skip

HEALER_STOCK = frozenset({"Herbalist", "Healer", "Healers", "Master Healers"})
DRINK_STOCK = frozenset({"Tavern", "Inn", "Grand Inns", "Lodging"})
GUARD_STOCK = frozenset({"Hired Blades", "Guard Hire", "Guard Companies"})
MONEY_STOCK = frozenset({"Bank", "Banking", "Banking Houses", "Moneylender", "Caravan Master"})
MONEY_SPECIALTIES = frozenset({"Trade Hub", "Commercial Hub"})
SCHOLAR_STOCK = frozenset({
    "Library", "Scribe", "Mage's Tower", "Mage Shop", "Mages Guild", "Scholars", "Alchemist",
    "Artificer",
})  # fmt: skip
SCHOLAR_SPECIALTIES = frozenset({"Academic Center", "Cultural Center"})
ROAD_STOCK = frozenset({"Caravan Master", "Guides", "Stable", "Stables"})
FOOD_STOCK = frozenset({"Baker", "Tavern", "Miller", "Inn"})
MAGE_STOCK = frozenset({"Alchemist", "Mage Shop", "Mage's Tower", "Mages Guild", "Artificer"})
SMALL = (T.VILLAGE, T.TRADING_POST, T.FORTIFICATION, T.VILLA)


def eligible(
    kind: str, s: Settlement, stock: set[str], rank: int, crime: int, tier: int, noble: bool
) -> bool:
    """Whether the data of the settlement supports a faction of this kind.

    ``rank`` is the size of the type (0 village to 4 capital), ``crime`` its crime level (0 to 4),
    ``tier`` the wealth tier and ``noble`` whether a noble faction would be eligible.
    """
    kind_type = s.settlement_type
    if kind == "smugglers":
        return crime >= 1 and (rank >= 1 or crime >= 3)
    if kind == "mercenaries":
        return bool(stock & GUARD_STOCK) or rank >= 3
    if kind == "cult":
        return rank >= 1
    if kind == "rival_house":
        return noble and rank >= 2
    if kind == "artists":
        return "Artist" in stock or rank >= 3 or s.specialty.label in SCHOLAR_SPECIALTIES
    if kind == "beggars":
        return tier <= 1 or crime >= 2 or rank >= 3
    if kind == "heretics":
        return bool(s.worship_places) and rank >= 1
    if kind == "healers":
        return bool(stock & HEALER_STOCK)
    if kind == "gamblers":
        return crime >= 1 and (bool(stock & DRINK_STOCK) or rank >= 3)
    if kind == "moneylenders":
        return not lacks(s, "merchant_house") and (
            bool(stock & MONEY_STOCK) or s.specialty.label in MONEY_SPECIALTIES or rank >= 3
        )
    if kind == "charity":
        return bool(s.worship_places)
    if kind == "reformers":
        return rank >= 2
    if kind == "foreigners":
        return kind_type is T.TRADING_POST or rank >= 3
    if kind == "hunters":
        return kind_type in SMALL
    if kind == "spies":
        return rank >= 1
    if kind == "forbidden":
        return bool(stock & SCHOLAR_STOCK) or s.specialty.label in SCHOLAR_SPECIALTIES or rank >= 3
    return _eligible_more(kind, s, stock, rank, crime, tier, noble)


def _eligible_more(
    kind: str, s: Settlement, stock: set[str], rank: int, crime: int, tier: int, noble: bool
) -> bool:
    kind_type = s.settlement_type
    law = s.law_enforcement.label not in ("", "None")
    if kind == "monster_hunters":
        return rank <= 3
    if kind == "wardens":
        return kind_type is T.TRADING_POST or bool(stock & ROAD_STOCK)
    if kind == "carters":
        return kind_type is T.TRADING_POST or bool(stock & ROAD_STOCK) or rank >= 3
    if kind == "brewers":
        return bool(stock & FOOD_STOCK)
    if kind == "widows":
        return rank >= 1
    if kind == "duellists":
        return rank >= 2 and (noble or bool(stock & GUARD_STOCK) or rank >= 3)
    if kind == "troupe":
        return rank >= 2 or "Artist" in stock
    if kind == "pilgrims":
        return bool(s.worship_places) and rank >= 1
    if kind == "ratcatchers":
        return rank >= 1
    if kind == "gravediggers":
        return bool(s.worship_places) or rank >= 2
    if kind == "alchemists":
        return bool(stock & MAGE_STOCK) or s.specialty.label in SCHOLAR_SPECIALTIES
    if kind == "youth_gang":
        return rank >= 2 or crime >= 2
    if kind == "debtors":
        return tier <= 1 or crime >= 2 or rank >= 3
    if kind == "loyalists":
        return rank >= 2
    if kind == "followers":
        return bool(s.worship_places) and rank >= 1
    if kind == "relic_dealers":
        return bool(s.worship_places) and rank >= 2
    if kind == "knights":
        return noble or kind_type is T.FORTIFICATION
    if kind == "midwives":
        return bool(stock & HEALER_STOCK) or rank >= 2
    if kind == "watchmen":
        return law and rank >= 1
    if kind == "letterwriters":
        return bool(stock & {"Scribe", "Library"}) or rank >= 3
    return False


@dataclass(frozen=True)
class Rule:
    """How well a person leads a kind: the best score of the role, of the family of the place
    they keep and of their calling, a bonus for the standing of their family, and a floor for
    anybody else who is not barred (``floor``)."""

    role: dict[str, int] = field(default_factory=dict)
    family: dict[str, int] = field(default_factory=dict)
    calling: dict[str, int] = field(default_factory=dict)
    standing: dict[str, int] = field(default_factory=dict)
    floor: int = 0


RULES: dict[str, Rule] = {
    "smugglers": Rule(
        {"law": 2, "officer": 2},
        {"intrigue": 6, "travel": 5, "stables": 4, "inn": 4, "tavern": 4, "food": 2, "stores": 2},
        {"fixer": 6, "road": 5, "trade": 2},
        {"poor": 1, "common": 1},
    ),
    "mercenaries": Rule(
        {"officer": 2}, {"guards": 3, "smith": 2}, {"soldier": 6}, {"common": 1, "poor": 1}
    ),
    "cult": Rule(
        {},
        {"shrine": 3, "grove": 4, "mage": 3, "library": 2, "scribe": 2, "healer": 2},
        {"faith": 4, "scholar": 3, "healer": 2, "fixer": 1},
        {"poor": 1},
        floor=1,
    ),
    "rival_house": Rule({"councillor": 5, "informal_leader": 4}, {}, {"noble": 6, "elder": 3}, {}),
    "artists": Rule({}, {"craft": 5, "tavern": 3, "inn": 2}, {"art": 6}, {"craft": 1}),
    "beggars": Rule({}, {"shrine": 1}, {"beg": 6}, {"poor": 3, "common": 1}),
    "heretics": Rule(
        {"worship": 1},
        {"shrine": 3, "library": 3, "scribe": 3},
        {"faith": 5, "scholar": 3},
        {"poor": 1},
    ),
    "healers": Rule(
        {"worship": 3}, {"healer": 6, "temple": 2, "shrine": 2, "grove": 3}, {"healer": 6}, {}
    ),
    "gamblers": Rule(
        {}, {"tavern": 6, "inn": 4, "intrigue": 4, "stables": 2}, {"fixer": 4}, {"poor": 1}
    ),
    "moneylenders": Rule(
        {}, {"bank": 6, "stores": 3, "travel": 2}, {"money": 6, "trade": 3}, {"merchant": 1}
    ),
    "charity": Rule(
        {"worship": 5},
        {"healer": 3, "shrine": 3, "temple": 3, "food": 2},
        {"faith": 3, "healer": 3, "elder": 2},
        {},
    ),
    "reformers": Rule(
        {"councillor": 4, "informal_leader": 5},
        {"scribe": 5, "library": 4},
        {"law": 6, "scholar": 4},
        {"common": 1, "craft": 1},
        floor=1,
    ),
    "foreigners": Rule(
        {"informal_leader": 2},
        {"inn": 4, "travel": 5, "stores": 3, "stables": 2},
        {"foreign": 6},
        {"merchant": 1},
    ),
    "hunters": Rule(
        {}, {"food": 2, "stables": 2, "stores": 1}, {"hunt": 6}, {"poor": 1, "common": 1}
    ),
    "spies": Rule(
        {"law": 2, "officer": 2},
        {"inn": 3, "scribe": 4, "tavern": 3, "travel": 3},
        {"scholar": 3, "trade": 2},
        {},
        floor=1,
    ),
    "forbidden": Rule({}, {"library": 6, "mage": 6, "scribe": 4}, {"scholar": 6}, {}),
    "monster_hunters": Rule(
        {"officer": 1}, {"guards": 2}, {"hunt": 6, "soldier": 5}, {"common": 1, "poor": 1}
    ),
    "wardens": Rule(
        {"officer": 2}, {"travel": 6, "stables": 5, "inn": 3}, {"road": 5, "soldier": 3}, {}
    ),
    "carters": Rule({}, {"stables": 5, "travel": 4, "stores": 2}, {"road": 6}, {"common": 1}),
    "brewers": Rule({}, {"food": 6, "tavern": 5, "inn": 2}, {}, {"common": 1, "craft": 1}),
    "widows": Rule({}, {"healer": 2}, {"elder": 5, "healer": 3}, {"common": 1}, floor=1),
    "duellists": Rule({"officer": 2}, {"guards": 3, "smith": 2}, {"soldier": 5, "noble": 5}, {}),
    "troupe": Rule({}, {"tavern": 4, "inn": 3, "craft": 2}, {"art": 6}, {"common": 1}),
    "pilgrims": Rule(
        {"worship": 2}, {"inn": 5, "shrine": 4, "temple": 3, "tavern": 2}, {"faith": 3}, {}
    ),
    "ratcatchers": Rule(
        {}, {}, {"fixer": 2, "hunt": 4, "beg": 2}, {"poor": 2, "common": 1, "noble": -1}, floor=1
    ),
    "gravediggers": Rule(
        {}, {"shrine": 5, "temple": 3, "grove": 3}, {"faith": 3}, {"poor": 2, "noble": -1}, floor=1
    ),
    "alchemists": Rule(
        {}, {"mage": 6, "library": 3, "healer": 3, "scribe": 2}, {"scholar": 5, "healer": 3}, {}
    ),
    "youth_gang": Rule(
        {},
        {},
        {"fixer": 3, "beg": 3},
        {"poor": 3, "common": 2, "noble": -1, "merchant": -1},
        floor=1,
    ),
    "debtors": Rule(
        {},
        {},
        {"law": 6, "craft": 3},
        {"common": 2, "craft": 2, "poor": 1, "noble": -1, "merchant": -1},
        floor=1,
    ),
    "loyalists": Rule(
        {"councillor": 3, "officer": 3}, {}, {"noble": 5, "soldier": 4, "elder": 5}, {}
    ),
    "followers": Rule({}, {"shrine": 2}, {"faith": 6}, {"poor": 2}),
    "relic_dealers": Rule(
        {},
        {"shrine": 3, "mage": 3, "bank": 2, "travel": 3},
        {"fixer": 5, "trade": 4, "faith": 3, "money": 3},
        {},
    ),
    "knights": Rule({"officer": 3}, {"guards": 2}, {"noble": 5, "soldier": 5}, {}),
    "midwives": Rule({"worship": 1}, {"healer": 6}, {"healer": 6, "elder": 2}, {}),
    "watchmen": Rule({"law": 5, "officer": 5}, {"guards": 5}, {}, {}),
    "letterwriters": Rule({}, {"scribe": 6, "library": 4}, {"scholar": 5, "law": 3}, {}),
}
# People that no new kind takes: the ruler leads none of them
BARRED = frozenset({"ruler"})
# Roles that a floor never reaches: the people of the order and of the altar have their own work
NO_FLOOR = frozenset({"ruler", "law", "officer", "worship"})


def fit(kind: str, role: str, family: str, standing: str, profession: str) -> int:
    """How well a person fits to lead a faction of the new ``kind`` (0 when not at all)."""
    if role in BARRED:
        return 0
    rule = RULES[kind]
    best = rule.role.get(role, 0)
    if role == "keeper":
        best = max(best, rule.family.get(family, 0))
    best = max(best, rule.calling.get(CALLING.get(profession, ""), 0))
    if best == 0:
        best = rule.floor if role not in NO_FLOOR else 0
    return max(0, best + rule.standing.get(standing, 0)) if best else 0


def is_public(kind: str, rng: random.Random) -> bool:
    """Whether a faction of this new kind is known to exist (the draw is made for the kinds
    that may be either)."""
    if kind in ALWAYS_HIDDEN:
        return False
    chance = HIDDEN_CHANCE.get(kind)
    return True if chance is None else rng.random() >= chance
