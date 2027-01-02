"""The world around a burg: the optional ``world`` block of a city profile.

``fantasy-city world`` writes it from an Azgaar Fantasy Map Generator export (see
``docs/AZGAAR_MAPPINGS.md``). Every name in it is text of the file the user gave us and is
never trusted: the validation here refuses control characters and long strings, and every
renderer escapes what it writes. The validation is plain Python and gives the same verdict as
the schema ``data/city_profiles/city-profile.schema.json``; the tests check both together.
"""

from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from .._validate import boolean_of, integer_of, object_of, text_of
from ..i18n import using_towns
from .around import AroundError, WorldPlace, parse_around
from .economy import (
    EconomyError,
    WorldGood,
    WorldMarket,
    WorldTrade,
    parse_goods,
    parse_market,
    parse_trade,
)
from .history import (
    HistoryError,
    WorldCalendar,
    WorldChronicle,
    WorldEvent,
    parse_calendar,
    parse_chronicle,
    parse_history,
)
from .sheet import SheetError, WorldSheet, parse_sheet
from .travel import MAX_HUBS, MAX_TRAVEL, TravelError, WorldTravel, parse_travel

if TYPE_CHECKING:  # models imports this module
    from ..models import Settlement

# The longest text of any field of the block (the schema says the same)
MAX_TEXT = 120

MAX_NEIGHBOURS = 12

MAX_NEARBY = 5

# The eight compass points of a nearby burg, and the routes that can join two burgs
DIRECTIONS = ("N", "NE", "E", "SE", "S", "SW", "W", "NW")

ROUTES = ("road", "trail", "sea")

# The buildings of a burg that the world block tells, and the economy figures it may carry
FEATURES = ("walls", "citadel", "plaza", "temple", "shanty")

ECONOMY_KEYS = ("product", "treasury", "salesTax")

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
    form_name: str | None = None
    # the id of the burg that heads it
    seat: int | None = None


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
class WorldNearby:
    """A burg near this one: where it lies and what, if anything, joins the two.

    ``id`` is the burg's id in the world (``ProfileWorld.id`` of its own profile). ``distance``
    and ``unit`` come together, in the map's own unit; ``by`` is a route that really links them.
    """

    id: int
    name: str
    direction: str
    group: str | None = None
    state: str | None = None
    distance: float | None = None
    unit: str | None = None
    by: str | None = None


def world_towns(world: "ProfileWorld | None") -> list[str]:
    """The names of the burgs a world block names: nearby, the market centre and trade partners."""
    if world is None:
        return []
    names = [n.name for n in world.nearby]
    if world.market is not None:
        names.append(world.market.center.name)
    if world.trade is not None:
        names += [f.partner.name for f in (*world.trade.exports, *world.trade.imports)]
    return names


@contextmanager
def using_towns_of(s: "Settlement") -> Iterator[None]:
    """``using_towns`` with the town names a text of ``s`` may hold: its own and its world's."""
    with using_towns([s.name, *world_towns(s.world)]):
        yield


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
    # The burg's id in its world (ids are only unique inside one world) and the burgs near it,
    # nearest first: what a whole-world run uses to tell the neighbouring towns and tie them
    id: int | None = None
    nearby: tuple[WorldNearby, ...] = ()
    # The burg's own sheet (arms, meaning of the name, notes, markers, events), when it has one
    sheet: WorldSheet | None = None
    # What the prices read (docs/PRICES_AND_MARKETS.md): the culture's type (Naval, Nomadic...),
    # the name of the map's money, the people, the buildings (``FEATURES``), the temperature of the
    # cell in degrees Celsius and the economy figures of Azgaar 1.163 (``ECONOMY_KEYS``)
    culture_type: str | None = None
    currency: str | None = None
    people: int | None = None
    features: tuple[str, ...] = ()
    temperature: int | None = None
    # the yearly precipitation of the cell as Azgaar keeps it (hundreds of millimetres)
    precipitation: int | None = None
    product: float | None = None
    treasury: float | None = None
    sales_tax: float | None = None
    # What the burg produces, its market and its trade (see ``world.economy``)
    goods: tuple[WorldGood, ...] | None = None
    market: WorldMarket | None = None
    trade: WorldTrade | None = None
    # The current year of the map and the events of its Chronicle that touch the burg
    calendar: WorldCalendar | None = None
    history: tuple[WorldEvent, ...] = ()
    # The history of the burg's state, in the profile of one burg of the state
    chronicle: WorldChronicle | None = None
    # The markers and battles within a day's travel of the burg, nearest first
    around: tuple[WorldPlace, ...] = ()
    # The burgs nearest along the routes, and (for a state capital) the other capitals
    travel: tuple[WorldTravel, ...] = ()
    hubs: tuple[WorldTravel, ...] = ()


