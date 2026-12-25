"""The catalogue of festivals and customs (content version 18): what a kind is and how it is read.

A *festival kind* is a yearly festival that a settlement may keep; a *custom kind* is a small
everyday custom (a greeting, a taboo, a way of settling a quarrel). Both pools live in text
blocks, one kind a line, so that each one is easy to read and to check (the blocks are in
``festival_kinds_a`` to ``_d`` and ``custom_kinds_a`` to ``_c``). Every kind is added in
version 18; a later version appends its own kinds after these, marked with its number, and
``festivals.build_traditions`` reads only the kinds that the settlement's version may use.

A festival line is ``key ## seasons ## need ## avoid ## lead ## flags ## texts``; a custom line is
``key ## need ## avoid ## texts``. The fields:

* ``key``: unique. Its first word (before the first ``_``) is the theme: a settlement never keeps
  two festivals of one theme.
* ``seasons``: the seasons it may fall in, comma separated (``spring,summer``).
* ``need``: when the kind fits. Groups are joined by `` & `` and every group must hold; a group
  holds when any of its comma separated tokens is true of the settlement. ``-`` for none.
* ``avoid``: tokens that rule the kind out (any of them). ``-`` for none.
* ``lead`` (festivals): who may lead it, the first token with someone to lead being used:
  ``fac:<kind>`` (a public faction of the kind) or ``role:<role>`` (a person who has the role).
  ``-`` when the whole settlement keeps it.
* ``flags`` (festivals): ``holy`` when the patron of the festival is the deity of the world, if the
  world names one. ``-`` for none.
* ``texts``: the fields apart by `` || ``. A festival has the English and Spanish name, text and
  clause of the hook, and the hook is a clause that follows "This year" / "Este año": it starts
  with ``s:`` when it reveals a secret and is for the game master only, ``p:`` when it is public.
  A custom has the English and Spanish text.

Tokens: the tags of ``festivals.environment`` (terrain, climate, specialty, type, faith,
government), ``fac:<kind>`` and ``role:<role>``, and ``place:<family>`` (a notable place of the
family, see ``places.ENTRIES``). Marks inside the texts: ``<town>``, ``<patron>``, ``<patron_de>``
(Spanish), ``<place>``, ``<place_de>``, ``<place_en>``, ``<place_a>``, ``<fac>``, ``<fac_de>``, ``<fac_a>``,
``<deity>``; and the marks of ``faction_agreement`` with the slot ``f`` (the faction of the text)
or ``n`` (the festival itself, by the gender and number of its Spanish name).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .content import added

SEASONS = ("spring", "summer", "autumn", "winter")

# What an environment can say about a settlement (see ``festivals.environment``)
TAGS = frozenset(
    {
        # terrain and climate
        "coast", "water", "island", "port", "river", "forest", "mountain", "plains", "swamp",
        "wet", "underground", "valley", "tundra", "desert", "crossroads", "border", "hot", "cold",
        "snow", "grass",
        # what the place lives from
        "farm", "herd", "mine", "wood", "fish", "craft", "trade", "faith", "learning", "war",
        "court", "art", "inn", "food", "travel", "crime",
        # what it is
        "village", "post", "villa", "city", "capital", "fort", "rural", "urban", "big", "hamlet",
        # faith and government
        "worship", "grove", "deity", "theocracy", "monarchy", "republic", "council",
    }
)  # fmt: skip
ROLES = frozenset({"ruler", "councillor", "informal_leader", "law", "officer", "worship", "keeper"})

_TOKEN = re.compile(r"^(?:[a-z_]+|(?:fac|role|place):[a-z_]+)$")


@dataclass(frozen=True)
class FestivalKind:
    """One festival of the catalogue (``since`` is the content version that added it)."""

    key: str
    seasons: tuple[str, ...]
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    lead: tuple[str, ...]
    holy: bool
    name: tuple[str, str]
    text: tuple[str, str]
    hook: tuple[str, str]
    hook_secret: bool
    since: int = 1

    @property
    def theme(self) -> str:
        return self.key.split("_", 1)[0]


@dataclass(frozen=True)
class CustomKind:
    """One custom of the catalogue."""

    key: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    text: tuple[str, str]
    since: int = 1


def _check_token(token: str, where: str) -> str:
    if not _TOKEN.match(token):
        raise ValueError(f"{where}: bad token {token!r}")
    if token.startswith("fac:"):
        from .faction_goals import ALL_KINDS  # noqa: PLC0415

        if token[4:] not in ALL_KINDS:
            raise ValueError(f"{where}: unknown faction kind in {token!r}")
    elif token.startswith("role:"):
        if token[5:] not in ROLES:
            raise ValueError(f"{where}: unknown role in {token!r}")
    elif token.startswith("place:"):
        from .places import ENTRIES  # noqa: PLC0415

        if token[6:] not in {entry[0] for entry in ENTRIES.values()}:
            raise ValueError(f"{where}: unknown place family in {token!r}")
    elif token not in TAGS:
        raise ValueError(f"{where}: unknown tag {token!r}")
    return token


def _tokens(field: str, where: str) -> tuple[str, ...]:
    if field == "-":
        return ()
    return tuple(_check_token(t.strip(), where) for t in field.split(","))


def _groups(field: str, where: str) -> tuple[tuple[str, ...], ...]:
    if field == "-":
        return ()
    return tuple(_tokens(group.strip(), where) for group in field.split(" & "))


def _pair(parts: list[str], i: int) -> tuple[str, str]:
    return (parts[i].strip(), parts[i + 1].strip())


def parse_festivals(version: int, block: str) -> list[FestivalKind]:
    """The festival kinds of a block of lines, each marked as added in ``version``."""
    found = []
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split(" ## ")
        where = f"festival line {number}"
        if len(fields) != 7:
            raise ValueError(f"{where}: expected 7 fields, got {len(fields)}: {line[:60]!r}")
        key, seasons, need, avoid, lead, flags, texts = (f.strip() for f in fields)
        parts = texts.split(" || ")
        if len(parts) != 6 or not all(p.strip() for p in parts):
            raise ValueError(f"{where} ({key}): the texts are not six fields")
        chosen = tuple(s.strip() for s in seasons.split(","))
        if not chosen or not set(chosen) <= set(SEASONS):
            raise ValueError(f"{where} ({key}): bad seasons {seasons!r}")
        hook_en = parts[4].strip()
        if hook_en[:2] not in ("s:", "p:"):
            raise ValueError(f"{where} ({key}): the hook starts with s: or p:")
        secret = hook_en.startswith("s:")
        hook_es = parts[5].strip()
        if hook_es[:2] != hook_en[:2]:
            raise ValueError(f"{where} ({key}): the Spanish hook has another mark")
        kind = FestivalKind(
            key=key,
            seasons=chosen,
            need=_groups(need, where),
            avoid=_tokens(avoid, where),
            lead=_tokens(lead, where),
            holy=flags == "holy",
            name=_pair(parts, 0),
            text=_pair(parts, 2),
            hook=(hook_en[2:].strip(), hook_es[2:].strip()),
            hook_secret=secret,
        )
        found.append(added(version, kind))
    return found


def parse_customs(version: int, block: str) -> list[CustomKind]:
    """The custom kinds of a block of lines, each marked as added in ``version``."""
    found = []
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split(" ## ")
        where = f"custom line {number}"
        if len(fields) != 4:
            raise ValueError(f"{where}: expected 4 fields, got {len(fields)}: {line[:60]!r}")
        key, need, avoid, texts = (f.strip() for f in fields)
        parts = texts.split(" || ")
        if len(parts) != 2 or not all(p.strip() for p in parts):
            raise ValueError(f"{where} ({key}): the texts are not 'English || Spanish'")
        kind = CustomKind(
            key=key,
            need=_groups(need, where),
            avoid=_tokens(avoid, where),
            text=_pair(parts, 0),
        )
        found.append(added(version, kind))
    return found
