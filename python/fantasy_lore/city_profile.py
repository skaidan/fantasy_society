"""City profile: the summary of a watabou city that the TypeScript package writes.

The contract is ``data/city_profiles/city-profile.schema.json`` (see
``docs/INTEGRATION_DESIGN.md``). The validation here is plain Python, without third-party
dependencies, and gives the same verdict as the schema; the tests check both together.
"""

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .models import PublicBuilding
from .world_info import ProfileWorld, WorldError, parse_world

PROFILE_VERSION = 1

BUILDING_TYPES = (
    "noble_estate",
    "merchant_house",
    "craftsman_workshop",
    "common_house",
    "tenement",
    "temple",
    "tavern",
    "inn",
    "market",
    "guardhouse",
    "administrative",
    "warehouse",
    "mill",
    "forge",
    "other",
)
DISTRICT_TYPES = (
    "noble",
    "merchant",
    "craftsman",
    "residential",
    "mixed",
    "industrial",
    "temple",
    "administrative",
)
DISTRICT_WEALTH = ("poor", "moderate", "wealthy")
PUBLIC_BUILDING_TYPES = ("temple", "tavern", "inn", "market", "guardhouse", "administrative")
# What the schema accepts as the URL of a plan: https, watabou's Dwellings or One Page Dungeon
PLAN_URL = re.compile(r"https://watabou\.github\.io/(dwellings|one-page-dungeon)/\?[^#\s<>\"]*")


class ProfileError(ValueError):
    """The profile cannot be read or breaks the contract; the message names the field."""


@dataclass(frozen=True)
class ProfileFeatures:
    """Features of the map."""

    walls: bool
    river: bool
    water: bool


@dataclass(frozen=True)
class ProfileDistrict:
    """A district of the map."""

    id: str
    name: str
    type: str
    wealth: str
    population: int
    # Count of each building type inside the district (absent types are 0). Empty when the
    # profile does not carry the per-district counts (older profiles).
    buildings: Mapping[str, int] = field(default_factory=dict)
    # The public buildings of the district (optional ``publicBuildings``); empty for older profiles
    public_buildings: tuple[PublicBuilding, ...] = ()

    def count(self, building: str) -> int:
        """Number of buildings of a type inside the district."""
        return self.buildings.get(building, 0)


# What the schema accepts as the URL of a map: https, watabou's city generator, no fragment
SOURCE_URL = re.compile(
    r"https://watabou\.github\.io/city-generator/(index\.html)?(\?[^#\s<>\"]*)?"
)


@dataclass(frozen=True)
class ProfileSource:
    """Where the map came from (optional ``source`` of the profile)."""

    url: str
    generator: str
    version: str


@dataclass(frozen=True)
class CityProfile:
    """What the generator needs to know about a map."""

    name: str
    seed: int
    population: int
    features: ProfileFeatures
    buildings: Mapping[str, int]
    districts: tuple[ProfileDistrict, ...]
    profile_version: int = PROFILE_VERSION
    source: ProfileSource | None = None
    # What the Azgaar world says about the burg (``fantasy-city world``); None for a map alone
    world: ProfileWorld | None = None
    # True when no city map was read: the districts and the building counts are not facts
    mapless: bool = False

    def count(self, building: str) -> int:
        """Number of buildings of a type (0 when the map has none)."""
        return self.buildings.get(building, 0)


# -- validation ------------------------------------------------------------


def _object(value: Any, path: str, required: tuple[str, ...]) -> dict[str, Any]:
    if not isinstance(value, dict):
        if not path:
            raise ProfileError("the profile must be a JSON object")
        raise ProfileError(f"{path}: must be an object")
    for key in required:
        if key not in value:
            raise ProfileError(f"{path}.{key}: missing" if path else f"{key}: missing")
    return value


def _no_extra(data: dict[str, Any], path: str, allowed: tuple[str, ...]) -> None:
    for key in data:
        if key not in allowed:
            raise ProfileError(f"{path}.{key}: unknown field" if path else f"{key}: unknown field")


def _integer(value: Any, path: str, minimum: int | None) -> int:
    # bool is a subclass of int in Python but not an integer in JSON
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ProfileError(f"{path}: must be an integer")
    if isinstance(value, float):
        if not value.is_integer():  # JSON Schema accepts 5.0 as an integer
            raise ProfileError(f"{path}: must be an integer")
        value = int(value)
    if minimum is not None and value < minimum:
        raise ProfileError(f"{path}: must be at least {minimum}")
    return value


def _text(value: Any, path: str) -> str:
    if not isinstance(value, str):
        raise ProfileError(f"{path}: must be a string")
    if not value:
        raise ProfileError(f"{path}: must not be empty")
    return value


def _boolean(value: Any, path: str) -> bool:
    if not isinstance(value, bool):
        raise ProfileError(f"{path}: must be true or false")
    return value


def _choice(value: Any, path: str, options: tuple[str, ...]) -> str:
    if not isinstance(value, str) or value not in options:
        raise ProfileError(f"{path}: must be one of {', '.join(options)}")
    return value


