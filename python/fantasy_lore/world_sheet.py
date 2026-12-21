"""The burg's own sheet: the optional ``sheet`` of the ``world`` block of a city profile.

``fantasy-city world`` writes it from an Azgaar export: the coat of arms as plain terms, the
words of the name's meaning, the notes a person wrote, the named markers on the burg's cell and
the battles of the Chronicle fought there (see ``docs/AZGAAR_MAPPINGS.md``). The validation is
plain Python and gives the same verdict as ``data/city_profiles/city-profile.schema.json``; the
tests check both together. Every text is the user's own and untrusted.
"""

import re
from dataclasses import dataclass
from typing import Any

MAX_TEXT = 120
MAX_NOTE = 1500
MAX_MARKER_NOTE = 400
MAX_ORDINARIES = 3
MAX_CHARGES = 6
MAX_CHARGE_COUNT = 16
MAX_NOTES = 5
MAX_MARKERS = 3
MAX_EVENTS = 5
MAX_YEAR = 999_999_999

NOTE_ABOUT = ("burg", "province", "state", "culture", "religion")
MEANING_PATTERNS = {"modifier-generic": 2, "compound": 3, "feature": 1}

# A heraldic term as Azgaar writes it: azure, perFess, chequy-or-purpure, semy_of_estoile-...
_TERM = re.compile(r"[A-Za-zÀ-ÿ][A-Za-z0-9_À-ÿ-]{0,79}")
_MARKER_TYPE = re.compile(r"[a-z][a-z0-9-]{0,39}")
_MEANING_WORD = re.compile(r"[a-z][a-z' -]{0,29}")


@dataclass(frozen=True)
class ArmsPart:
    """A division or an ordinary: Azgaar's name of it, its tincture and the line of its edge."""

    kind: str
    tincture: str
    line: str | None = None


@dataclass(frozen=True)
class ArmsCharge:
    charge: str
    tincture: str
    count: int


@dataclass(frozen=True)
class Arms:
    """The coat of arms as plain terms (the words for them are ``heraldry``'s)."""

    field: str
    division: ArmsPart | None = None
    ordinaries: tuple[ArmsPart, ...] = ()
    charges: tuple[ArmsCharge, ...] = ()


@dataclass(frozen=True)
class Meaning:
    """The words of a name's meaning, in English, in the order the pattern says."""

    pattern: str
    tokens: tuple[str, ...]


@dataclass(frozen=True)
class SheetNote:
    """What a person wrote about the burg (or its province, state, culture or religion).

    Plain text with line breaks. It can hold secrets: only the game master's copy shows it.
    """

    about: str
    text: str


@dataclass(frozen=True)
class SheetMarker:
    """A named marker on the burg's own cell. The name may be told to everyone; the note is the
    game master's."""

    name: str
    type: str | None = None
    note: str | None = None


@dataclass(frozen=True)
class SheetEvent:
    """A battle of the Chronicle fought on the burg's own cell."""

    year: int
    name: str


@dataclass(frozen=True)
class WorldSheet:
    """The sheet of a burg; a part the export does not give is empty."""

    arms: Arms | None = None
    meaning: Meaning | None = None
    notes: tuple[SheetNote, ...] = ()
    markers: tuple[SheetMarker, ...] = ()
    events: tuple[SheetEvent, ...] = ()

    def is_empty(self) -> bool:
        return not (self.arms or self.meaning or self.notes or self.markers or self.events)


class SheetError(ValueError):
    """The ``sheet`` breaks the contract; the message names the field."""


def _object(value: Any, path: str, required: tuple[str, ...], allowed: tuple[str, ...]) -> dict:
    if not isinstance(value, dict):
        raise SheetError(f"{path}: must be an object")
    for key in required:
        if key not in value:
            raise SheetError(f"{path}.{key}: missing")
    for key in value:
        if key not in allowed:
            raise SheetError(f"{path}.{key}: unknown field")
    return value


def _term(value: Any, path: str) -> str:
    if not isinstance(value, str) or _TERM.fullmatch(value) is None:
        raise SheetError(f"{path}: must be a plain heraldic term")
    return value


def _optional_term(data: dict, key: str, path: str) -> str | None:
    return _term(data[key], f"{path}.{key}") if key in data else None


def _text(value: Any, path: str, limit: int, *, multiline: bool = False) -> str:
    if not isinstance(value, str):
        raise SheetError(f"{path}: must be a string")
    if not value:
        raise SheetError(f"{path}: must not be empty")
    if len(value) > limit:
        raise SheetError(f"{path}: must be at most {limit} characters")
    for c in value:
        if (ord(c) < 32 and not (multiline and c == "\n")) or ord(c) == 127:
            raise SheetError(f"{path}: must not contain control characters")
    return value


def _list(value: Any, path: str, limit: int) -> list:
    if not isinstance(value, list):
        raise SheetError(f"{path}: must be a list")
    if len(value) > limit:
        raise SheetError(f"{path}: at most {limit} items")
    return value


def _part(value: Any, path: str) -> ArmsPart:
    raw = _object(value, path, ("kind", "tincture"), ("kind", "tincture", "line"))
    return ArmsPart(
        _term(raw["kind"], f"{path}.kind"),
        _term(raw["tincture"], f"{path}.tincture"),
        _optional_term(raw, "line", path),
    )


