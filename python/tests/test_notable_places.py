"""Notable places: the choice, the tables, the texts and the lore."""

import dataclasses
import json
import re

import pytest
from support import generate, generate_uncached

from fantasy_lore import EnclaveGenerator, SettlementType, tables
from fantasy_lore.dice import derived_rng, seed_from_text
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.models import Settlement
from fantasy_lore.places import build as places
from fantasy_lore.places.names import NAMES
from fantasy_lore.places.stories import STORIES
from fantasy_lore.places.traits import TRAITS

EN, ES = Language.EN, Language.ES
SEEDS = range(1, 41)
COMMON = ("tavern", "inn", "smith", "healer", "temple", "shrine")


def _table_entries() -> set[str]:
    found: set[str] = set()
    for name in dir(tables):
        if name.endswith(("_SHOPS", "_SERVICES", "_WORSHIP_PLACES")):
            value = getattr(tables, name)
            if isinstance(value, list):
                found |= set(value)
    return found


def _families() -> set[str]:
    return {family for family, _, _ in places.ENTRIES.values()}


def _generate(stype, seed):
    return generate(stype, seed)


# -- the stream ------------------------------------------------------------------


def test_the_derived_stream_is_deterministic_and_separate():
    a = [derived_rng(7, "places").random() for _ in range(3)]
    assert a == [derived_rng(7, "places").random() for _ in range(3)]
    assert derived_rng(7, "places").random() != derived_rng(7, "names").random()
    assert derived_rng(7, "places").random() != derived_rng(8, "places").random()
    assert seed_from_text("7:places") < 1000000  # the old derivation is not what is used


@pytest.mark.parametrize("stype", list(SettlementType))
def test_no_other_field_depends_on_the_places(stype, monkeypatch):
    with_places = _generate(stype, 42)
    monkeypatch.setattr(places, "choose_places", lambda settlement: [])
    monkeypatch.setattr("fantasy_lore.generators.base.choose_places", lambda settlement: [])
    without = generate_uncached(stype, 42)
    assert with_places.notable_places and not without.notable_places
    fields = [
        f.name
        for f in dataclasses.fields(Settlement)
        if f.name
        not in (
            "notable_places",
            "society",
            "lore",
            "hooks",
            "festivals",
            "customs",
            "legends",
            "prices",
            "trade",
            "food",
            "laws",
            "history",
            "notices",
            "around",
            "weather",
            "faith",
            "encounters",
        )
    ]
    for name in fields:
        assert getattr(with_places, name) == getattr(without, name), name


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_same_seed_gives_the_same_places(stype):
    assert generate_uncached(stype, 9).notable_places == generate_uncached(stype, 9).notable_places


# -- the tables are complete -----------------------------------------------------------


def test_every_entry_of_every_table_is_mapped_or_never_notable():
    entries = _table_entries()
    assert entries <= set(places.ENTRIES) | set(places.NEVER_NOTABLE)
    assert not set(places.ENTRIES) & set(places.NEVER_NOTABLE)
    assert (set(places.ENTRIES) | set(places.NEVER_NOTABLE)) <= entries, "an entry no table has"
    assert all(places.NEVER_NOTABLE.values()), "every exclusion has a reason"


def test_every_family_has_names_traits_and_stories_in_both_languages():
    assert _families() == set(NAMES) == set(TRAITS) == set(STORIES)
    for family in _families():
        names = 40 if family in COMMON else 20
        texts = 12 if family in COMMON else 8
        assert len(NAMES[family]) >= names, family
        assert len(set(NAMES[family])) == len(NAMES[family]), family
        assert len(TRAITS[family]) >= texts and len(STORIES[family]) >= texts, family
        for pairs in (NAMES[family], TRAITS[family], STORIES[family]):
            assert all(en.strip() and es.strip() for en, es in pairs)
        for en, es in TRAITS[family] + STORIES[family]:
            assert en.rstrip().endswith((".", "?", "!")) and es.rstrip().endswith((".", "?", "!"))
        assert all(len(re.findall(r"[.!?](?:\s|$)", s)) <= 3 for _, s in STORIES[family])


def test_every_kind_has_a_phrase_and_the_prefixes_are_for_worship():
    for family, en, es in places.ENTRIES.values():
        assert en.split()[0] in ("a", "an") and es.split()[0] in ("un", "una", "unas", "la")
        assert family in NAMES
    assert set(places.PREFIXES) <= set(places.ENTRIES)
    assert {places.family_of(k) for k in places.PREFIXES} <= set(places.TAIL_FAMILIES)


# -- Spanish agreement -------------------------------------------------------------------


