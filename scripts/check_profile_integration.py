"""End-to-end check: the settlement generated from a city profile matches the profile.

Usage: python scripts/check_profile_integration.py PROFILE.json SETTLEMENT.json
"""

import json
import sys
from pathlib import Path
from typing import Any

from fantasy_lore.profile_rules import INN_LIKE, RIVER_LOCATIONS, TAVERN_LIKE, WATER_LOCATIONS


def check(profile: dict[str, Any], settlement: dict[str, Any]) -> list[str]:
    """Every way in which ``settlement`` disagrees with ``profile`` (empty when it matches)."""
    problems = []
    buildings = profile["buildings"]
    features = profile["features"]

    if settlement["name"] != profile["name"]:
        problems.append(f"name {settlement['name']!r} != {profile['name']!r}")
    if profile["districts"]:
        if [d["name"] for d in settlement["districts"]] != [d["name"] for d in profile["districts"]]:
            problems.append("district names differ from the profile")
        if [d["id"] for d in settlement["districts"]] != [d["id"] for d in profile["districts"]]:
            problems.append("district ids differ from the profile")
    temples = buildings.get("temple", 0)
    if len(settlement["worship_places"]) > temples:
        problems.append(f"{len(settlement['worship_places'])} worship places for {temples} temples")

    names = set(settlement["services"]) | set(settlement["shops"])
    if not buildings.get("inn") and names & INN_LIKE:
        problems.append(f"{sorted(names & INN_LIKE)} without an inn on the map")
    if not buildings.get("tavern") and names & TAVERN_LIKE:
        problems.append("a tavern without a tavern on the map")

    location = settlement["location"]["label"]
    wanted = (RIVER_LOCATIONS if features["river"] else frozenset()) | (
        WATER_LOCATIONS if features["water"] else frozenset()
    )
    if wanted and location not in wanted:
        problems.append(f"location {location!r} does not fit the river/water of the map")
    if not wanted and location in RIVER_LOCATIONS | WATER_LOCATIONS:
        problems.append(f"location {location!r} needs a river or water the map does not have")

    if not settlement["lore"]["en"].strip() or not settlement["lore"]["es"].strip():
        problems.append("empty lore")
    return problems


def main(profile_path: str, settlement_path: str) -> int:
    profile = json.loads(Path(profile_path).read_text(encoding="utf-8"))
    settlement = json.loads(Path(settlement_path).read_text(encoding="utf-8"))
    problems = check(profile, settlement)
    for problem in problems:
        print(f"FAIL: {problem}", file=sys.stderr)
    if not problems:
        print(
            f"OK: {settlement['name']} ({settlement['settlement_type']}), "
            f"{len(settlement['districts'])} districts, "
            f"{len(settlement['worship_places'])} worship places, "
            f"location {settlement['location']['label']}"
        )
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
