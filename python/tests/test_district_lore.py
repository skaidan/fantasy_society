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


def test_every_rolled_name_has_a_flavour_an_article_and_a_number():
    assert set(district_lore.ROLLED) == set(CITY_DISTRICT_TYPES)
    assert set(district_lore.ROLLED_FLAVOUR.values()) <= set(district_lore.FLAVOURS)
    assert {article for _, article, _ in district_lore.ROLLED.values()} <= {"El", "La", "Los"}
    assert [n for n, (_, _, plural) in district_lore.ROLLED.items() if plural] == ["Slums"]


def test_every_flavour_and_wealth_has_sentences_in_both_languages():
    assert set(DISTRICT_TYPES) <= set(district_lore.FLAVOURS)
    assert set(district_lore.KIND_EN) == set(district_lore.KIND_ES) == set(DISTRICT_TYPES)
    assert set(CITY_DISTRICT_CHARACTERS) == set(district_lore.WEALTHS)
    assert set(district_lore.BODIES) == {
        (f, w) for f in district_lore.FLAVOURS for w in district_lore.WEALTHS
    }
    for key, pairs in district_lore.BODIES.items():
        assert len(pairs) >= (10 if key == ("mixed", "Moderate") else 3), key
        for en, es in pairs:
            # the same shape in both languages: same slots, a population slot exactly once
            for slot in ("{name}", "{app}", "{tail}"):
                assert en.count(slot) == es.count(slot), (en, es)
            assert en.count("{app}") + en.count("{tail}") == 1 and en.count("{name}") == 1, en
            assert en.count("[") == es.count("["), (en, es)
    assert len(set(district_lore.BODIES[("mixed", "Moderate")])) == len(
        district_lore.BODIES[("mixed", "Moderate")]
    )
    # the pair every map is mostly made of has short sentences
    for en, _ in district_lore.BODIES[("mixed", "Moderate")]:
        assert len(en) < 90, en
    assert len(district_lore.EMPTY_EN) == len(district_lore.EMPTY_ES) == district_lore.OPENINGS
    for size in CITY_DISTRICT_POPULATIONS:
        assert size in district_lore.SIZE_WORD_EN and size in district_lore.SIZE_WORD_ES


@pytest.mark.parametrize("language", [EN, ES])
def test_every_type_wealth_and_population_reads_as_one_or_two_sentences(language):
    for type_ in district_lore.FLAVOURS:
        for wealth in district_lore.WEALTHS:
            for inhabitants in (0, 1, 5, 500, None):
                for rotation in range(24):
                    # `rotation` neighbours put the district at each variant
                    districts = [map_district(name=f"D{k}") for k in range(rotation)]
                    districts.append(
                        map_district("Hearth", type_, wealth, inhabitants, "Small")
                        if inhabitants is not None
                        else District("Hearth", "Small", wealth, id="d", type=type_)
                    )
                    text = paragraphs(districts, language)[-1]
                    assert "Hearth" in text and not re.search(r"[{}\[\]]|None", text), text
                    sentences = re.findall(r"[^.!?]+[.!?]", text)
                    assert 1 <= len(sentences) <= 2, text
                    assert "".join(sentences).strip() == text.strip()


def test_rolled_districts_lead_with_their_kind_and_an_article(caplog):
    for name, (flavour, article, _) in district_lore.ROLLED.items():
        for wealth in district_lore.WEALTHS:
            d = District(name, "Medium", wealth)
            with caplog.at_level(logging.WARNING):
                en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
            assert en.startswith(f"The {name}"), en
            assert es.startswith(article + " ") and "«" not in es, es
            assert "is a district" not in en and "es un distrito," not in es
            assert any(
                district_lore.matches(e, en) for e, _ in district_lore.BODIES[flavour, wealth]
            )
            assert any(
                district_lore.matches(s, es) for _, s in district_lore.BODIES[flavour, wealth]
            )
            assert "middling" in en and "mediana" in es
    assert not [r for r in caplog.records if "missing translation" in r.getMessage()]


def test_a_plural_rolled_name_takes_plural_verbs():
    for wealth in district_lore.WEALTHS:
        for rotation in range(4):
            districts = [map_district(name=f"D{k}") for k in range(rotation)]
            districts.append(District("Slums", "Large", wealth))
            en = paragraphs(districts, EN)[-1]
            es = paragraphs(districts, ES)[-1]
            assert en.startswith("The Slums") and es.startswith("Los Barrios bajos")
            assert not re.search(r"\b(gives|offers|makes|houses|it has|its|it is)\b", en), en
            assert not re.search(r"\b(da|ofrece|alberga|tiene|cuenta|se las arregla)\b", es), es


