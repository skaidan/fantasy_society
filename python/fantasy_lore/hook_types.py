"""The building blocks of the hook catalogue: conditions, variants and templates.

A template is available for a settlement only when every condition holds. A condition
compares table labels (``Entry.label``) or the items of a list, never description text, so the
tests can check each label against its table. Hooks that need more than labels (the districts,
the number of regions) give a ``check`` function instead. The catalogue modules write every
rumour and truth in English and Spanish side by side.
"""

from collections.abc import Callable
from dataclasses import dataclass
from random import Random

from .content import visible
from .i18n import Language
from .map_rules import allowed
from .models import Entry, Settlement, SettlementType
from .places import family_of

ALL = frozenset(SettlementType)

# Slots filled when a hook is rendered: language -> name -> text
Slots = dict[Language, dict[str, str]]


@dataclass(frozen=True)
class Cond:
    """Holds when the label of a field (or an item of a list field) is one of ``labels``.

    With ``labels`` empty it holds when the list field has any item. ``fields`` are alternatives:
    the condition holds if any of them matches (an inn can be listed as a shop or a service).
    """

    fields: tuple[str, ...]
    labels: frozenset[str] = frozenset()

    def matching_fields(self, settlement: Settlement) -> set[str]:
        return {f for f in self.fields if self._holds(_values(settlement, f))}

    def _holds(self, values: list[str]) -> bool:
        return any(v in self.labels for v in values) if self.labels else bool(values)


def _values(settlement: Settlement, name: str) -> list[str]:
    """Labels of an entry field, or the items of a list field (adversities by kind)."""
    holder = settlement if hasattr(settlement, name) else settlement.details
    value = getattr(holder, name, None)
    if isinstance(value, Entry):
        return [value.label] if value.label else []
    if isinstance(value, list):
        if name == "adversities":
            return [item.partition(" - ")[0] for item in value]
        return [str(item) for item in value]
    return []


def when(*fields: str, labels: tuple[str, ...] = ()) -> Cond:
    """Condition on one field, or on any of several (``when("shops", "services", labels=...)``)."""
    return Cond(tuple(fields), frozenset(labels))


@dataclass(frozen=True)
class Variant:
    """One rumour and its truth, each as an (English, Spanish) pair."""

    rumour: tuple[str, str]
    truth: tuple[str, str]
    since: int = 1  # the content version that added it (see ``content``)


def usable_variants(variants: tuple[Variant, ...], settlement: Settlement) -> tuple[Variant, ...]:
    """The variants of the content version in use that say nothing the map of the settlement
    denies (a market, gates)."""
    return tuple(v for v in visible(variants) if allowed(settlement, v.rumour[0], v.truth[0]))


@dataclass(frozen=True)
class HookTemplate:
    """A hook of the catalogue; ``sources`` is empty for a general one."""

    key: str
    types: frozenset[SettlementType]
    variants: tuple[Variant, ...]
    when: tuple[Cond, ...] = ()
    sources: tuple[str, ...] = ()
    check: Callable[[Settlement], bool] | None = None
    slots: Callable[[Settlement, Random], Slots] | None = None
    # The family of the notable place the hook names (it needs one in ``notable_places``); a
    # hook about a kind of place lists the families it speaks of in ``families``, and the
    # hooks that share one are never chosen together
    place_family: str = ""
    families: tuple[str, ...] = ()
    since: int = 1  # the content version that added it (see ``content``)

    def usable_variants(self, settlement: Settlement) -> tuple[Variant, ...]:
        """The variants that say nothing the map of the settlement denies (a market, gates)."""
        return usable_variants(self.variants, settlement)

    def matched_sources(self, settlement: Settlement) -> list[str] | None:
        """The source fields that make it available, or ``None`` when it is not available."""
        if settlement.settlement_type not in self.types or not self.usable_variants(settlement):
            return None
        present = {family_of(place.kind) for place in settlement.notable_places}
        if self.place_family:
            return ["notable_places"] if self.place_family in present else None
        matched: set[str] = set()
        for cond in self.when:
            found = cond.matching_fields(settlement)
            if not found:
                return None
            matched |= found
        if self.check is not None and not self.check(settlement):
            return None
        return [f for f in self.sources if f in matched or self.check is not None]


def hook(
    key: str,
    types: frozenset[SettlementType],
    *variants: Variant,
    when: tuple[Cond, ...] = (),
    sources: tuple[str, ...] | None = None,
    check: Callable[[Settlement], bool] | None = None,
    slots: Callable[[Settlement, Random], Slots] | None = None,
    place_family: str = "",
    families: tuple[str, ...] = (),
) -> HookTemplate:
    """A template; its sources default to the fields of its conditions, in order."""
    if sources is None:
        sources = tuple(dict.fromkeys(f for cond in when for f in cond.fields))
    return HookTemplate(
        key,
        types,
        variants,
        when,
        sources,
        check,
        slots,
        place_family,
        families or ((place_family,) if place_family else ()),
    )


def kinds(*members: SettlementType) -> frozenset[SettlementType]:
    return frozenset(members)


# The settlements that are not a fortification: most hooks are told of them
CIVIL = kinds(
    SettlementType.VILLAGE,
    SettlementType.TRADING_POST,
    SettlementType.VILLA,
    SettlementType.CITY,
    SettlementType.CAPITAL,
)


def say(rumour_en: str, rumour_es: str, truth_en: str, truth_es: str) -> Variant:
    """A variant written as rumour EN, rumour ES, truth EN, truth ES."""
    return Variant((rumour_en, rumour_es), (truth_en, truth_es))
