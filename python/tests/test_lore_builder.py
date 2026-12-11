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


def _extract(tmp_path, text):
    from fantasy_lore import EnclavesMarkdownExtractor

    path = tmp_path / "enclaves.md"
    path.write_text(text, encoding="utf-8")
    return EnclavesMarkdownExtractor(str(path)).extract_pregenerated_places()


def test_secret_worship_size_is_not_a_place(tmp_path):
    text = (
        "Lugar de culto 1:\n```\n- **Tamaño:** _Secreto_. Oculto.\n```\n"
        "_Lugar de culto:_\n- **Tamaño:** _Templo_ .Un gran edificio.\n"
    )
    assert [p.name for p in _extract(tmp_path, text)] == ["Templo"]
    names = {p.name for p in _extract_real()}
    assert "Secreto" not in names


def _extract_real():
    from fantasy_lore import EnclavesMarkdownExtractor

    return EnclavesMarkdownExtractor(str(enclaves_md())).extract_pregenerated_places()


def test_non_bold_list_lines_are_parsed(tmp_path):
    text = (
        "Cantidad de establecimientos de servicio: 2.\n"
        "Servicios : 2 posadas, taberna,\nvidente.\n```\n"
        "hoja de papel o una libreta, anótalos.\nTiendas: Bazar.\n"
    )
    names = [p.name for p in _extract(tmp_path, text)]
    assert names == ["Posadas", "Taberna", "Vidente"]  # the tutorial example is skipped


def test_dice_instructions_are_not_places(tmp_path):
    names = [
        p.name for p in _extract(tmp_path, "Tiendas: Herrero, ninguna, magia (tira 1d6): 1: x.\n")
    ]
    assert names == ["Herrero"]


def test_plural_and_singular_are_deduplicated():
    from fantasy_lore.lore_builder import dedup_key

    for a, b in [
        ("Bazar", "Bazares"),
        ("Herrero", "Herreros"),
        ("Posada", "Posadas"),
        ("Taberna", "Tabernas"),
        ("Fabricante de carros", "Fabricantes de carros"),
    ]:
        assert dedup_key(a) == dedup_key(b)
    assert dedup_key("Casa de baños") != dedup_key("Casa de baño y más")
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()))
    names = [p.name.lower() for p in lib.build()]
    assert not ("bazar" in names and "bazares" in names)


def test_braces_in_names_do_not_crash():
    from fantasy_lore import Place, PlaceType
    from fantasy_lore.lore_builder import LoreBuilder

    place = Place("Odd {0} {name} shop", PlaceType.SHOP, "d", "general", [])
    assert "Odd {0} {name} shop" in LoreBuilder(seed=1).generate_lore(place)
