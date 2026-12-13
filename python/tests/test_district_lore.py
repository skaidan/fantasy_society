"""The paragraph of every district: completeness of the phrase tables and the edge cases."""

import json
import logging
import re
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType, district_lore
from fantasy_lore.city_profile import DISTRICT_TYPES, load_city_profile, parse_city_profile
from fantasy_lore.i18n import Language
from fantasy_lore.models import District
from fantasy_lore.tables import (
    CITY_DISTRICT_CHARACTERS,
    CITY_DISTRICT_POPULATIONS,
    CITY_DISTRICT_TYPES,
)

PROFILE_DIR = Path(__file__).resolve().parents[2] / "data" / "city_profiles"
PROFILES = ["underhill", "greenway_wharf", "moonlight"]
EN, ES = Language.EN, Language.ES


def map_district(name="Old Town", type="mixed", wealth="Moderate", inhabitants=100, size="Medium"):
    return District(
        name=name, population=size, character=wealth, id="d", type=type, inhabitants=inhabitants
    )


def paragraphs(districts, language):
    return district_lore.district_paragraphs(districts, language)


# -- the tables are complete ------------------------------------------------------


def test_every_rolled_name_has_a_flavour():
    assert set(district_lore.ROLLED_FLAVOUR) == set(CITY_DISTRICT_TYPES)
    assert set(district_lore.ROLLED_FLAVOUR.values()) <= set(district_lore.FLAVOURS)


def test_every_flavour_wealth_and_size_has_phrases_in_both_languages():
    assert set(DISTRICT_TYPES) <= set(district_lore.FLAVOURS)
    assert set(district_lore.KIND_EN) == set(district_lore.KIND_ES) == set(DISTRICT_TYPES)
    for flavour in district_lore.FLAVOURS:
        for colours in (district_lore.COLOUR_EN, district_lore.COLOUR_ES):
            assert len(colours[flavour]) == district_lore.COLOURS
    assert set(CITY_DISTRICT_CHARACTERS) == set(district_lore.WEALTHS)
    for wealth in district_lore.WEALTHS:
        for table, size in (
            (district_lore.WEALTH_EN, district_lore.WEALTH_VARIANTS),
            (district_lore.WEALTH_ES, district_lore.WEALTH_VARIANTS),
            (district_lore.WEALTH_EMPTY_EN, district_lore.EMPTY_WEALTH_VARIANTS),
            (district_lore.WEALTH_EMPTY_ES, district_lore.EMPTY_WEALTH_VARIANTS),
        ):
            assert len(table[wealth]) == size
    for size in CITY_DISTRICT_POPULATIONS:
        assert size in district_lore.SIZE_EN and size in district_lore.SIZE_ES
    for templates in (
        district_lore.OPENING_EN,
        district_lore.OPENING_ES,
        district_lore.OPENING_REPEAT_EN,
        district_lore.OPENING_REPEAT_ES,
        district_lore.EMPTY_EN,
        district_lore.EMPTY_ES,
        district_lore.EMPTY_REPEAT_EN,
        district_lore.EMPTY_REPEAT_ES,
    ):
        assert len(templates) == district_lore.OPENINGS


@pytest.mark.parametrize("language", [EN, ES])
def test_every_type_wealth_and_population_reads_as_one_to_three_sentences(language):
    for type_ in DISTRICT_TYPES:
        for wealth in district_lore.WEALTHS:
            for inhabitants in (0, 1, 5, 500, None):
                for rotation in range(district_lore.OPENINGS * 2):
                    # `rotation` neighbours put the district at each opening variant
                    districts = [map_district(name=f"D{k}") for k in range(rotation)]
                    districts.append(
                        map_district("Hearth", type_, wealth, inhabitants, "Small")
                        if inhabitants is not None
                        else District("Hearth", "Small", wealth, id="d", type=type_)
                    )
                    text = paragraphs(districts, language)[-1]
                    assert "Hearth" in text and "{" not in text and "None" not in text
                    sentences = re.findall(r"[^.!?]+[.!?]", text)
                    assert 1 <= len(sentences) <= 3, text
                    assert "".join(sentences).strip() == text.strip()


def test_rolled_districts_use_their_name_for_the_flavour_and_translate_it(caplog):
    for name in CITY_DISTRICT_TYPES:
        for wealth in district_lore.WEALTHS:
            d = District(name, "Medium", wealth)
            with caplog.at_level(logging.WARNING):
                en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
            flavour = district_lore.ROLLED_FLAVOUR[name]
            assert name in en and any(c in en for c in district_lore.COLOUR_EN[flavour])
            assert any(c in es for c in district_lore.COLOUR_ES[flavour])
            assert "middling population" in en and "población mediana" in es
    assert not [r for r in caplog.records if "missing translation" in r.getMessage()]


def test_names_of_a_map_are_proper_names_and_decide_nothing():
    # a name that looks like a type says nothing: only the stored type counts
    d = map_district("Temple Quarter", "industrial", "Poor", 40)
    en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
    assert "industrial" in en and "Industry sets its rhythm" in en
    assert "industrial" in es and "Temple Quarter" in es
    assert "Barrio" not in es and "templos" not in es


# -- edge cases ----------------------------------------------------------------


def test_nobody_lives_there():
    d = map_district("Castle", "noble", "Rich", 0)
    en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
    assert "nobody lives" in en.lower() or "no inhabitants" in en or "no one" in en
    assert "wealthy" in en
    assert "no vive nadie" in es or "no tiene habitantes" in es or "no cuenta con habitantes" in es
    for text, words in (
        (en, ("small", "populous", "people", "residents", "population", "families")),
        (es, ("pequeñ", "numeros", "personas", "residentes", "població", "familias")),
    ):
        assert not any(w in text.lower() for w in words), text


