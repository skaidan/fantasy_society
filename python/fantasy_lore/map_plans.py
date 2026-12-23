"""The building of each notable place, and the link to its plan (phase 12, step 6).

When the city profile lists the public buildings of a district (``District.public_buildings``),
each notable place that stands in a district gets one building of a type that suits it: the
profile's own building, so its index and plan URL are the ones ``fantasy-city plans`` writes.
Nothing is drawn: the choice is a stable hash of the place's identity (``kind``, English name and
the seed) and the building's index, so no other field of the settlement can move. Two places
never share a building. A place with no matching building in its district gets none, and a
profile without the list (an older one, a dice-rolled map, a world) changes nothing at all.

The types that suit a place are the public types among those of its rule (``map_places.Rule``):
a temple or a shrine, a tavern, an inn or stables, a baker or butcher (the market), a library
or scribe, guards or a quartermaster (the guardhouse). Households are not given a building yet.
"""

import hashlib

from .map_places import rule_for
from .models import NotablePlace, PublicBuilding, Settlement

PUBLIC_TYPES = frozenset({"temple", "tavern", "inn", "market", "guardhouse", "administrative"})


def identity(settlement: Settlement, place: NotablePlace) -> str:
    """The stable key of a place: its kind, its English name and the seed of the settlement."""
    seed = settlement.seed if settlement.seed is not None else 0
    return f"place:{seed}:{place.kind}:{place.name.en}"


def _rank(key: str, building: PublicBuilding) -> int:
    """Where a building falls for a place: the lowest rank is chosen."""
    return int(hashlib.sha256(f"{key}:{building.index}".encode()).hexdigest(), 16)


def place_buildings(settlement: Settlement) -> None:
    """Give each notable place with a district its building (and plan), when the map lists them.

    Run after the districts of the places are final. A place keeps no building it had before.
    """
    for place in settlement.notable_places:
        place.building = None
        place.plan = None
    if not any(d.public_buildings for d in settlement.districts):
        return
    taken: set[int] = set()
    for place in settlement.notable_places:
        rule = rule_for(place.kind)
        if place.district is None or rule is None:
            continue
        wanted = PUBLIC_TYPES.intersection(rule.buildings)
        key = identity(settlement, place)
        free = [
            b
            for b in settlement.districts[place.district].public_buildings
            if b.type in wanted and b.index not in taken
        ]
        if not free:
            continue
        chosen = min(free, key=lambda b: (_rank(key, b), b.index))
        taken.add(chosen.index)
        place.building = chosen.index
        place.plan = chosen.plan
