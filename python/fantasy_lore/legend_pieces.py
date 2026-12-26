"""The pieces of a local legend (content version 19): what a piece is and how a block of lines is read.

A legend is a skeleton of six independent pieces, each a bilingual template with conditions
(``docs/LOCAL_LEGENDS.md`` tells the design). The six tables are in ``legend_pieces_a`` to ``_c``,
one piece a line, so that each piece is easy to read and to check.

A line is ``key ## need ## avoid ## tags ## texts``; an actor line has one more field,
``key ## need ## avoid ## tags ## grammar ## texts``. The fields:

* ``key``: unique inside its table.
* ``need``: when the piece fits. Groups are joined by `` & `` and every group must hold; a group
  holds when any of its comma separated tokens is true. ``-`` for none.
* ``avoid``: tokens that rule the piece out (any of them). ``-`` for none.
* ``tags``: what the piece says about itself, for the pieces that follow it: a piece of the table
  ``actor`` with the tag ``creature`` makes the token ``actor:creature`` true of the legend.
  ``-`` for none.
* ``grammar`` (actors): ``ms``, ``fs``, ``mp`` or ``fp``, the Spanish gender and number of the
  phrase, or ``fac`` (read from the name of the public faction) or ``hid`` (of the hidden one).
* ``texts``: ``English || Spanish``. An actor may add ``|| English || Spanish`` for the game
  master (who it really was, when the public text hides it).

Tokens: the tags of ``festivals.environment`` (terrain, climate, what the place lives from, the
type of settlement, faith and government), ``fac:<kind>`` (a public faction of the kind),
``hid:<kind>`` (a hidden one), ``role:<role>``, ``place:<family>`` and ``group:<group>`` (of the
notable place the legend belongs to), ``pubfac`` and ``hidfac`` (there is a public or a hidden
faction), ``foe`` (a neighbouring state is an enemy or a rival), ``battle`` (the Chronicle has a
battle fought at the burg) and ``<table>:<tag>`` (a tag of the piece chosen in another table).

Marks inside the texts, English and Spanish: ``<town>``, ``<place>`` (with its article, in lower
case: "the Rusty Anvil"), ``<person>``, ``<person2>``, ``<ruler>``, ``<deity>``, ``<fac>``,
``<fac_l>``, ``<hid>``, ``<hid_l>``, ``<who>`` (the actor), ``<who_gm>`` (the actor as the game
master knows it); in Spanish also ``<place_de>`` ("del Yunque"), ``<place_en>``, ``<place_a>``,
``<fac_de>``, ``<fac_a>``, ``<who_de>``, ``<who_a>``, and the marks of ``faction_agreement`` with
the slots ``w`` (the actor), ``g`` (the actor for the game master), ``p`` (the place), ``f`` (the
public faction) and ``h`` (the hidden faction).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .content import added
from .festival_kinds import ROLES, TAGS

TABLES = ("origin", "actor", "object", "outcome", "saying", "truth")
SPECIAL = frozenset({"pubfac", "hidfac", "foe", "battle"})
GRAMMARS = ("ms", "fs", "mp", "fp", "fac", "hid")
GROUPS = ("shop", "service", "worship")

_TOKEN = re.compile(
    r"^(?:[a-z_]+|(?:fac|hid|role|place|group|actor|origin|object|outcome|saying|truth):[a-z_]+)$"
)


@dataclass(frozen=True)
class Piece:
    """One piece of a table (``since`` is the content version that added it)."""

    key: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    tags: tuple[str, ...]
    text: tuple[str, str]
    grammar: str = ""
    gm: tuple[str, str] | None = None
    since: int = 1


def check_token(token: str, where: str) -> str:
    """``token`` when it is one a piece may use; an error naming ``where`` otherwise."""
    if not _TOKEN.match(token):
        raise ValueError(f"{where}: bad token {token!r}")
    if ":" not in token:
        if token not in TAGS and token not in SPECIAL:
            raise ValueError(f"{where}: unknown tag {token!r}")
        return token
    head, _, tail = token.partition(":")
    if head in ("fac", "hid"):
        from .faction_goals import ALL_KINDS  # noqa: PLC0415

        if tail not in ALL_KINDS:
            raise ValueError(f"{where}: unknown faction kind in {token!r}")
    elif head == "role":
        if tail not in ROLES:
            raise ValueError(f"{where}: unknown role in {token!r}")
    elif head == "place":
        from .places import ENTRIES  # noqa: PLC0415

        if tail not in {entry[0] for entry in ENTRIES.values()}:
            raise ValueError(f"{where}: unknown place family in {token!r}")
    elif head == "group" and tail not in GROUPS:
        raise ValueError(f"{where}: unknown group in {token!r}")
    return token


def _tokens(field: str, where: str) -> tuple[str, ...]:
    if field == "-":
        return ()
    return tuple(check_token(t.strip(), where) for t in field.split(","))


def _groups(field: str, where: str) -> tuple[tuple[str, ...], ...]:
    if field == "-":
        return ()
    return tuple(_tokens(group.strip(), where) for group in field.split(" & "))


def parse_pieces(version: int, table: str, block: str) -> list[Piece]:
    """The pieces of a block of lines of ``table``, each marked as added in ``version``."""
    if table not in TABLES:
        raise ValueError(f"unknown table {table!r}")
    actor = table == "actor"
    found = []
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        fields = [f.strip() for f in line.split(" ## ")]
        where = f"{table} line {number}"
        count = 6 if actor else 5
        if len(fields) != count:
            raise ValueError(f"{where}: expected {count} fields, got {len(fields)}: {line[:60]!r}")
        key, need, avoid, tags = fields[:4]
        grammar = fields[4] if actor else ""
        if actor and grammar not in GRAMMARS:
            raise ValueError(f"{where} ({key}): bad grammar {grammar!r}")
        parts = [p.strip() for p in fields[-1].split(" || ")]
        if len(parts) not in ((2, 4) if actor else (2,)) or not all(parts):
            raise ValueError(f"{where} ({key}): the texts are not 'English || Spanish'")
        tag_list = () if tags == "-" else tuple(t.strip() for t in tags.split(","))
        if not all(re.fullmatch(r"[a-z_]+", t) for t in tag_list):
            raise ValueError(f"{where} ({key}): bad tags {tags!r}")
        piece = Piece(
            key=key,
            need=_groups(need, where),
            avoid=_tokens(avoid, where),
            tags=tag_list,
            text=(parts[0], parts[1]),
            grammar=grammar,
            gm=(parts[2], parts[3]) if len(parts) == 4 else None,
        )
        found.append(added(version, piece))
    keys = [p.key for p in found]
    if len(set(keys)) != len(keys):
        raise ValueError(f"{table}: a key is repeated")
    return found