def test_spanish_names_agree_in_gender_and_number():
    banned = ("Alba", "Agua", "Águila", "Arma", "Hacha", "Ala", "Ascua", "Alma")
    for family, pairs in NAMES.items():
        for _, es in pairs:
            assert not re.search(r"[«»\"]", es), es
            if family in places.TAIL_FAMILIES:
                es = "El " + es.removeprefix("del ") if es.startswith("del ") else es
                es = re.sub(r"^de (la|los|las) ", lambda m: m[1].capitalize() + " ", es)
            words = es.split()
            article, adjective = words[0], words[-1]
            assert article in ("El", "La", "Los", "Las"), es
            assert not any(b in words for b in banned), es
            if article in ("El", "Los") and not adjective.isdigit():
                assert not adjective.endswith("a") or adjective in ("Dos", "Tres", "Cuatro"), es
            if article == "La" and adjective.endswith("o"):
                assert adjective in ("Mano",), es
            assert not (article == "Las" and adjective.endswith("o") and adjective != "Mano"), es
            assert not (article == "Los" and adjective.endswith("as")), es
            assert len(words) >= 3, es


def test_a_number_name_takes_its_plural_article():
    names = dict(NAMES["tavern"])
    assert names["The Three Crows"] == "Los Tres Cuervos"
    assert names["The Two Mugs"] == "Las Dos Jarras"
    assert dict(NAMES["tavern"])["The Drunken Stag"] == "El Ciervo Borracho"
    assert dict(NAMES["smith"])["The Cold Anvil"] == "El Yunque Frío"
    assert places._name_pair("Shrine", 0)[1].startswith("Santuario de la")
    assert ("Shrine of the Three Candles", "Santuario de las Tres Velas") in [
        places._name_pair("Shrine", i) for i in range(len(NAMES["shrine"]))
    ]


# -- the choice --------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_counts_families_and_names(stype):
    for seed in SEEDS:
        s = _generate(stype, seed)
        listed = [
            (g, k)
            for g, items in zip(places.GROUPS, (s.shops, s.services, s.worship_places), strict=True)
            for k in items
            if k in places.ENTRIES
        ]
        available = {places.family_of(k) for _, k in listed}
        chosen = s.notable_places
        assert len(chosen) == min(places.PLACE_COUNTS[stype], len(available)), (stype, seed)
        families = [places.family_of(p.kind) for p in chosen]
        assert len(set(families)) == len(families), "two places of one family"
        assert len({p.name.en for p in chosen}) == len(chosen), "a name repeats"
        assert len({p.name.es for p in chosen}) == len(chosen)
        for p in chosen:
            assert (p.group, p.kind) in listed, "a place the settlement does not have"
        if places.PLACE_COUNTS[stype] >= 3 and any(g == "worship" for g, _ in listed):
            assert any(p.group == "worship" for p in chosen), (stype, seed)


def test_counts_by_type():
    assert places.PLACE_COUNTS == {
        SettlementType.VILLAGE: 2,
        SettlementType.TRADING_POST: 2,
        SettlementType.FORTIFICATION: 2,
        SettlementType.VILLA: 3,
        SettlementType.CITY: 5,
        SettlementType.CAPITAL: 6,
    }


def _bare(stype, shops=(), services=(), worship=()):
    return Settlement(
        settlement_type=stype,
        seed=5,
        shops=list(shops),
        services=list(services),
        worship_places=list(worship),
    )


def test_nothing_that_the_settlement_lacks_is_chosen():
    s = _bare(SettlementType.CITY, shops=["Baker", "Mason"])
    assert {p.kind for p in places.choose_places(s)} == {"Baker", "Mason"}
    s = _bare(SettlementType.CAPITAL, shops=["Baker"], worship=["Temple District"])
    assert [p.kind for p in places.choose_places(s)] == ["Baker"]  # never notable
    assert places.choose_places(_bare(SettlementType.CITY)) == []
    assert places.choose_places(_bare(SettlementType.CITY, worship=["Temple District"])) == []


def test_plural_entries_give_one_place_and_variety_is_preferred():
    s = _bare(
        SettlementType.CITY,
        shops=["Blacksmith", "Tavern"],
        services=["Blacksmiths", "Inn", "Healers"],
        worship=["Shrines", "Altars", "Cathedral"],
    )
    for seed in range(30):
        s.seed = seed
        chosen = places.choose_places(s)
        families = [places.family_of(p.kind) for p in chosen]
        assert len(set(families)) == len(families) == 5
        assert sum(p.group == "worship" for p in chosen) >= 1
        assert sum(p.kind in ("Blacksmith", "Blacksmiths") for p in chosen) <= 1
        assert sum(p.kind in ("Shrines", "Altars") for p in chosen) <= 1


def test_a_map_without_a_tavern_or_temple_has_none_notable():
    for seed in range(1, 25):
        for stype in SettlementType:
            s = generate(stype, seed, "underhill")
            have = set(s.shops) | set(s.services) | set(s.worship_places)
            assert all(p.kind in have for p in s.notable_places)


