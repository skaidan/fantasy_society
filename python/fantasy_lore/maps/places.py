"""Where the shops, services and worship places stand (phase 6, step 2).

When the city profile says what each district has (``District.buildings``), every shop, service
and worship place that needs a building goes to a district of the map; without those counts
nothing is placed and nothing else changes. The choice has a random stream of its own
(``derived_rng(seed, "map-places")``), drawn after the notable places are chosen and before the
people are built, so no other field depends on it.

Each kind of place has a rule, found by its family (``places.ENTRIES``) or, for a few entries
that differ from their family, by the label itself. A rule names the building types that the
place needs and, when no district has any of them, the district types (and wealth) that suit it:

| Kind of place                          | Building types (weight: how many)        | Else district type (wealth)        |
|----------------------------------------|------------------------------------------|------------------------------------|
| temple, cathedral, chapel              | temple                                   | temple                             |
| shrine, altar, cult or sacred site     | temple                                   | temple, residential, mixed         |
| sacred grove                           | -                                        | residential, mixed, craftsman (poor, modest) |
| tavern                                 | tavern                                   | mixed, residential, merchant (poor, modest) |
| inn, lodging, grand inns               | inn                                      | merchant, mixed                    |
| stables                                | inn, warehouse                           | merchant, mixed, industrial        |
| baker, butcher                         | market                                   | residential, mixed, craftsman      |
| miller                                 | mill                                     | industrial, craftsman              |
| smiths and armorers                    | forge, craftsman workshop                | craftsman, industrial              |
| other crafts                           | craftsman workshop                       | craftsman, industrial, mixed       |
| mages, alchemists, artificers          | -                                        | merchant, noble, administrative, mixed (wealthy) |
| banks, moneylenders                    | merchant house                           | merchant, noble (wealthy)          |
| healers, herbalists                    | -                                        | residential, mixed, temple (poor, modest) |
| library, scribe                        | administrative                           | administrative, merchant, noble, temple |
| caravan master, guides                 | merchant house, warehouse                | merchant, mixed                    |
| guard hire, hired blades               | guardhouse                               | administrative, mixed              |
| information broker, thieves den        | -                                        | mixed, residential, industrial (poor) |
| quartermaster                          | warehouse, guardhouse                    | administrative, mixed, industrial  |

A district where nobody lives gets only a temple or a shrine (a temple of the map can stand
on its own); every other place goes where people live. A kind with no match in any district
(the map has the building, but outside every district) is simply not placed. The labels of the
tables are compared, never their descriptions. Entries that are an area or people, not a place
(``places.NEVER_NOTABLE``), have no rule and are never placed.
"""

from dataclasses import dataclass

from ..dice import derived_rng
from ..models import District, Settlement
from ..places import ENTRIES, family_of
from ..society_constraints import place_flags


@dataclass(frozen=True)
class Rule:
    """What a kind of place needs: building types, else district types (and wealth)."""

    buildings: tuple[str, ...] = ()
    types: tuple[str, ...] = ()
    wealth: tuple[str, ...] = ()
    empty_ok: bool = False  # may stand in a district where nobody lives


RICH, MODEST, POOR = "Rich", "Moderate", "Poor"

FAMILY_RULES: dict[str, Rule] = {
    "temple": Rule(("temple",), ("temple",), empty_ok=True),
    "shrine": Rule(("temple",), ("temple", "residential", "mixed"), empty_ok=True),
    "grove": Rule((), ("residential", "mixed", "craftsman"), (POOR, MODEST)),
    "tavern": Rule(("tavern",), ("mixed", "residential", "merchant"), (POOR, MODEST)),
    "inn": Rule(("inn",), ("merchant", "mixed")),
    "stables": Rule(("inn", "warehouse"), ("merchant", "mixed", "industrial")),
    "food": Rule(("market",), ("residential", "mixed", "craftsman")),
    "smith": Rule(("forge", "craftsman_workshop"), ("craftsman", "industrial")),
    "craft": Rule(("craftsman_workshop",), ("craftsman", "industrial", "mixed")),
    "mage": Rule((), ("merchant", "noble", "administrative", "mixed"), (RICH,)),
    "bank": Rule(("merchant_house",), ("merchant", "noble"), (RICH,)),
    "healer": Rule((), ("residential", "mixed", "temple"), (POOR, MODEST)),
    "library": Rule(("administrative",), ("administrative", "merchant", "noble", "temple")),
    "scribe": Rule(("administrative",), ("administrative", "merchant", "noble", "temple")),
    "travel": Rule(("merchant_house", "warehouse"), ("merchant", "mixed")),
    "guards": Rule(("guardhouse",), ("administrative", "mixed")),
    "intrigue": Rule((), ("mixed", "residential", "industrial"), (POOR,)),
    "stores": Rule(("warehouse", "guardhouse"), ("administrative", "mixed", "industrial")),
}

