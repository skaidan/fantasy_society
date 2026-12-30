"""Spanish: the article of a town's name keeps its capital and is not contracted ("de El Paso").

Every other name contracts as before ("del Club", see ``test_spanish_contractions``).
"""

import json
import re
from pathlib import Path

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType, cli
from fantasy_lore.export_notes import build_notes
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import (
    Language,
    LocalizedList,
    LocalizedText,
    contract_es,
    town_es,
    using_towns,
)

WHOLE = Path(__file__).parent / "data" / "whole"
TOWNS = ["El Paso", "Las Peñas", "La Hondonada", "Los Olmos", "El Vado", "Las Cruces"]
# A town with its article contracted or lowered. "Paso Lento" is part of a faction's name
BAD = re.compile(
    r"\b(?:[Dd]el|[Aa]l) (?:Paso(?! Lento)|Vado)\b"
    r"|\b(?:el (?:Paso(?! Lento)|Vado)|la Hondonada|las (?:Peñas|Cruces)|los Olmos)\b"
)
KEPT = re.compile(rf"\b(de|a|en) (?:{'|'.join(TOWNS)})\b")


@pytest.mark.parametrize("name", ["El Paso", "Las Peñas"])
@pytest.mark.parametrize("preposition", ["de", "a", "en"])
def test_town_es_keeps_the_name(preposition, name):
    assert town_es(preposition, name) == f"{preposition} {name}"


def test_the_net_leaves_the_towns_in_reach_alone():
    text = "De El Paso a Las Peñas, con la llave de El Club y las cartas a Las Máscaras."
    with using_towns(["El Paso", "Las Peñas", "Toledo"]):
        assert LocalizedText(es=text).es == (
            "De El Paso a Las Peñas, con la llave del Club y las cartas a las Máscaras."
        )
        assert LocalizedList(es=["cerca de El Paso"]).es == ["cerca de El Paso"]
        assert contract_es("el nombre de El Pasoancho") == "el nombre del Pasoancho"
    assert contract_es("cerca de El Paso") == "cerca del Paso"


def test_towns_of_an_outer_block_stay_in_reach():
    with using_towns(["El Paso"]):
        with using_towns(["Las Peñas"]):
            assert contract_es("de El Paso a Las Peñas") == "de El Paso a Las Peñas"
        assert contract_es("a Las Peñas") == "a las Peñas"


@pytest.mark.parametrize("name", TOWNS[:3])
@pytest.mark.parametrize("stype", list(SettlementType))
def test_a_settlement_keeps_the_article_of_its_name(stype, name):
    for seed in (1, 7, 42):
        settlement = SYSTEM.generate_settlement(stype, seed=seed, name=name)
        sheet = settlement_full(settlement, Language.ES)
        notes = repr(build_notes(settlement, Language.ES))
        for text in (sheet, notes):
            found = BAD.search(text)
            assert not found, text[max(0, found.start() - 80) : found.end() + 40]


def _renamed(value, names):
    if isinstance(value, dict):
        return {k: _renamed(v, names) for k, v in value.items()}
    if isinstance(value, list):
        return [_renamed(v, names) for v in value]
    return names.get(value, value) if isinstance(value, str) else value


@pytest.fixture(scope="module")
def towns_world(tmp_path_factory):
    """The whole test world with towns whose names start with their article."""
    folder = tmp_path_factory.mktemp("towns")
    profiles = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(WHOLE.glob("*.json"))]
    names = {p["name"]: town for p, town in zip(profiles, TOWNS, strict=False)}
    for number, profile in enumerate(profiles):
        path = folder / f"{number}.json"
        path.write_text(json.dumps(_renamed(profile, names)), encoding="utf-8")
    return folder


@pytest.mark.parametrize("fmt", ["html", "markdown", "json", "obsidian", "foundry"])
def test_a_world_keeps_the_articles_of_its_towns(towns_world, tmp_path, fmt):
    """Nearby places, ties, trade, legends and the world index, in every format."""
    out = tmp_path / fmt
    assert cli.main(["world", str(towns_world), "-o", str(out), "-f", fmt, "-l", "es"]) == 0
    kept = set()
    for path in out.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            found = BAD.search(text)
            assert not found, f"{path.name}: {text[max(0, found.start() - 80) : found.end() + 40]}"
            kept |= set(KEPT.findall(text))
    assert kept == {"de", "a", "en"}