# -- both languages, the same index --------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_both_languages_come_from_the_same_pair(stype):
    for seed in SEEDS:
        for p in _generate(stype, seed).notable_places:
            family = places.family_of(p.kind)
            assert (p.trait.en, p.trait.es) in TRAITS[family]
            assert (p.story.en, p.story.es) in STORIES[family]
            assert (p.name.en, p.name.es) in [
                places._name_pair(p.kind, i) for i in range(len(NAMES[family]))
            ]


# -- no contradiction with the settlement -------------------------------------------------

FORBIDDEN_EN = r"river|sea|ocean|war|battle|road|roads|city|town|village|siege|army|soldiers?|snow|desert|mountains?|harbou?r|coast|garrison|walls of|gates? of"
FORBIDDEN_ES = r"río|mar|océano|guerra|batalla|carretera|ciudad|pueblo|aldea|asedio|ejército|soldados?|nieve|desierto|montañas?|puerto|costa|guarnición|murallas"


def test_texts_state_nothing_about_the_settlement_and_name_no_person():
    pattern_en = re.compile(rf"\b({FORBIDDEN_EN})\b", re.I)
    pattern_es = re.compile(rf"\b({FORBIDDEN_ES})\b", re.I)
    for family in _families():
        for en, es in TRAITS[family] + STORIES[family]:
            assert not pattern_en.search(en), (family, en)
            assert not pattern_es.search(es), (family, es)


# -- the lore ---------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_every_type_tells_the_places_as_paragraphs(stype):
    for seed in (3, 7, 42):
        s = _generate(stype, seed)
        assert s.notable_places
        for lore, heading in ((s.lore.en, "NOTABLE PLACES:"), (s.lore.es, "LUGARES DESTACADOS:")):
            block = lore.split(heading + "\n", 1)[1]
            block = re.split(r"\n\n[A-ZÁÉÍÓÚ&' ]+:\n|\n\n[A-ZÁÉÍÓÚ&' ]+:$", block, maxsplit=1)[0]
            assert len(block.split("\n\n")) == len(s.notable_places)
        # after the lists of shops, services and worship
        if stype is not SettlementType.FORTIFICATION:
            assert s.lore.en.index("NOTABLE PLACES") > s.lore.en.rindex("Worship")
        else:  # the fortification tells its services in prose: the section follows them
            assert s.lore.en.index("SERVICES & AMENITIES") < s.lore.en.index("NOTABLE PLACES")
            assert s.lore.en.index("NOTABLE PLACES") < s.lore.en.index("OVERVIEW")
        assert "NOTABLE PLACES" in settlement_full(s, EN)
        assert "LUGARES DESTACADOS" in settlement_full(s, ES)


def test_the_openings_do_not_repeat_between_neighbours():
    s = _generate(SettlementType.CAPITAL, 3)
    paragraphs = places.place_paragraphs(s.notable_places, EN)
    assert len({p.split(" ", 2)[0] + p.split(" ", 2)[1] for p in paragraphs}) > 1
    assert len(set(paragraphs)) == len(paragraphs)


def test_a_settlement_without_places_has_no_section():
    s = _generate(SettlementType.VILLAGE, 4)
    assert s.notable_places
    assert places.place_paragraphs([], EN) == []


def test_places_are_exported_in_both_languages():
    system = EnclaveGenerator()
    s = system.generate_settlement(SettlementType.CITY, seed=42)
    data = json.loads(system.export_to_json(s))
    assert len(data["notable_places"]) == len(s.notable_places)
    first = data["notable_places"][0]
    assert set(first) == {"kind", "group", "name", "trait", "story"}
    assert set(first["name"]) == {"en", "es"} and first["name"]["es"]


def test_settlements_do_not_all_open_the_section_alike():
    firsts = set()
    for seed in range(1, 40):
        s = _generate(SettlementType.CITY, seed)
        name = s.notable_places[0].name.es
        firsts.add(places.place_paragraphs(s.notable_places, ES)[0].split(name)[0])
    assert len(firsts) >= 3
    assert not any(first.startswith("Otro") for first in firsts)


@pytest.fixture
def counted_frames(monkeypatch):
    """The frame of a position, not of the order of the settlement."""
    monkeypatch.setattr(places, "framed", lambda options, n, key: options[n % len(options)])


@pytest.mark.usefixtures("counted_frames")
def test_a_name_that_opens_with_its_kind_takes_an_article():
    text = {
        (
            "Catedral de la Aurora",
            1,
        ): "Cualquier visitante oirá hablar de la Catedral de la Aurora.",
        ("Altar de la Aurora", 1): "Cualquier visitante oirá hablar del Altar de la Aurora.",
        ("Capilla de la Aurora", 4): "La Capilla de la Aurora merece una mención.",
    }
    for (name, index), expected in text.items():
        place = places.NotablePlace(
            kind="Altar",
            group="worship",
            name=LocalizedText("X", name),
            trait=LocalizedText("t", "t"),
            story=LocalizedText("s", "s"),
        )
        assert places.place_paragraph(place, index, ES).startswith(expected)