# Entries that differ from their family
KIND_RULES: dict[str, Rule] = {
    "Miller": Rule(("mill",), ("industrial", "craftsman")),
}

GROUP_KEYS = {"shop": "shops", "service": "services", "worship": "worship"}


def rule_for(kind: str) -> Rule | None:
    """The rule of an entry, or None when it needs no building of its own (an area, people)."""
    if kind in KIND_RULES:
        return KIND_RULES[kind]
    return FAMILY_RULES[family_of(kind)] if kind in ENTRIES else None


def candidates(rule: Rule, districts: list[District]) -> tuple[list[int], list[int]]:
    """(districts, weights) where a place with this rule may stand; both empty when none does.

    The weight is the number of matching buildings; when no district has any, a district of a
    suitable type (twice as likely when its wealth suits too).
    """
    live = [i for i, d in enumerate(districts) if d.inhabitants != 0 or rule.empty_ok]
    counts = [(i, sum(districts[i].buildings.get(b, 0) for b in rule.buildings)) for i in live]
    counts = [(i, n) for i, n in counts if n > 0]
    if counts:
        return [i for i, _ in counts], [n for _, n in counts]
    fitting = [i for i in live if districts[i].type in rule.types]
    return fitting, [2 if districts[i].character in rule.wealth else 1 for i in fitting]


def fits(kind: str, district: District) -> bool:
    """Whether a place of this kind may stand in this district (the same rule as the choice)."""
    rule = rule_for(kind)
    if rule is None or (district.inhabitants == 0 and not rule.empty_ok):
        return False
    if any(district.buildings.get(b, 0) for b in rule.buildings):
        return True
    return district.type in rule.types


def has_counts(settlement: Settlement) -> bool:
    """Whether the map says what each district has (a profile with per-district counts)."""
    return any(d.buildings for d in settlement.districts)


def place_in_districts(settlement: Settlement) -> None:
    """Give every notable place, shop, service and worship place a district, when the map says
    what the districts have; otherwise leave everything as it is."""
    settlement.place_districts = {}
    for place in settlement.notable_places:
        place.district = None
    if not has_counts(settlement):
        return
    districts = settlement.districts
    rng = derived_rng(settlement.seed if settlement.seed is not None else 0, "map-places")

    def choose(kind: str) -> int | None:
        rule = rule_for(kind)
        if rule is None:
            return None
        where, weights = candidates(rule, districts)
        return rng.choices(where, weights)[0] if where else None

    for place in settlement.notable_places:
        place.district = choose(place.kind)
    sites: dict[str, dict[str, int]] = {key: {} for key in GROUP_KEYS.values()}
    for group, items in (
        ("shop", settlement.shops),
        ("service", settlement.services),
        ("worship", settlement.worship_places),
    ):
        site = sites[GROUP_KEYS[group]]
        for kind in items:
            if kind in site:
                continue
            notable = next(
                (p for p in settlement.notable_places if p.group == group and p.kind == kind),
                None,
            )
            index = notable.district if notable is not None else choose(kind)
            if index is not None:
                site[kind] = index
    settlement.place_districts = {key: site for key, site in sites.items() if site}


def keep_households_at_home(settlement: Settlement) -> None:
    """A place whose story needs the keeper's household stands in the district where that
    household lives: if the keeper lives elsewhere, the place moves there when a place of its kind may stand there and is
    left without a district when it does not (never a place that contradicts its keeper)."""
    for person in settlement.society.people:
        if person.place is None or person.district is None:
            continue
        place = settlement.notable_places[person.place]
        if place.district is None or place.district == person.district:
            continue
        if not place_flags(place) & {"together", "children"}:
            continue
        home = person.district
        rule = rule_for(place.kind)
        possible = candidates(rule, settlement.districts)[0] if rule is not None else []
        place.district = home if home in possible else None
        site = settlement.place_districts.get(GROUP_KEYS[place.group], {})
        if place.district is None:
            site.pop(place.kind, None)
        else:
            site[place.kind] = place.district
        if not site:
            settlement.place_districts.pop(GROUP_KEYS[place.group], None)
        elif GROUP_KEYS[place.group] not in settlement.place_districts:
            settlement.place_districts[GROUP_KEYS[place.group]] = site
