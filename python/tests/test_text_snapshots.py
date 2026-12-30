"""Golden files for the lore text and the displayed values.

These goldens are independent of the JSON shape: they must stay identical while the data
model is refactored. The English files (``*.lore.txt``, ``*.full.txt``, ``*.vars.txt``) are
the original ones: ``UPDATE_SNAPSHOTS=1`` never rewrites them. Only the Spanish goldens
(``*.lore.es.txt``, ``*.full.es.txt``) are regenerated on purpose with:
UPDATE_SNAPSHOTS=1 python -m pytest tests/test_text_snapshots.py
The English narrative goldens (``*.lore.txt``, ``*.full.txt``) change only when the narrative is
rewritten on purpose: add UPDATE_ENGLISH_NARRATIVE=1. ``*.vars.txt`` proves the generated data
did not change: its ``lore`` line is ignored and a changed ``name`` line is the only thing that
may be rewritten (with both variables set, and only if every other line still matches).
"""

import dataclasses
import os
from enum import Enum
from pathlib import Path
from typing import Any

import pytest
from support import (
    GOLDEN_CASES,
    GOLDEN_IDS,
    check_golden,
    lf,
    read_golden,
    updating,
    write_golden,
)

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.models import Entry, Settlement

TEXT_DIR = Path(__file__).parent / "snapshots" / "text"


def _plain(value: Any) -> Any:
    """Reduce a value to builtins so the dump does not depend on class layout."""
    if isinstance(value, Enum):
        return value.name
    if isinstance(value, LocalizedText):
        return value.en  # the English goldens predate the bilingual lore
    if isinstance(value, Entry):
        return str(value)  # displayed text, independent of the label/description split
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {f.name: _plain(getattr(value, f.name)) for f in dataclasses.fields(value)}
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def _without_lore(dump: str) -> str:
    """The vars goldens predate the narrative changes: compare everything but the lore."""
    return "\n".join(line for line in dump.split("\n") if not line.startswith("lore = "))


def _without_name(dump: str) -> str:
    """The data of a vars dump: neither the lore nor the (invented) name."""
    return _without_lore(
        "\n".join(line for line in dump.split("\n") if not line.startswith("name = "))
    )


def _with_name_of(expected: str, new: str) -> str:
    """``expected`` with its ``name`` line replaced by the one of ``new``."""
    name = next(line for line in new.split("\n") if line.startswith("name = "))
    return "\n".join(name if line.startswith("name = ") else line for line in expected.split("\n"))


def _vars_dump(settlement: Settlement) -> str:
    """Every runtime attribute, sorted; typed ``details`` are flattened into the top level."""
    data = dict(vars(settlement))
    data.pop("characteristics", None)  # dead field (always empty), removed in the model refactor
    # The hooks came after these goldens: their text is in the lore and JSON goldens, and keeping
    # them out here keeps the file as proof that no other field moved.
    data.pop("hooks", None)
    data.pop("society", None)  # the society came later, with its own tests
    data.pop("map", None)  # so did the map (phase 6): its own tests, and None without a profile
    data.pop("place_districts", None)  # and where the places stand (phase 6, step 2)
    data.pop("world", None)  # the world around a burg (phase 9): None without a profile, own tests
    data.pop("world_set", None)  # and the fields it fixed
    data.pop("ties", None)  # the ties with other towns (phase 9): empty outside a world run
    data.pop("festivals", None)  # the festivals and customs (content 18): their own tests
    data.pop("customs", None)
    data.pop("legends", None)  # the local legends (content 19): their own tests
    data.pop("prices", None)  # the prices and market days (content 20): their own tests
    data.pop("trade", None)  # the trade goods (content 21): their own tests
    data.pop("food", None)  # eating and drinking (content 22): their own tests
    data.pop("coherent", None)  # the coherence option (phase 8) is off here: no change in the data
    data.pop("content", None)  # the content version (phase 11): its line is in the full text
    details = data.pop("details", None)
    if details is not None:
        data.update(_fields(details))
    # Districts moved from the city details to the settlement; the goldens predate that, so
    # they only list them for cities and only with the three original fields.
    # The notable places came later and have their own tests: the goldens stay as they were.
    data.pop("notable_places", None)
    districts = data.pop("districts", [])
    if settlement.settlement_type is SettlementType.CITY:
        data["districts"] = [
            {key: getattr(d, key) for key in ("name", "population", "character")} for d in districts
        ]
    return "\n".join(f"{key} = {_plain(data[key])!r}" for key in sorted(data)) + "\n"


def _fields(obj: Any) -> dict[str, Any]:
    return {f.name: getattr(obj, f.name) for f in dataclasses.fields(obj)}


def _outputs(stype: SettlementType, seed: int) -> dict[str, str]:
    system = EnclaveGenerator()
    s = system.generate_settlement(stype, seed=seed)
    return {
        "lore": system.export_to_text(s, Language.EN),
        "full": settlement_full(s, Language.EN),
        "vars": _vars_dump(s),
        "lore.es": system.export_to_text(s, Language.ES),
        "full.es": settlement_full(s, Language.ES),
    }


@pytest.mark.parametrize(("stype", "seed"), GOLDEN_CASES, ids=GOLDEN_IDS)
def test_text_snapshots(stype: SettlementType, seed: int) -> None:
    outputs = _outputs(stype, seed)
    assert outputs == _outputs(stype, seed), "Generation is not deterministic"

    for kind, text in outputs.items():
        text = lf(text)
        path = TEXT_DIR / f"{stype.name.lower()}_{seed}.{kind}.txt"
        # ``vars`` proves the data did not change: only its name line can be rewritten (below)
        english = os.environ.get("UPDATE_ENGLISH_NARRATIVE") == "1"
        rewritable = kind.endswith(".es") or (english and kind in ("lore", "full"))
        if kind == "vars" and english and updating() and path.exists():
            expected = read_golden(path)
            assert _without_name(text) == _without_name(expected), f"data changed in {path.name}"
            write_golden(path, _with_name_of(expected, text))
            continue
        check_golden(
            path,
            text,
            rewritable=rewritable,
            compare=_without_lore if kind == "vars" else (lambda t: t),
            message=f"{kind} output differs from {path.name}",
        )
