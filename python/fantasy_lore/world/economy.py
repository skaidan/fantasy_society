"""The economy of a burg in the ``world`` block: ``goods``, ``market`` and ``trade``.

``fantasy-city world`` writes them from the economy of an Azgaar map. They are validated here
with the same verdict as the schema ``data/city_profiles/city-profile.schema.json`` and carried
on ``ProfileWorld``; nothing is generated from them yet.
"""

from dataclasses import dataclass
from typing import Any

from .._validate import boolean_of, integer_of, object_of, text_of

MAX_TEXT = 120

MAX_GOODS = 8

MAX_TAGS = 12

MAX_PRICED = 5

MAX_FLOWS = 6


class EconomyError(ValueError):
    """``world.goods``, ``world.market`` or ``world.trade`` breaks the contract."""


@dataclass(frozen=True)
class WorldGood:
    name: str
    tags: tuple[str, ...]
    amount: float


@dataclass(frozen=True)
class WorldBurgRef:
    """A burg named by another: here, the burg a market is centred on."""

    id: int
    name: str


@dataclass(frozen=True)
class WorldMarket:
    center: WorldBurgRef
    is_center: bool
    dear: tuple[str, ...]
    cheap: tuple[str, ...]


@dataclass(frozen=True)
class WorldFlow:
    """Units of a good sold to, or bought from, the market of ``partner``."""

    good: str
    partner: WorldBurgRef
    amount: float


@dataclass(frozen=True)
class WorldTrade:
    exports: tuple[WorldFlow, ...]
    imports: tuple[WorldFlow, ...]


def _object(value: Any, path: str, keys: tuple[str, ...]) -> dict[str, Any]:
    return object_of(EconomyError, value, path, keys, keys)


def _text(value: Any, path: str) -> str:
    return text_of(EconomyError, value, path, limit=MAX_TEXT, controls=True)


def _list(value: Any, path: str, limit: int) -> list[Any]:
    if not isinstance(value, list):
        raise EconomyError(f"{path}: must be a list")
    if len(value) > limit:
        raise EconomyError(f"{path}: at most {limit} items")
    return value


def _texts(value: Any, path: str, limit: int) -> tuple[str, ...]:
    return tuple(_text(item, f"{path}[{i}]") for i, item in enumerate(_list(value, path, limit)))


def _amount(value: Any, path: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not value >= 0:
        raise EconomyError(f"{path}: must be a number, 0 or more")
    return float(value)


def _burg(value: Any, path: str) -> WorldBurgRef:
    raw = _object(value, path, ("id", "name"))
    burg = integer_of(EconomyError, raw["id"], f"{path}.id")
    if burg < 1:
        raise EconomyError(f"{path}.id: must be at least 1")
    return WorldBurgRef(burg, _text(raw["name"], f"{path}.name"))


def parse_goods(value: Any) -> tuple[WorldGood, ...]:
    goods = []
    for i, item in enumerate(_list(value, "world.goods", MAX_GOODS)):
        where = f"world.goods[{i}]"
        raw = _object(item, where, ("name", "tags", "amount"))
        goods.append(
            WorldGood(
                _text(raw["name"], f"{where}.name"),
                _texts(raw["tags"], f"{where}.tags", MAX_TAGS),
                _amount(raw["amount"], f"{where}.amount"),
            )
        )
    return tuple(goods)


def parse_market(value: Any) -> WorldMarket:
    raw = _object(value, "world.market", ("center", "isCenter", "dear", "cheap"))
    return WorldMarket(
        _burg(raw["center"], "world.market.center"),
        boolean_of(EconomyError, raw["isCenter"], "world.market.isCenter"),
        _texts(raw["dear"], "world.market.dear", MAX_PRICED),
        _texts(raw["cheap"], "world.market.cheap", MAX_PRICED),
    )


def _flows(value: Any, path: str, partner: str) -> tuple[WorldFlow, ...]:
    flows = []
    for i, item in enumerate(_list(value, path, MAX_FLOWS)):
        where = f"{path}[{i}]"
        raw = _object(item, where, ("good", partner, "amount"))
        flows.append(
            WorldFlow(
                _text(raw["good"], f"{where}.good"),
                _burg(raw[partner], f"{where}.{partner}"),
                _amount(raw["amount"], f"{where}.amount"),
            )
        )
    return tuple(flows)


def parse_trade(value: Any) -> WorldTrade:
    raw = _object(value, "world.trade", ("exports", "imports"))
    return WorldTrade(
        _flows(raw["exports"], "world.trade.exports", "to"),
        _flows(raw["imports"], "world.trade.imports", "from"),
    )