def test_names_of_a_map_are_proper_names_and_decide_nothing():
    # a name that looks like a type says nothing: only the stored type counts
    d = map_district("Temple Quarter", "industrial", "Poor", 40)
    en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
    assert en.startswith("Temple Quarter") and es.startswith("Temple Quarter")
    assert any(district_lore.matches(e, en) for e, _ in district_lore.BODIES["industrial", "Poor"])
    assert any(district_lore.matches(s, es) for _, s in district_lore.BODIES["industrial", "Poor"])


# -- edge cases ----------------------------------------------------------------


def test_nobody_lives_there():
    d = map_district("Castle", "noble", "Rich", 0)
    en, es = paragraphs([d], EN)[0], paragraphs([d], ES)[0]
    assert re.search(r"[Nn]obody|no inhabitants", en) and "wealthy" in en and "noble" in en
    assert re.search(r"[Nn]adie|no tiene habitantes|sin un solo habitante", es)
    assert "acomodado" in es and "noble" in es
    for text, words in (
        (en, ("small", "populous", "people", "residents", "population", "families", "home to")),
        (es, ("pequeñ", "numeros", "personas", "residentes", "població", "familias")),
    ):
        assert not any(w in text.lower() for w in words), text


def test_a_single_inhabitant_is_singular():
    d = map_district("Lodge", "residential", "Poor", 1)
    for language in (EN, ES):
        for rotation in range(6):
            districts = [map_district(name=f"D{k}") for k in range(rotation)] + [d]
            text = paragraphs(districts, language)[-1]
            assert re.search(r"single|one person|único|una sola", text), text
            assert not re.search(r"inhabitants|habitantes|\d+ (people|personas)", text), text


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
        map_district("North Docks", "merchant", inhabitants=7),
    ]
    en, es = paragraphs(districts, EN), paragraphs(districts, ES)
    assert "district called" not in en[0] and "llamado" not in es[0]
    assert en[2].startswith("A second district called North Docks")
    assert es[2].startswith("Otro distrito llamado North Docks")
    assert "A third district called North Docks" in en[3]
    assert "otro distrito llamado North Docks" in es[3] or "Otro distrito llamado" in es[3]
    assert en[4].startswith("Another district called North Docks")


# -- variation ----------------------------------------------------------------


def _normalised(text: str, d: District) -> str:
    return re.sub(r"\d+", "N", text.replace(d.name, "NAME"))


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.;:])\s+", text) if s.strip()]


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
    # not even the sentence that says what the district lives on
    bodies = [re.split(r"; ", x)[0] for x in texts]
    bodies = [re.sub(r"^NAME(, [^,]+,)?", "NAME", b) for b in bodies]
    bodies = [b for b, d in zip(bodies, s.districts, strict=True) if d.inhabitants != 0]
    assert len(set(bodies)) == len(bodies), "two districts live the same way"


@pytest.mark.parametrize("name", PROFILES)
def test_neighbours_do_not_take_the_same_shape(name):
    profile = load_city_profile(PROFILE_DIR / f"{name}.json")
    s = EnclaveGenerator().generate_settlement(SettlementType.CITY, profile=profile)
    plans = district_lore.plan_districts(s.districts)
    for a, b, da, db in zip(plans, plans[1:], s.districts, s.districts[1:], strict=False):
        if da.inhabitants == 0 or db.inhabitants == 0:
            continue
        shape_a = (
            "{tail}" in district_lore.BODIES[district_lore.flavour_of(da), da.character][a.body][0]
        )
        shape_b = (
            "{tail}" in district_lore.BODIES[district_lore.flavour_of(db), db.character][b.body][0]
        )
        assert shape_a != shape_b


def test_the_rolled_names_and_sentences_never_repeat_when_variants_remain():
    for wealth in district_lore.WEALTHS:
        districts = [District("Merchant District", "Medium", wealth) for _ in range(3)]
        texts = paragraphs(districts, EN)
        assert len(set(texts)) == 3


def test_variation_survives_a_dozen_districts_of_one_kind():
    districts = [map_district(f"Ward {i}", inhabitants=100 + i) for i in range(10)]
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
        block = lines[index + 1 : index + 1 + 2 * len(profile.districts)]
        assert all(not line for line in block[1::2])  # a blank line between paragraphs
        return len(before), block[::2]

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
        block = lore.split(intro + "\n\n", 1)[1].split("\n\nCOMMUNITY", 1)[0]
        block = block.split("\n\nCOMUNIDAD", 1)[0]
        after = block.split("\n\n")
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
