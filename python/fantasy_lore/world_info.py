"""The world around a burg: the optional ``world`` block of a city profile.

``fantasy-city world`` writes it from an Azgaar Fantasy Map Generator export (see
``docs/AZGAAR_MAPPINGS.md``). Every name in it is text of the file the user gave us and is
never trusted: the validation here refuses control characters and long strings, and every
renderer escapes what it writes. The validation is plain Python and gives the same verdict as
the schema ``data/city_profiles/city-profile.schema.json``; the tests check both together.
"""

from dataclasses import dataclass
from typing import Any

from .world_sheet import SheetError, WorldSheet, parse_sheet

# The longest text of any field of the block (the schema says the same)
MAX_TEXT = 120
MAX_NEIGHBOURS = 12

# What Azgaar says between two states (the diplomacy table), as the profile carries it
RELATIONS = (
    "Ally",
    "Friendly",
    "Neutral",
    "Suspicion",
    "Enemy",
    "Unknown",
    "Rival",
    "Vassal",
    "Suzerain",
)


@dataclass(frozen=True)
class WorldState:
    """The state the burg belongs to: its name, its full name, its form and its form name."""

    name: str
    full_name: str | None = None
    form: str | None = None
    form_name: str | None = None


@dataclass(frozen=True)
class WorldProvince:
    name: str
    full_name: str | None = None


@dataclass(frozen=True)
class WorldReligion:
    """The faith of the burg's cell: its name, kind, form and the deity it worships."""

    name: str
    type: str | None = None
    form: str | None = None
    deity: str | None = None


@dataclass(frozen=True)
class WorldNeighbour:
    """A neighbouring state and what the burg's state is to it."""

    name: str
    relation: str


@dataclass(frozen=True)
class ProfileWorld:
    """What the Azgaar world says about a burg; a field the export does not carry is ``None``."""

    generator: str
    version: str
    port: bool
    capital_of_state: bool
    group: str | None = None
    state: WorldState | None = None
    province: WorldProvince | None = None
    culture: str | None = None
    religion: WorldReligion | None = None
    biome: str | None = None
    height: int | None = None
    coast: bool | None = None
    river: bool | None = None
    island: bool | None = None
    neighbours: tuple[WorldNeighbour, ...] = ()
    # The burg's own sheet (arms, meaning of the name, notes, markers, events), when it has one
    sheet: WorldSheet | None = None


class WorldError(ValueError):
    """The ``world`` block breaks the contract; the message names the field."""


def _object(value: Any, path: str, required: tuple[str, ...], allowed: tuple[str, ...]) -> dict:
    if not isinstance(value, dict):
        raise WorldError(f"{path}: must be an object")
    for key in required:
        if key not in value:
            raise WorldError(f"{path}.{key}: missing")
    for key in value:
        if key not in allowed:
            raise WorldError(f"{path}.{key}: unknown field")
    return value


def _text(value: Any, path: str) -> str:
    if not isinstance(value, str):
        raise WorldError(f"{path}: must be a string")
    if not value:
        raise WorldError(f"{path}: must not be empty")
    if len(value) > MAX_TEXT:
        raise WorldError(f"{path}: must be at most {MAX_TEXT} characters")
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise WorldError(f"{path}: must not contain control characters")
    return value


def _optional_text(data: dict, key: str, path: str) -> str | None:
    return _text(data[key], f"{path}.{key}") if key in data else None


def _flag(value: Any, path: str) -> bool:
    if not isinstance(value, bool):
        raise WorldError(f"{path}: must be true or false")
    return value


def _optional_flag(data: dict, key: str, path: str) -> bool | None:
    return _flag(data[key], f"{path}.{key}") if key in data else None


def _height(value: Any, path: str) -> int:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise WorldError(f"{path}: must be an integer")
    if isinstance(value, float):
        if not value.is_integer():
            raise WorldError(f"{path}: must be an integer")
        value = int(value)
    if not 0 <= value <= 100:
        raise WorldError(f"{path}: must be between 0 and 100")
    return value


def parse_world(value: Any) -> ProfileWorld:
    """Validate a decoded ``world`` block and return it; raises ``WorldError``."""
    keys = (
        "generator", "version", "group", "state", "province", "culture", "religion", "biome",
        "height", "port", "coast", "river", "island", "capitalOfState", "neighbours", "sheet",
    )  # fmt: skip
    root = _object(value, "world", ("generator", "version", "port", "capitalOfState"), keys)
    if root["generator"] != "azgaar":
        raise WorldError("world.generator: must be azgaar")

    state = province = culture = religion = None
    if "state" in root:
        raw = _object(
            root["state"], "world.state", ("name",), ("name", "fullName", "form", "formName")
        )
        state = WorldState(
            _text(raw["name"], "world.state.name"),
            _optional_text(raw, "fullName", "world.state"),
            _optional_text(raw, "form", "world.state"),
            _optional_text(raw, "formName", "world.state"),
        )
    if "province" in root:
        raw = _object(root["province"], "world.province", ("name",), ("name", "fullName"))
        province = WorldProvince(
            _text(raw["name"], "world.province.name"),
            _optional_text(raw, "fullName", "world.province"),
        )
    if "culture" in root:
        raw = _object(root["culture"], "world.culture", ("name",), ("name",))
        culture = _text(raw["name"], "world.culture.name")
    if "religion" in root:
        raw = _object(
            root["religion"], "world.religion", ("name",), ("name", "type", "form", "deity")
        )
        religion = WorldReligion(
            _text(raw["name"], "world.religion.name"),
            _optional_text(raw, "type", "world.religion"),
            _optional_text(raw, "form", "world.religion"),
            _optional_text(raw, "deity", "world.religion"),
        )

    neighbours: list[WorldNeighbour] = []
    if "neighbours" in root:
        raw_list = root["neighbours"]
        if not isinstance(raw_list, list):
            raise WorldError("world.neighbours: must be a list")
        if len(raw_list) > MAX_NEIGHBOURS:
            raise WorldError(f"world.neighbours: at most {MAX_NEIGHBOURS} items")
        for i, item in enumerate(raw_list):
            where = f"world.neighbours[{i}]"
            raw = _object(item, where, ("name", "relation"), ("name", "relation"))
            relation = raw["relation"]
            if not isinstance(relation, str) or relation not in RELATIONS:
                raise WorldError(f"{where}.relation: must be one of {', '.join(RELATIONS)}")
            neighbours.append(WorldNeighbour(_text(raw["name"], f"{where}.name"), relation))

    sheet = None
    if "sheet" in root:
        try:
            sheet = parse_sheet(root["sheet"])
        except SheetError as error:
            raise WorldError(str(error)) from None

    return ProfileWorld(
        generator="azgaar",
        version=_text(root["version"], "world.version"),
        port=_flag(root["port"], "world.port"),
        capital_of_state=_flag(root["capitalOfState"], "world.capitalOfState"),
        group=_optional_text(root, "group", "world"),
        state=state,
        province=province,
        culture=culture,
        religion=religion,
        biome=_optional_text(root, "biome", "world"),
        height=_height(root["height"], "world.height") if "height" in root else None,
        coast=_optional_flag(root, "coast", "world"),
        river=_optional_flag(root, "river", "world"),
        island=_optional_flag(root, "island", "world"),
        neighbours=tuple(neighbours),
        sheet=sheet,
    )