class WorldError(ValueError):
    """The ``world`` block breaks the contract; the message names the field."""


def _object(value: Any, path: str, required: tuple[str, ...], allowed: tuple[str, ...]) -> dict:
    return object_of(WorldError, value, path, required, allowed)


def _text(value: Any, path: str) -> str:
    return text_of(WorldError, value, path, limit=MAX_TEXT, controls=True)


def _optional_text(data: dict, key: str, path: str) -> str | None:
    return _text(data[key], f"{path}.{key}") if key in data else None


def _flag(value: Any, path: str) -> bool:
    return boolean_of(WorldError, value, path)


def _optional_flag(data: dict, key: str, path: str) -> bool | None:
    return _flag(data[key], f"{path}.{key}") if key in data else None


def _height(value: Any, path: str) -> int:
    number = integer_of(WorldError, value, path)
    if not 0 <= number <= 100:
        raise WorldError(f"{path}: must be between 0 and 100")
    return number


def _burg_id(value: Any, path: str) -> int:
    number = integer_of(WorldError, value, path)
    if number < 1:
        raise WorldError(f"{path}: must be at least 1")
    return number


def _nearby(value: Any) -> tuple[WorldNearby, ...]:
    if not isinstance(value, list):
        raise WorldError("world.nearby: must be a list")
    if len(value) > MAX_NEARBY:
        raise WorldError(f"world.nearby: at most {MAX_NEARBY} items")
    keys = ("id", "name", "group", "state", "direction", "distance", "unit", "by")
    found = []
    for i, item in enumerate(value):
        where = f"world.nearby[{i}]"
        raw = _object(item, where, ("id", "name", "direction"), keys)
        direction = raw["direction"]
        if not isinstance(direction, str) or direction not in DIRECTIONS:
            raise WorldError(f"{where}.direction: must be one of {', '.join(DIRECTIONS)}")
        by = raw.get("by")
        if "by" in raw and (not isinstance(by, str) or by not in ROUTES):
            raise WorldError(f"{where}.by: must be one of {', '.join(ROUTES)}")
        if ("distance" in raw) != ("unit" in raw):
            missing = "unit" if "distance" in raw else "distance"
            raise WorldError(f"{where}.{missing}: missing (distance and unit come together)")
        distance = None
        if "distance" in raw:
            distance = raw["distance"]
            if isinstance(distance, bool) or not isinstance(distance, (int, float)):
                raise WorldError(f"{where}.distance: must be a number")
            if not distance > 0 or distance == float("inf"):
                raise WorldError(f"{where}.distance: must be greater than 0")
        found.append(
            WorldNearby(
                id=_burg_id(raw["id"], f"{where}.id"),
                name=_text(raw["name"], f"{where}.name"),
                direction=direction,
                group=_optional_text(raw, "group", where),
                state=_optional_text(raw, "state", where),
                distance=distance,
                unit=_optional_text(raw, "unit", where),
                by=by,
            )
        )
    return tuple(found)


def _features(value: Any) -> tuple[str, ...]:
    if not isinstance(value, list):
        raise WorldError("world.features: must be a list")
    for i, item in enumerate(value):
        if not isinstance(item, str) or item not in FEATURES:
            raise WorldError(f"world.features[{i}]: must be one of {', '.join(FEATURES)}")
    if len(set(value)) != len(value):
        raise WorldError("world.features: items must be different")
    return tuple(value)


def _economy(value: Any) -> dict[str, float]:
    raw = _object(value, "world.economy", (), ECONOMY_KEYS)
    if not raw:
        raise WorldError("world.economy: at least one field")
    found: dict[str, float] = {}
    for key, item in raw.items():
        if isinstance(item, bool) or not isinstance(item, (int, float)) or item != item:
            raise WorldError(f"world.economy.{key}: must be a number")
        if key == "salesTax" and not 0 <= item <= 1:
            raise WorldError("world.economy.salesTax: must be between 0 and 1")
        found[key] = float(item)
    return found