def _public_buildings(value: Any, where: str) -> tuple[PublicBuilding, ...]:
    if not isinstance(value, list):
        raise ProfileError(f"{where}: must be a list")
    if not value:
        raise ProfileError(f"{where}: must not be empty (leave it out)")
    keys = ("index", "type", "plan")
    found = []
    for i, item in enumerate(value):
        here = f"{where}[{i}]"
        raw = _object(item, here, keys)
        _no_extra(raw, here, keys)
        plan = raw["plan"]
        if plan is not None and not (isinstance(plan, str) and PLAN_URL.fullmatch(plan)):
            raise ProfileError(
                f"{here}.plan: must be null or a https://watabou.github.io/dwellings/ or "
                "one-page-dungeon/ URL (no fragment, spaces, quotes or angle brackets)"
            )
        found.append(
            PublicBuilding(
                index=_integer(raw["index"], f"{here}.index", 0),
                type=_choice(raw["type"], f"{here}.type", PUBLIC_BUILDING_TYPES),
                plan=plan,
            )
        )
    return tuple(found)


def _source(value: Any) -> ProfileSource:
    keys = ("url", "generator", "version")
    raw = _object(value, "source", keys)
    _no_extra(raw, "source", keys)
    url = _text(raw["url"], "source.url")
    if not SOURCE_URL.fullmatch(url):
        raise ProfileError(
            "source.url: must be a https://watabou.github.io/city-generator/ URL "
            "(no fragment, spaces, quotes or angle brackets)"
        )
    return ProfileSource(
        url=url,
        generator=_text(raw["generator"], "source.generator"),
        version=_text(raw["version"], "source.version"),
    )


def parse_city_profile(data: Any) -> CityProfile:
    """Validate a decoded JSON profile and return it; raises ``ProfileError``."""
    top = ("profileVersion", "name", "seed", "population", "features", "buildings", "districts")
    root = _object(data, "", top)
    version = root["profileVersion"]
    if isinstance(version, bool) or not isinstance(version, (int, float)):
        raise ProfileError("profileVersion: must be the number 1")
    if version != PROFILE_VERSION:
        raise ProfileError(
            f"profileVersion: unknown version {version!r} (this package reads {PROFILE_VERSION})"
        )
    _no_extra(root, "", (*top, "source", "world", "mapless"))

    name = _text(root["name"], "name")
    seed = _integer(root["seed"], "seed", None)
    population = _integer(root["population"], "population", minimum=1)

    flags = ("walls", "river", "water")
    raw_features = _object(root["features"], "features", flags)
    _no_extra(raw_features, "features", flags)
    features = ProfileFeatures(**{k: _boolean(raw_features[k], f"features.{k}") for k in flags})

    raw_buildings = _object(root["buildings"], "buildings", ())
    _no_extra(raw_buildings, "buildings", BUILDING_TYPES)
    buildings = {k: _integer(v, f"buildings.{k}", 1) for k, v in raw_buildings.items()}

    raw_districts = root["districts"]
    if not isinstance(raw_districts, list):
        raise ProfileError("districts: must be a list")
    required = ("id", "name", "type", "wealth", "population")
    keys = (*required, "buildings", "publicBuildings")
    districts = []
    for i, item in enumerate(raw_districts):
        where = f"districts[{i}]"
        raw = _object(item, where, required)
        _no_extra(raw, where, keys)
        raw_counts = _object(raw.get("buildings", {}), f"{where}.buildings", ())
        _no_extra(raw_counts, f"{where}.buildings", BUILDING_TYPES)
        counts = {k: _integer(v, f"{where}.buildings.{k}", 1) for k, v in raw_counts.items()}
        districts.append(
            ProfileDistrict(
                id=_text(raw["id"], f"{where}.id"),
                name=_text(raw["name"], f"{where}.name"),
                type=_choice(raw["type"], f"{where}.type", DISTRICT_TYPES),
                wealth=_choice(raw["wealth"], f"{where}.wealth", DISTRICT_WEALTH),
                population=_integer(raw["population"], f"{where}.population", 0),
                buildings=counts,
                public_buildings=(
                    _public_buildings(raw["publicBuildings"], f"{where}.publicBuildings")
                    if "publicBuildings" in raw
                    else ()
                ),
            )
        )

    source = _source(root["source"]) if "source" in root else None
    world = None
    if "world" in root:
        try:
            world = parse_world(root["world"])
        except WorldError as exc:
            raise ProfileError(str(exc)) from exc
    mapless = False
    if "mapless" in root:
        if root["mapless"] is not True:
            raise ProfileError("mapless: must be true (leave it out when a map was read)")
        mapless = True

    return CityProfile(
        name=name,
        seed=seed,
        population=population,
        features=features,
        buildings=buildings,
        districts=tuple(districts),
        source=source,
        world=world,
        mapless=mapless,
    )


def load_city_profile(path: str | Path) -> CityProfile:
    """Read and validate a profile file; raises ``ProfileError`` naming the problem."""
    if Path(path).is_dir():
        raise ProfileError(f"{path} is a directory, not a profile file")
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ProfileError(f"cannot read the profile {path}: {exc.strerror or exc}") from exc
    return read_city_profile(text, str(path))


def read_city_profile(text: str, source: str = "the profile") -> CityProfile:
    """Validate a profile given as JSON text (``source`` names it in the errors)."""
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise ProfileError(f"{source} is not valid JSON: {exc}") from exc
    return parse_city_profile(data)