def test_a_single_inhabitant_is_singular():
    d = map_district("Lodge", "residential", "Poor", 1)
    en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
    assert "a single" in en and "inhabitants" not in en and "people" not in en
    assert "único" in es or "una sola persona" in es
    assert "habitantes" not in es and "personas" not in es


def test_small_counts_and_numbers_are_told_exactly():
    d = map_district("Fortress", "administrative", "Moderate", 5)
    en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
    assert "5 " in en and "5 " in es
    for text in (en, es):
        assert not re.search(r"small|large|pequeñ|numeros|grande", text, re.I)
    big = map_district("Hive", "residential", "Poor", 12345)
    assert "12345" in paragraphs([big], EN)[0] and "12345" in paragraphs([big], ES)[0]


def test_a_repeated_name_reads_as_another_district():
    districts = [
        map_district("North Docks", "merchant", inhabitants=83),
        map_district("Quay", "mixed", inhabitants=10),
        map_district("North Docks", "merchant", inhabitants=431),
        map_district("North Docks", "merchant", inhabitants=0),
    ]
    en, es = paragraphs(districts, EN), paragraphs(districts, ES)
    assert "another" not in en[0].lower() and "otro" not in es[0].lower()
    for i in (2, 3):
        assert "nother" in en[i] and "North Docks" in en[i]
        assert "tro" in es[i] and "North Docks" in es[i]
    assert "otro distrito" in es[2].lower() or "otro distrito mercantil" in es[2].lower()


# -- variation ----------------------------------------------------------------


def _normalised(text: str, d: District) -> str:
    return re.sub(r"\d+", "N", text.replace(d.name, "NAME"))


@pytest.mark.parametrize("name", PROFILES)
@pytest.mark.parametrize("language", [EN, ES])
def test_districts_of_a_map_do_not_repeat(name, language):
    profile = load_city_profile(PROFILE_DIR / f"{name}.json")
    s = EnclaveGenerator().generate_settlement(SettlementType.CITY, profile=profile)
    texts = [
        _normalised(t, d)
        for t, d in zip(paragraphs(s.districts, language), s.districts, strict=True)
    ]
    assert len(set(texts)) == len(texts), "two districts read the same"
    plans = district_lore.plan_districts(s.districts)
    assert all(a.opening != b.opening for a, b in zip(plans, plans[1:], strict=False))


def test_variation_survives_a_dozen_districts_of_one_kind():
    districts = [map_district(f"Ward {i}", inhabitants=100 + i) for i in range(12)]
    for language in (EN, ES):
        texts = [
            _normalised(t, d)
            for t, d in zip(paragraphs(districts, language), districts, strict=True)
        ]
        assert len(set(texts)) == len(texts)


# -- in the lore -------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_every_type_gets_the_section_in_the_same_place_in_both_languages(stype):
    profile = load_city_profile(PROFILE_DIR / "greenway_wharf.json")
    s = EnclaveGenerator().generate_settlement(stype, seed=3, profile=profile)

    def headings(lore, marker):
        lines = lore.split("\n")
        index = next(i for i, line in enumerate(lines) if line.startswith(marker))
        before = [x for x in lines[:index] if x.endswith(":") and x.isupper()]
        return len(before), lines[index + 1 : index + 1 + len(profile.districts)]

    if stype is SettlementType.CITY:
        return  # the section is the body of the city, after its introduction
    en_pos, en_lines = headings(s.lore.en, "DISTRICTS:")
    es_pos, es_lines = headings(s.lore.es, "DISTRITOS:")
    assert en_pos == es_pos
    assert len(en_lines) == len(es_lines) == len(profile.districts)
    assert all(profile.districts[i].name in en_lines[i] for i in range(len(en_lines)))


def test_a_city_tells_its_districts_as_paragraphs_after_the_introduction():
    s = EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=42)
    for lore, intro in (
        (s.lore.en, "distinct districts:"),
        (s.lore.es, "distritos diferenciados:"),
    ):
        after = lore.split(intro + "\n", 1)[1].strip("\n").split("\n\n", 1)[0].split("\n")
        assert len(after) == len(s.districts)
        assert not any(line.lstrip().startswith("-") for line in after)


def test_without_districts_there_is_no_section():
    system = EnclaveGenerator()
    for stype in SettlementType:
        s = system.generate_settlement(stype, seed=2)
        if stype is SettlementType.CITY:
            continue
        assert "DISTRICTS" not in s.lore.en and "DISTRITOS" not in s.lore.es
    data = json.loads((PROFILE_DIR / "underhill.json").read_text(encoding="utf-8"))
    data["districts"] = []
    profile = parse_city_profile(data)
    villa = system.generate_settlement(SettlementType.VILLA, seed=2, profile=profile)
    assert "DISTRICTS" not in villa.lore.en and "DISTRITOS" not in villa.lore.es
    city = system.generate_settlement(SettlementType.CITY, seed=2, profile=profile)
    assert len(city.districts) >= 3 and "distinct districts" in city.lore.en  # the rolled ones


def test_the_same_seed_gives_the_same_text():
    profile = load_city_profile(PROFILE_DIR / "underhill.json")
    a = EnclaveGenerator().generate_settlement(SettlementType.CITY, profile=profile)
    b = EnclaveGenerator().generate_settlement(SettlementType.CITY, profile=profile)
    assert a.lore == b.lore