def parse_world(value: Any) -> ProfileWorld:
    """Validate a decoded ``world`` block and return it; raises ``WorldError``."""
    keys = (
        "generator", "version", "group", "state", "province", "culture", "religion", "biome",
        "height", "port", "coast", "river", "island", "capitalOfState", "neighbours", "sheet",
        "id", "nearby", "currency", "people", "features", "temperature", "precipitation", "economy",
        "goods", "market", "trade", "calendar", "history", "around", "chronicle", "travel", "hubs",
    )  # fmt: skip
    root = _object(value, "world", ("generator", "version", "port", "capitalOfState"), keys)
    if root["generator"] != "azgaar":
        raise WorldError("world.generator: must be azgaar")

    state = province = culture = religion = culture_type = None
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
        raw = _object(
            root["province"], "world.province", ("name",), ("name", "fullName", "formName", "seat")
        )
        province = WorldProvince(
            _text(raw["name"], "world.province.name"),
            _optional_text(raw, "fullName", "world.province"),
            _optional_text(raw, "formName", "world.province"),
            _burg_id(raw["seat"], "world.province.seat") if "seat" in raw else None,
        )
    if "culture" in root:
        raw = _object(root["culture"], "world.culture", ("name",), ("name", "type"))
        culture = _text(raw["name"], "world.culture.name")
        culture_type = _optional_text(raw, "type", "world.culture")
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

    burg_id = _burg_id(root["id"], "world.id") if "id" in root else None
    nearby = _nearby(root["nearby"]) if "nearby" in root else ()

    sheet = None
    if "sheet" in root:
        try:
            sheet = parse_sheet(root["sheet"])
        except SheetError as error:
            raise WorldError(str(error)) from None

    features = _features(root.get("features", []))
    economy = _economy(root["economy"]) if "economy" in root else {}
    goods = market = trade = None
    try:
        goods = parse_goods(root["goods"]) if "goods" in root else None
        market = parse_market(root["market"]) if "market" in root else None
        trade = parse_trade(root["trade"]) if "trade" in root else None
    except EconomyError as error:
        raise WorldError(str(error)) from None
    calendar = None
    history: tuple[WorldEvent, ...] = ()
    try:
        calendar = parse_calendar(root["calendar"]) if "calendar" in root else None
        history = parse_history(root["history"]) if "history" in root else ()
        chronicle = parse_chronicle(root["chronicle"]) if "chronicle" in root else None
    except HistoryError as error:
        raise WorldError(str(error)) from None
    try:
        around = parse_around(root["around"]) if "around" in root else ()
    except AroundError as error:
        raise WorldError(str(error)) from None
    try:
        travel = parse_travel(root["travel"], "travel", MAX_TRAVEL) if "travel" in root else ()
        hubs = parse_travel(root["hubs"], "hubs", MAX_HUBS) if "hubs" in root else ()
    except TravelError as error:
        raise WorldError(str(error)) from None
    people = None
    if "people" in root:
        people = integer_of(WorldError, root["people"], "world.people")
        if people < 1:
            raise WorldError("world.people: must be at least 1")
    temperature = None
    if "temperature" in root:
        temperature = integer_of(WorldError, root["temperature"], "world.temperature")
        if not -100 <= temperature <= 100:
            raise WorldError("world.temperature: must be between -100 and 100")

    precipitation = None
    if "precipitation" in root:
        precipitation = integer_of(WorldError, root["precipitation"], "world.precipitation")
        if not 0 <= precipitation <= 255:
            raise WorldError("world.precipitation: must be between 0 and 255")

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
        id=burg_id,
        nearby=nearby,
        sheet=sheet,
        culture_type=culture_type,
        currency=_optional_text(root, "currency", "world"),
        people=people,
        features=features,
        temperature=temperature,
        precipitation=precipitation,
        product=economy.get("product"),
        treasury=economy.get("treasury"),
        sales_tax=economy.get("salesTax"),
        goods=goods,
        market=market,
        trade=trade,
        calendar=calendar,
        history=history,
        chronicle=chronicle,
        around=around,
        travel=travel,
        hubs=hubs,
    )
