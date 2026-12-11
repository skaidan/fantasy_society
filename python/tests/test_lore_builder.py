from fantasy_lore import LoreLibrary
from fantasy_lore.paths import analysis_md, enclaves_md


def test_data_files_exist():
    assert analysis_md().is_file()
    assert enclaves_md().is_file()


def test_build_library_from_data():
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()))
    places = lib.build()
    assert len(places) > 0
    assert all(p.name for p in places)


def test_missing_file_raises(tmp_path):
    import pytest

    from fantasy_lore import EnclaveAnalysisExtractor, EnclavesMarkdownExtractor

    missing = tmp_path / "nope.md"
    with pytest.raises(FileNotFoundError):
        EnclaveAnalysisExtractor(str(missing))
    with pytest.raises(FileNotFoundError):
        EnclavesMarkdownExtractor(str(missing))


def test_lore_builder_is_reproducible_with_seed():
    def lore(seed):
        lib = LoreLibrary(str(analysis_md()), str(enclaves_md()), seed=seed)
        return [p.lore for p in lib.build()]

    assert lore(42) == lore(42)


def test_committed_lore_matches_seeded_build(tmp_path):
    import json

    from fantasy_lore.lore_builder import DEFAULT_LORE_SEED
    from fantasy_lore.paths import lore_output_dir

    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()), seed=DEFAULT_LORE_SEED)
    lib.build()
    out = tmp_path / "enclave_lore.json"
    lib.export_json(str(out))
    committed = lore_output_dir() / "enclave_lore.json"
    assert json.loads(out.read_text(encoding="utf-8")) == json.loads(
        committed.read_text(encoding="utf-8")
    )


def test_analysis_places_are_parsed_from_paso_3():
    from fantasy_lore import EnclaveAnalysisExtractor, PlaceType

    places = EnclaveAnalysisExtractor(str(analysis_md())).extract_places_from_analysis()
    by_name = {p.name: p.place_type for p in places}
    # "Default:" entries and "Examples:" items, and nothing else
    assert by_name["Bazaar"] == PlaceType.SHOP
    assert by_name["Inn"] == PlaceType.SERVICE
    assert by_name["Armor Smith"] == PlaceType.SHOP
    assert by_name["Cult location"] == PlaceType.WORSHIP
    assert "etc." not in by_name
    assert len(by_name) == len(places)


def test_pregenerated_places_are_names_not_prose():
    from fantasy_lore import EnclavesMarkdownExtractor, PlaceType

    places = EnclavesMarkdownExtractor(str(enclaves_md())).extract_pregenerated_places()
    assert places
    assert {p.place_type for p in places} <= {PlaceType.SHOP, PlaceType.SERVICE, PlaceType.WORSHIP}
    assert all(len(p.name) < 60 and ". " not in p.name for p in places)
    assert any(p.name == "Oratorio" for p in places)
