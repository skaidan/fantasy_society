"""End-to-end check: the settlement generated from a city profile matches the profile.

Usage: python scripts/check_profile_integration.py PROFILE.json SETTLEMENT.json
"""

import json
import sys
from pathlib import Path


def main(profile_path: str, settlement_path: str) -> int:
    profile = json.loads(Path(profile_path).read_text(encoding="utf-8"))
    settlement = json.loads(Path(settlement_path).read_text(encoding="utf-8"))
    problems = []

    if settlement["name"] != profile["name"]:
        problems.append(f"name {settlement['name']!r} != {profile['name']!r}")
    if [d["name"] for d in settlement["districts"]] != [d["name"] for d in profile["districts"]]:
        problems.append("district names differ from the profile")
    if [d["id"] for d in settlement["districts"]] != [d["id"] for d in profile["districts"]]:
        problems.append("district ids differ from the profile")
    temples = profile["buildings"].get("temple", 0)
    if len(settlement["worship_places"]) > temples:
        problems.append(f"{len(settlement['worship_places'])} worship places for {temples} temples")
    if not profile["buildings"].get("inn") and "Inn" in settlement["services"] + settlement["shops"]:
        problems.append("an inn without an inn on the map")
    if not settlement["lore"]["en"].strip() or not settlement["lore"]["es"].strip():
        problems.append("empty lore")

    for problem in problems:
        print(f"FAIL: {problem}", file=sys.stderr)
    if not problems:
        print(
            f"OK: {settlement['name']} ({settlement['settlement_type']}), "
            f"{len(settlement['districts'])} districts, "
            f"{len(settlement['worship_places'])} worship places"
        )
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
