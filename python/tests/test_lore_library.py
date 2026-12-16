import json
from pathlib import Path

import pytest

from fantasy_lore import LoreLibrary, Place, PlaceType
from fantasy_lore.i18n import Language, LocalizedList, LocalizedText
from fantasy_lore.lore_library import normalize, place_from_dict, place_to_dict
from fantasy_lore.paths import PACKAGED_LORE_JSON, lore_json, lore_output_dir

REPO_JSON = lore_output_dir() / "enclave_lore.json"


@pytest.fixture(scope="module")
def library() -> LoreLibrary:
    return LoreLibrary.load(PACKAGED_LORE_JSON)


def test_the_packaged_lore_is_the_committed_file():
    assert PACKAGED_LORE_JSON.read_bytes() == REPO_JSON.read_bytes()


def test_the_default_lore_file_is_the_packaged_one(monkeypatch):
    monkeypatch.delenv("FANTASY_LORE_DATA_DIR", raising=False)
    assert lore_json() == PACKAGED_LORE_JSON
    assert lore_json("elsewhere") == Path("elsewhere") / "enclave_lore" / "enclave_lore.json"


def test_load_is_the_inverse_of_export(library, tmp_path):
    out = tmp_path / "enclave_lore.json"
    library.export_json(str(out))
    assert out.read_text(encoding="utf-8") == PACKAGED_LORE_JSON.read_text(encoding="utf-8")
    again = LoreLibrary.load(out)
    assert again.all_places == library.all_places
    assert again.metadata == library.metadata


def test_every_place_survives_dict_round_trip(library):
    for place in library.all_places:
        assert place_from_dict(place_to_dict(place)) == place
    raw = json.loads(PACKAGED_LORE_JSON.read_text(encoding="utf-8"))
    assert [place_to_dict(p) for p in library.all_places] == raw["places"]


def test_library_has_63_unique_bilingual_places(library):
    places = library.all_places
    assert len(places) == 63 == library.metadata["total_places"]
    assert len({p.key for p in places}) == len(places)
    assert all(p.name.en and p.name.es and p.lore.en and p.lore.es for p in places)


def test_names_in_both_languages_are_one_place(library):
    by_en = {p.name.en: p for p in library.all_places}
    for english, spanish in [
        ("Baker", "Panadero"),
        ("Temple", "Templo"),
        ("Inn", "Posada"),
        ("Bazaar", "Bazar"),
        ("Blacksmith", "Herrero"),
        ("Cartwright", "Fabricante de carros"),
    ]:
        assert by_en[english].name.es == spanish
    spanish_names = [p.name.es for p in library.all_places]
    for gone in ("Posadas", "Bazares", "Herreros", "Fabricantes de carros"):
        assert gone not in spanish_names


def test_find_and_get_ignore_case_and_accents(library):
    assert library.get("herrero") is library.get("BLACKSMITH")
    assert library.get("herrero") is not None
    assert {p.name.en for p in library.find("medico")} == {
        p.name.en for p in library.find("Médico")
    }
    assert library.find("inn")
    assert library.get("No Such Place") is None
    assert normalize("Médico") == "medico"


def test_spanish_lore_has_no_quoted_places(library):
    for place in library.all_places:
        assert "«" not in place.lore.es, place.name.es
        assert "Su esencia está ligada" not in place.lore.es


def test_colon_names_read_naturally_in_spanish(library):
    mercenaries = [p for p in library.all_places if p.name.es.startswith("Mercenarios: ")]
    assert mercenaries
    for place in mercenaries:
        assert place.lore.es[:1].isupper()
        assert "«Mercenarios:" not in place.lore.es


def test_summary_counts_by_type_in_both_languages(library):
    both = library.summary()
    assert "ENCLAVE LORE SUMMARY" in both and "RESUMEN DEL LORE" in both
    assert f"Total Places: {len(library.all_places)}" in both
    assert f"Lugares totales: {len(library.all_places)}" in both
    assert "RESUMEN" not in library.summary(Language.EN)


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        LoreLibrary.load(tmp_path / "nope.json")


@pytest.mark.parametrize(
    "text",
    ["not json", "[]", '{"places": [{"name": "x"}]}', '{"metadata": {}}'],
)
def test_malformed_file_is_a_value_error(tmp_path, text):
    path = tmp_path / "lore.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="not a valid lore file"):
        LoreLibrary.load(path)


def test_unknown_place_type_is_rejected(library):
    data = place_to_dict(library.all_places[0])
    data["type"] = "castle"
    with pytest.raises(ValueError):
        place_from_dict(data)


def test_a_place_without_lore_loads_empty():
    place = Place(
        LocalizedText("A", "B"),
        PlaceType.SHOP,
        LocalizedText("d", "d"),
        "general",
        LocalizedList(["x"], ["y"]),
    )
    data = place_to_dict(place, with_lore=False)
    assert place_from_dict(data).lore == LocalizedText("", "")


def test_every_place_type_name_has_spanish():
    from fantasy_lore.translations_es import PLACE_TYPE_NAMES_ES

    assert {t.value for t in PlaceType} == set(PLACE_TYPE_NAMES_ES)