def _int(value: Any, path: str, low: int, high: int) -> int:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise SheetError(f"{path}: must be an integer")
    if isinstance(value, float):
        if not value.is_integer():
            raise SheetError(f"{path}: must be an integer")
        value = int(value)
    if not low <= value <= high:
        raise SheetError(f"{path}: must be between {low} and {high}")
    return value


def _arms(value: Any) -> Arms:
    path = "world.sheet.arms"
    raw = _object(value, path, ("field",), ("field", "division", "ordinaries", "charges"))
    charges = []
    for i, item in enumerate(_list(raw.get("charges", []), f"{path}.charges", MAX_CHARGES)):
        where = f"{path}.charges[{i}]"
        c = _object(item, where, ("charge", "tincture", "count"), ("charge", "tincture", "count"))
        charges.append(
            ArmsCharge(
                _term(c["charge"], f"{where}.charge"),
                _term(c["tincture"], f"{where}.tincture"),
                _int(c["count"], f"{where}.count", 1, MAX_CHARGE_COUNT),
            )
        )
    ordinaries = [
        _part(item, f"{path}.ordinaries[{i}]")
        for i, item in enumerate(
            _list(raw.get("ordinaries", []), f"{path}.ordinaries", MAX_ORDINARIES)
        )
    ]
    return Arms(
        field=_term(raw["field"], f"{path}.field"),
        division=_part(raw["division"], f"{path}.division") if "division" in raw else None,
        ordinaries=tuple(ordinaries),
        charges=tuple(charges),
    )


def _meaning(value: Any) -> Meaning:
    path = "world.sheet.meaning"
    raw = _object(value, path, ("pattern", "tokens"), ("pattern", "tokens"))
    pattern = raw["pattern"]
    if not isinstance(pattern, str) or pattern not in MEANING_PATTERNS:
        raise SheetError(f"{path}.pattern: must be one of {', '.join(MEANING_PATTERNS)}")
    tokens = _list(raw["tokens"], f"{path}.tokens", 3)
    if len(tokens) != MEANING_PATTERNS[pattern]:
        raise SheetError(f"{path}.tokens: {pattern} has {MEANING_PATTERNS[pattern]} words")
    for i, token in enumerate(tokens):
        if not isinstance(token, str) or _MEANING_WORD.fullmatch(token) is None:
            raise SheetError(f"{path}.tokens[{i}]: must be a plain word")
    return Meaning(pattern, tuple(tokens))


def _notes(value: Any) -> tuple[SheetNote, ...]:
    path = "world.sheet.notes"
    out = []
    for i, item in enumerate(_list(value, path, MAX_NOTES)):
        where = f"{path}[{i}]"
        raw = _object(item, where, ("about", "text"), ("about", "text"))
        about = raw["about"]
        if not isinstance(about, str) or about not in NOTE_ABOUT:
            raise SheetError(f"{where}.about: must be one of {', '.join(NOTE_ABOUT)}")
        out.append(SheetNote(about, _text(raw["text"], f"{where}.text", MAX_NOTE, multiline=True)))
    return tuple(out)


def _markers(value: Any) -> tuple[SheetMarker, ...]:
    path = "world.sheet.markers"
    out = []
    for i, item in enumerate(_list(value, path, MAX_MARKERS)):
        where = f"{path}[{i}]"
        raw = _object(item, where, ("name",), ("name", "type", "note"))
        kind = None
        if "type" in raw:
            kind = raw["type"]
            if not isinstance(kind, str) or _MARKER_TYPE.fullmatch(kind) is None:
                raise SheetError(f"{where}.type: must be a plain marker type")
        note = None
        if "note" in raw:
            note = _text(raw["note"], f"{where}.note", MAX_MARKER_NOTE, multiline=True)
        out.append(SheetMarker(_text(raw["name"], f"{where}.name", MAX_TEXT), kind, note))
    return tuple(out)


def _events(value: Any) -> tuple[SheetEvent, ...]:
    path = "world.sheet.events"
    out = []
    for i, item in enumerate(_list(value, path, MAX_EVENTS)):
        where = f"{path}[{i}]"
        raw = _object(item, where, ("year", "name"), ("year", "name"))
        out.append(
            SheetEvent(
                _int(raw["year"], f"{where}.year", -MAX_YEAR, MAX_YEAR),
                _text(raw["name"], f"{where}.name", MAX_TEXT),
            )
        )
    return tuple(out)


def parse_sheet(value: Any) -> WorldSheet:
    """Validate a decoded ``sheet`` and return it; raises ``SheetError``."""
    keys = ("arms", "meaning", "notes", "markers", "events")
    raw = _object(value, "world.sheet", (), keys)
    return WorldSheet(
        arms=_arms(raw["arms"]) if "arms" in raw else None,
        meaning=_meaning(raw["meaning"]) if "meaning" in raw else None,
        notes=_notes(raw["notes"]) if "notes" in raw else (),
        markers=_markers(raw["markers"]) if "markers" in raw else (),
        events=_events(raw["events"]) if "events" in raw else (),
    )
