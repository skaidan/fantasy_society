"""Helpers shared by the tests: the committed profiles, a cache of settlements and the goldens."""

from __future__ import annotations

import copy
import json
import os
import re
from collections.abc import Callable
from functools import cache
from pathlib import Path
from typing import Any

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.city_profile import CityProfile, load_city_profile, parse_city_profile
from fantasy_lore.encounters import HEADING as ENCOUNTERS_HEADING
from fantasy_lore.models import Settlement

PROFILE_DIR = Path(__file__).resolve().parents[2] / "data" / "city_profiles"
PROFILES = ["underhill", "moonlight", "greenway_wharf"]
SYSTEM = EnclaveGenerator()

# The seeds and the (type, seed) grid of the golden tests
GOLDEN_SEEDS = [1, 42, 6578]
GOLDEN_CASES = [(stype, seed) for stype in SettlementType for seed in GOLDEN_SEEDS]
GOLDEN_IDS = [f"{s.name.lower()}_{n}" for s, n in GOLDEN_CASES]


# -- profiles ------------------------------------------------------------------------------------


def raw_profile(name: str = "underhill") -> dict[str, Any]:
    """The JSON of a committed profile (a new dict each time: tests may change it)."""
    return json.loads((PROFILE_DIR / f"{name}.json").read_text(encoding="utf-8"))


@cache
def profile_of(name: str) -> CityProfile:
    """A committed profile (parsed once and shared: never modify it)."""
    return load_city_profile(PROFILE_DIR / f"{name}.json")


@cache
def tiny_profile(*populations: int, name: str = "Tiny") -> CityProfile:
    """A map whose districts have the given inhabitants (shared, like ``profile_of``)."""
    data = raw_profile("underhill")
    data["name"] = name
    data["population"] = max(1, sum(populations))
    data["districts"] = [
        {
            "id": f"district_{i}",
            "name": f"Quarter {i}",
            "type": "mixed",
            "wealth": "moderate",
            "population": n,
        }
        for i, n in enumerate(populations)
    ]
    return parse_city_profile(data)


# -- settlements ---------------------------------------------------------------------------------

# Generating a settlement is the cost of most sweeps, and the same (type, seed, map) is asked for
# by many tests. The cache is shared by the whole process and keyed by what the generator reads.
# What it hands out is shared: a test that changes a settlement asks for ``fresh``, which is a copy.
# (``conftest.py`` checks at the end of the session that nobody changed a shared one.)
_cache: dict[tuple[Any, ...], tuple[Settlement, str, CityProfile | None]] = {}
# The long sweeps (hundreds of seeds) are asked for by several tests; the longest ones (a thousand)
# by one only. Past this seed the settlement is made on demand and not kept (memory).
CACHE_MAX_SEED = 400


def _key(
    stype: SettlementType,
    seed: int,
    profile: str | CityProfile | None,
    census: bool,
    coherent: bool,
) -> tuple[Any, ...]:
    # a profile given as an object is keyed by identity: use the same object to share
    ident = profile if profile is None or isinstance(profile, str) else id(profile)
    return (stype, seed, ident, census, coherent)


def generate(
    stype: SettlementType,
    seed: int,
    profile: str | CityProfile | None = None,
    *,
    census: bool = False,
    coherent: bool = False,
) -> Settlement:
    """A settlement for the tests that only read it. ``profile`` is a committed name or an object."""
    if seed > CACHE_MAX_SEED:
        return generate_uncached(stype, seed, profile, census=census, coherent=coherent)
    key = _key(stype, seed, profile, census, coherent)
    hit = _cache.get(key)
    if hit is None:
        loaded = profile_of(profile) if isinstance(profile, str) else profile
        settlement = SYSTEM.generate_settlement(
            stype, seed=seed, profile=loaded, census=census, coherent=coherent
        )
        # the profile is kept so that its id() is not reused while the entry lives
        hit = _cache[key] = (settlement, repr(settlement), loaded)
    return hit[0]


def generate_uncached(
    stype: SettlementType,
    seed: int,
    profile: str | CityProfile | None = None,
    *,
    census: bool = False,
    coherent: bool = False,
) -> Settlement:
    """A new settlement, never the cached one: for the tests of determinism and the ones that
    switch a part of the generator off."""
    loaded = profile_of(profile) if isinstance(profile, str) else profile
    return SYSTEM.generate_settlement(
        stype, seed=seed, profile=loaded, census=census, coherent=coherent
    )


