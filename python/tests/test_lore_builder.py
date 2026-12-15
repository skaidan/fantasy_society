import re

from book import needs_book  # type: ignore[import-not-found]

from fantasy_lore import LoreBuilder, LoreLibrary
from fantasy_lore.paths import analysis_md, enclaves_md


def test_analysis_file_exists():
    assert analysis_md().is_file()


@needs_book
def test_build_library_from_data():
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()))
    places = lib.build()
    assert len(places) > 0
    assert all(p.name.en and p.name.es for p in places)


def test_missing_file_raises(tmp_path):
    import pytest

    from fantasy_lore import EnclaveAnalysisExtractor, EnclavesMarkdownExtractor

    missing = tmp_path / "nope.md"
    with pytest.raises(FileNotFoundError):
        EnclaveAnalysisExtractor(str(missing))
    with pytest.raises(FileNotFoundError):
        EnclavesMarkdownExtractor(str(missing))


@needs_book
def test_lore_builder_is_reproducible_with_seed():
    def lore(seed):
        lib = LoreLibrary(str(analysis_md()), str(enclaves_md()), seed=seed)
        return [p.lore.en for p in lib.build()]

    assert lore(42) == lore(42)


@needs_book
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
    by_name = {p.name.en: p.place_type for p in places}
    # "Default:" entries and "Examples:" items, and nothing else
    assert by_name["Bazaar"] == PlaceType.SHOP
    assert by_name["Inn"] == PlaceType.SERVICE
    assert by_name["Armor Smith"] == PlaceType.SHOP
    assert by_name["Cult location"] == PlaceType.WORSHIP
    assert "etc." not in by_name
    assert len(by_name) == len(places)


@needs_book
def test_pregenerated_places_are_names_not_prose():
    from fantasy_lore import EnclavesMarkdownExtractor, PlaceType

    places = EnclavesMarkdownExtractor(str(enclaves_md())).extract_pregenerated_places()
    assert places
    assert {p.place_type for p in places} <= {PlaceType.SHOP, PlaceType.SERVICE, PlaceType.WORSHIP}
    assert all(len(p.name.es) < 60 and ". " not in p.name.es for p in places)
    assert any(p.name.es == "Oratorio" for p in places)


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
    assert [p.name.es for p in _extract(tmp_path, text)] == ["Templo"]


@needs_book
def test_the_book_names_no_secret_worship_place():
    names = {p.name.es for p in _extract_real()}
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
    names = [p.name.es for p in _extract(tmp_path, text)]
    assert names == [
        "Posada",
        "Taberna",
        "Vidente",
    ]  # singular: "Posadas" is one inn  # the tutorial example is skipped


def test_dice_instructions_are_not_places(tmp_path):
    names = [
        p.name.es
        for p in _extract(tmp_path, "Tiendas: Herrero, ninguna, magia (tira 1d6): 1: x.\n")
    ]
    assert names == ["Herrero"]


@needs_book
def test_plural_singular_and_languages_are_one_place():
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()))
    places = lib.build()
    keys = [p.key for p in places]
    assert len(keys) == len(set(keys))
    by_en = {p.name.en: p for p in places}
    for english, spanish in [
        ("Baker", "Panadero"),
        ("Temple", "Templo"),
        ("Inn", "Posada"),  # "Posadas" in the pregenerated enclaves
        ("Bazaar", "Bazar"),  # "Bazares" too
        ("Blacksmith", "Herrero"),
        ("Cartwright", "Fabricante de carros"),
    ]:
        assert by_en[english].name.es == spanish
    spanish_names = [p.name.es for p in places]
    for gone in ("Posadas", "Bazares", "Herreros", "Fabricantes de carros"):
        assert spanish_names.count(gone) == 0
    assert len(places) == 63  # was 80 before the names of both languages were merged


@needs_book
def test_every_extracted_place_is_translated(caplog):
    import logging

    from fantasy_lore import EnclaveAnalysisExtractor, EnclavesMarkdownExtractor

    with caplog.at_level(logging.WARNING):
        analysis = EnclaveAnalysisExtractor(str(analysis_md())).extract_places_from_analysis()
        enclaves = EnclavesMarkdownExtractor(str(enclaves_md())).extract_pregenerated_places()
    assert analysis and enclaves
    assert not [r for r in caplog.records if "missing translation" in r.getMessage()]
    # nothing is left in the other language's spelling
    assert not [p.name.en for p in enclaves if p.name.en.startswith(("Tienda", "Mercenarios"))]


def test_unknown_place_falls_back_with_a_warning(caplog, tmp_path):
    import logging

    text = "Tiendas: Herrero, Cervecería gnómica.\n"
    with caplog.at_level(logging.WARNING):
        places = _extract(tmp_path, text)
    unknown = places[1]
    assert unknown.name.en == unknown.name.es == "Cervecería gnómica"
    assert any("Cervecería gnómica" in r.getMessage() for r in caplog.records)


def test_place_templates_match_in_both_languages():
    builder = LoreBuilder(seed=1)
    assert builder.lore_templates.keys() == builder.lore_templates_es.keys()
    for kind, templates in builder.lore_templates.items():
        assert len(templates) == len(builder.lore_templates_es[kind])
        assert all(
            re.search(r"\{(name|The|the|de_the|a_the|it)\}", t)
            for t in builder.lore_templates_es[kind]
        )


@needs_book
def test_place_lore_uses_one_roll_for_both_languages():
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()), seed=3)
    builder = lib.lore_builder
    for place in lib.build():
        kind = place.place_type
        english = [t.replace("{name}", place.name.en) for t in builder.lore_templates[kind]]
        index = next(i for i, t in enumerate(english) if place.lore.en.startswith(t))
        template_es = builder.lore_templates_es[kind][index]
        prefix = re.split(r"\{(?:name|The|the|de_the|a_the|it)\}", template_es)[0]
        assert place.lore.es.startswith(prefix)


@needs_book
def test_colon_names_read_naturally_in_spanish():
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()), seed=3)
    mercenaries = [p for p in lib.build() if p.name.es.startswith("Mercenarios: ")]
    assert mercenaries
    for place in mercenaries:
        assert place.lore.es[:1].isupper()
        assert "«" not in place.lore.es
        assert "«Mercenarios:" not in place.lore.es


def test_braces_in_names_do_not_crash():
    from fantasy_lore import Place, PlaceType
    from fantasy_lore.i18n import LocalizedList, LocalizedText

    name = LocalizedText("Odd {0} {name} shop", "Tienda rara {0} {name}")
    place = Place(name, PlaceType.SHOP, LocalizedText("d", "d"), "general", LocalizedList([], []))
    lore = LoreBuilder(seed=1).generate_lore(place)
    assert "Odd {0} {name} shop" in lore.en
    assert "Tienda rara {0} {name}" in lore.es


def test_every_spanish_place_name_resolves_back_to_english():
    from fantasy_lore.translations_es import PLACE_EN_TO_ES, PLACE_ES_TO_EN

    for english, spanish in PLACE_EN_TO_ES.items():
        assert PLACE_ES_TO_EN[spanish] == english
    assert PLACE_ES_TO_EN["Joyero"] == "Jeweler"
    assert PLACE_ES_TO_EN["Herreros"] == "Blacksmith"
