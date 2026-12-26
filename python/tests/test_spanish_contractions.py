"""Spanish "de" and "a" contract with the article of a name: "del Club", "al Club", "de las Máscaras"."""

import re
from pathlib import Path

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language, with_article_es

# A capital article straight after the preposition is the old, uncontracted form
BAD = re.compile(r"\b(?:de|a) (?:El|La|Los|Las)\b")


@pytest.mark.parametrize(
    ("preposition", "name", "expected"),
    [
        ("de", "El Club", "del Club"),
        ("a", "El Club", "al Club"),
        ("de", "La Dama Gris", "de la Dama Gris"),
        ("a", "La Dama Gris", "a la Dama Gris"),
        ("de", "Los Cuervos", "de los Cuervos"),
        ("a", "Los Cuervos", "a los Cuervos"),
        ("de", "Las Máscaras", "de las Máscaras"),
        ("a", "Las Máscaras", "a las Máscaras"),
        ("de", "Gremio Verde", "de Gremio Verde"),
        ("a", "Gremio Verde", "a Gremio Verde"),
        ("de", "Elmira Vieja", "de Elmira Vieja"),
        ("a", "Elmira Vieja", "a Elmira Vieja"),
        ("de", "Lasa", "de Lasa"),
        ("de", "Elmira", "de Elmira"),
        ("a", "Tintero", "a Tintero"),
    ],
)
def test_the_preposition_contracts_with_the_article(preposition, name, expected):
    assert with_article_es(preposition, name) == expected


@pytest.mark.parametrize("content", range(1, 19))
@pytest.mark.parametrize("stype", list(SettlementType))
def test_no_spanish_sheet_has_an_uncontracted_article(stype, content):
    for seed in (1, 7, 42, 311):
        sheet = settlement_full(
            SYSTEM.generate_settlement(stype, seed=seed, content=content), Language.ES
        )
        found = [m.group(0) for m in BAD.finditer(sheet)]
        assert not found, f"{stype.name} seed={seed} content={content}: {found[:3]}"


def _spanish_goldens():
    root = Path(__file__).parent / "snapshots"
    for path in sorted(root.rglob("*")):
        parts = path.relative_to(root).parts
        if (
            path.is_file()
            and path.suffix in (".txt", ".md", ".html")
            and (".es." in path.name or any(p.startswith("es-") for p in parts))
        ):
            yield path


def test_no_spanish_golden_has_an_uncontracted_article():
    """The goldens cover the whole sheet, the relations, the festivals and the whole world."""
    paths = list(_spanish_goldens())
    assert len(paths) > 50
    for path in paths:
        found = BAD.findall(path.read_text(encoding="utf-8"))
        assert not found, f"{path.name}: {found[:3]}"