def fresh(
    stype: SettlementType,
    seed: int,
    profile: str | CityProfile | None = None,
    *,
    census: bool = False,
    coherent: bool = False,
) -> Settlement:
    """A settlement the test may change (a copy of the shared one)."""
    return copy.deepcopy(generate(stype, seed, profile, census=census, coherent=coherent))


def changed_in_cache() -> list[tuple[Any, ...]]:
    """Keys of shared settlements that are no longer what the generator made."""
    return [key for key, (s, before, _) in _cache.items() if repr(s) != before]


# -- goldens -------------------------------------------------------------------------------------


def updating() -> bool:
    return os.environ.get("UPDATE_SNAPSHOTS") == "1"


def lf(text: str) -> str:
    return text.replace("\r\n", "\n")


def write_golden(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(lf(text))


def read_golden(path: Path) -> str:
    return lf(path.read_text(encoding="utf-8"))


def check_golden(
    path: Path,
    text: str,
    *,
    compare: Callable[[str], str] = lambda t: t,
    message: str | None = None,
) -> None:
    """Compare ``text`` with the golden file; ``UPDATE_SNAPSHOTS=1`` rewrites it instead.

    Line endings do not matter and the file is always written with LF.
    ``compare`` reduces both sides before the comparison.
    """
    text = lf(text)
    if updating():
        write_golden(path, text)
        return
    assert path.exists(), f"{path.name} is missing; run with UPDATE_SNAPSHOTS=1"
    assert compare(text) == compare(read_golden(path)), message or path.name


def check_goldens(directory: Path, outputs: dict[str, str]) -> None:
    """``check_golden`` for each file name of ``outputs`` in ``directory``."""
    for name, text in outputs.items():
        check_golden(directory / name, text, message=name)


def hide_festival_secrets(data):
    """The festivals of a full JSON as the players have them: a secret hook is left out."""
    for festival in data.get("festivals", []):
        if festival.get("hook_secret"):
            del festival["hook"]
            del festival["hook_secret"]
    for legend in data.get("legends", []):  # the truth and the skeleton are the game master's
        del legend["truth"]
        del legend["skeleton"]
    if "trade" in data:  # nor the secret notes on the trade (a public one has no mark)
        data["trade"]["notes"] = [n for n in data["trade"]["notes"] if not n.get("secret")]
    data.get("history", {}).pop("truth", None)  # nor what really happened
    for notice in data.get("notices", {}).get("items", []):  # nor what is behind a notice
        notice.pop("truth", None)
        notice.pop("tie", None)
    for place in data.get("around", []):  # nor what is really out there
        place.pop("secret", None)
        place.pop("note", None)
    for key in ("omen", "adventure", "worst"):  # nor the omen and the adventure
        data.get("weather", {}).pop(key, None)
    for key in ("secret", "hook"):  # nor what the faith keeps quiet
        data.get("faith", {}).pop(key, None)
    data.pop("encounters", None)  # the tables are the game master's
    if "laws" in data:  # nor who is bought
        data["laws"]["practice"] = [n for n in data["laws"]["practice"] if not n.get("secret")]


def harmless_habits(text: str, settlement, language) -> str:
    """``text`` of the full copy with the habits that betray a secret as the players read them."""
    for p in settlement.society.people:
        if p.glance.plain:
            text = text.replace(p.glance.habit.get(language), p.glance.plain.get(language))
    return text


def without_encounters(text: str, language) -> str:
    """The full text report without the section of the encounter tables (the game master's)."""
    heading = ENCOUNTERS_HEADING[language]
    return re.sub(rf"\n\n{heading}\n-{{90}}\n.*?(?=\n\n[^\n]+\n-{{90}}\n)", "", text, flags=re.S)


def hide_tells(data: dict, settlement) -> None:
    """The same in the JSON data of the full copy."""
    plain = {p.glance.habit.en: p.glance.plain for p in settlement.society.people if p.glance.plain}
    society = data["society"]
    listed = list(society["people"])
    for group in [*society["families"], *society.get("census", ())]:
        listed += group["members"]
    for person in listed:
        found = plain.get(person["glance"]["habit"]["en"])
        if found is not None:
            person["glance"]["habit"] = {"en": found.en, "es": found.es}
