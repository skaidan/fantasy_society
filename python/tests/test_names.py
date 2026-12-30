"""Proper names of generated settlements: determinism, fit to the place, safety and variety."""

import json
import re
import time

import pytest
from support import SYSTEM, generate, generate_uncached, profile_of

from fantasy_lore import SettlementType, seed_from_text, tables
from fantasy_lore import names as names_module
from fantasy_lore.city_profile import CityProfile
from fantasy_lore.dice import derived_rng
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.interactive import file_stem
from fantasy_lore.names import (
    LOCATION_THEMES,
    NEUTRAL_PREFIXES,
    PATTERNS,
    STEMS,
    THEMES,
    TYPE_SUFFIXES,
    all_names,
    generate_name,
)

LOCATION_TABLES = {
    SettlementType.TRADING_POST: tables.TRADING_POST_LOCATION,
    SettlementType.VILLAGE: tables.VILLAGE_LOCATION,
    SettlementType.VILLA: tables.VILLA_LOCATION,
    SettlementType.CITY: tables.CITY_LOCATION,
    SettlementType.CAPITAL: tables.CAPITAL_LOCATION,
    SettlementType.FORTIFICATION: tables.FORTIFICATION_LOCATION,
}
PAIRS = [(stype, entry.label) for stype, table in LOCATION_TABLES.items() for _, entry in table]
SEEDS = range(1, 201)


@pytest.fixture(scope="module")
def every_name() -> dict[tuple[SettlementType, str], set[str]]:
    """Every name that can come out, by type and location (computed once)."""
    return {pair: all_names(*pair) for pair in PAIRS}


def _names(every: dict[tuple[SettlementType, str], set[str]], stype: SettlementType) -> set[str]:
    return set().union(*(names for (t, _), names in every.items() if t is stype))


def _generated(stype: SettlementType, seeds: range = SEEDS) -> list:
    return [generate(stype, seed) for seed in seeds]


# -- determinism and independence ------------------------------------------------------------


@pytest.mark.parametrize("part", range(4))  # the seeds are dealt in four, to spread the work
@pytest.mark.parametrize("stype", list(SettlementType))
def test_name_is_a_function_of_type_and_seed(stype, part):
    seeds = SEEDS[part::4]
    first = [s.name for s in _generated(stype, seeds)]
    assert first == [generate_uncached(stype, seed).name for seed in seeds]


@pytest.mark.parametrize("stype", list(SettlementType))
def test_name_varies_with_the_seed(stype):
    assert len({s.name for s in _generated(stype)}) > 150


def test_name_matches_the_final_location(system):
    for stype in SettlementType:
        for s in _generated(stype, range(1, 60)):
            assert s.name == generate_name(stype, s.location.label, s.seed)


def test_derived_rng_is_per_part_and_does_not_use_the_small_seed_space():
    a, b = derived_rng(5, "names"), derived_rng(5, "places")
    assert [a.random() for _ in range(3)] != [b.random() for _ in range(3)]
    assert derived_rng(5, "names").random() == derived_rng(5, "names").random()
    assert derived_rng(5, "names").random() != derived_rng(6, "names").random()
    assert seed_from_text("dragon") == 925260  # unchanged: every golden depends on it


@pytest.mark.parametrize("stype", list(SettlementType))
@pytest.mark.usefixtures("choices_by_seed")
def test_the_name_moves_no_other_field(system, monkeypatch, stype):
    def fields(s):
        data = settlement_to_dict(s)
        name = data.pop("name")
        data.pop("lore")
        # the legends, the festivals, the food and the customs tell the name of the town
        return json.dumps(data, ensure_ascii=False).replace(name, "<town>")

    # the professions and the label prose are chosen by a stable hash of the
    # seed and the name, so the fixture chooses them by the seed alone
    real = [fields(generate_uncached(stype, seed)) for seed in range(1, 40)]
    monkeypatch.setattr("fantasy_lore.generators.base.generate_name", lambda *_: "Fixedname")
    assert [fields(generate_uncached(stype, seed)) for seed in range(1, 40)] == real


def test_the_number_of_the_old_names_is_still_drawn(system):
    # with a profile the dice are rolled as without one, so a named settlement from a map
    # has the fields of the unnamed one of the same seed
    for stype in SettlementType:
        for seed in range(1, 30):
            free = generate(stype, seed)
            mapped = generate(stype, seed, _profile())
            for field in ("age", "specialty", "visitor_flow", "size", "leadership", "wealth"):
                assert getattr(free, field) == getattr(mapped, field), (stype, seed, field)


# -- names given by the user or by the map --------------------------------------------------


def _profile(name: str = "underhill") -> CityProfile:
    return profile_of(name)


def test_a_given_name_is_kept_and_never_replaced(system):
    for stype in SettlementType:
        s = system.generate_settlement(stype, name="Eldoria", seed=3)
        assert s.name == "Eldoria"
        assert "Eldoria" in s.lore.en and "Eldoria" in s.lore.es


def test_a_profile_name_is_kept(system, monkeypatch):
    def refuse(*_):
        raise AssertionError("a given name must not be generated")

    monkeypatch.setattr("fantasy_lore.generators.base.generate_name", refuse)
    for stype in SettlementType:
        s = system.generate_settlement(stype, profile=_profile())
        assert s.name == "Underhill"
        s = system.generate_settlement(stype, name="Mine", profile=_profile())
        assert s.name == "Mine"


# -- the same name in both languages ---------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_name_is_the_same_in_both_languages(system, stype):
    for s in _generated(stype, range(1, 25)):
        assert s.name in s.lore.en and s.name in s.lore.es
        assert s.name in settlement_full(s, Language.EN) and s.name in settlement_full(
            s, Language.ES
        )


HEADINGS = {
    SettlementType.TRADING_POST: ("Trading Post", "Puesto comercial"),
    SettlementType.VILLAGE: ("Village", "Pueblo"),
    SettlementType.VILLA: ("Villa", "Villa"),
    SettlementType.CITY: ("City", "Ciudad"),
    SettlementType.CAPITAL: ("Capital", "Capital"),
    SettlementType.FORTIFICATION: ("Fortification", "Fortificación"),
}


@pytest.mark.parametrize("stype", list(SettlementType))
def test_headings_state_the_type_and_the_name(system, stype):
    en, es = HEADINGS[stype]
    for name in (None, "Eldoria"):
        s = system.generate_settlement(stype, name=name, seed=42)
        assert s.lore.en.startswith(f"{en}: {s.name}")
        assert s.lore.es.startswith(f"{es}: {s.name}")


# -- every location has parts, and the parts fit the place -------------------------------------


def test_every_location_label_has_a_theme_with_parts():
    labels = {label for _, label in PAIRS}
    assert labels <= set(LOCATION_THEMES), labels - set(LOCATION_THEMES)
    assert set(LOCATION_THEMES) <= labels, "a theme for a label no table has"
    assert set(LOCATION_THEMES.values()) == set(THEMES)
    for theme in THEMES.values():
        assert len(theme.prefixes) >= 5 and len(theme.suffixes) >= 5


def test_every_type_and_location_has_hundreds_of_names(every_name):
    for pair, names in every_name.items():
        assert len(names) >= 500, pair
    for stype in SettlementType:
        assert len(_names(every_name, stype)) >= 2000, stype


SEA = ("haven", "port", "cove", "strand", "shore", "quay", "wharf", "tide", "gull", "shell")
SEA += ("kelp", "spray", "wave", "dock", "pier", "isle", "holm", "skerry", "reef", "anchor")
SEA += ("mast", "keel", "sail", "surf", "brine", "salt", "mouth")
RIVER = ("ford", "brook", "burn", "bourne", "bridge", "wade", "water", "willow", "otter")
RIVER += ("trout", "ripple", "heron", "silt", "reed", "wash", "span")
COLD = ("frost", "rime", "snow", "hoar", "ice", "north", "wolf", "elk")
HOT = ("dune", "sand", "ember", "dust", "cinder", "saffron", "mesa", "waste", "scar")
HIGH = ("peak", "crag", "tor", "fell", "horn", "crest", "spire", "granite")
UNDER = ("delve", "burrow", "warren", "vault", "gloam", "umber", "lantern", "echo", "hollow")

ALLOWED = {  # the locations that may suggest each kind of place
    "sea": {"Coast", "Coastal Harbor", "Coastal Defense", "Island", "Island Fortress", "Delta"},
    "river": {"River", "River Crossing", "Confluence", "Delta", "Swamp"},
    "cold": {"Tundra", "Mountains", "Mountain Pass"},
    "hot": {"Desert", "Desert Stronghold"},
    "high": {
        "Mountains",
        "Mountain Pass",
        "Tundra",
        "Border Control",
        "Crossroads",
        "Valley",
        "Central Valley",
    },
    "under": {"Underground", "Valley", "Central Valley", "Swamp"},
}
MARKERS = {"sea": SEA, "river": RIVER, "cold": COLD, "hot": HOT, "high": HIGH, "under": UNDER}


def _suggests(word: str, markers: tuple[str, ...]) -> bool:
    return word.startswith(markers) or word.endswith(markers)


def test_no_name_suggests_a_place_the_settlement_is_not_in(every_name):
    problems = []
    for (stype, label), names in every_name.items():
        for kind, markers in MARKERS.items():
            if label not in ALLOWED[kind]:
                problems += [
                    (stype.name, label, name, kind)
                    for name in names
                    if _suggests(name.lower(), markers)
                ][:3]
    assert not problems, problems[:10]


def test_the_themes_do_suggest_their_place(every_name):
    # the check above is not empty: a coast name does end like the sea
    coast = every_name[(SettlementType.VILLAGE, "Coast")]
    assert any(_suggests(n.lower(), SEA) for n in coast)
    desert = every_name[(SettlementType.VILLAGE, "Desert")]
    assert not any(_suggests(n.lower(), SEA) for n in desert)


def test_sample_names_fit_their_location(every_name):
    for (stype, label), names in every_name.items():
        for seed in range(1, 15):
            assert generate_name(stype, label, seed) in names


def test_fortifications_sound_like_fortresses(every_name):
    endings = TYPE_SUFFIXES[SettlementType.FORTIFICATION]
    for (stype, label), names in every_name.items():
        if stype is SettlementType.FORTIFICATION:
            assert all(n.lower().endswith(endings) for n in names), label


def test_trading_posts_sound_like_posts(system, every_name):
    endings = TYPE_SUFFIXES[SettlementType.TRADING_POST]
    posts = _generated(SettlementType.TRADING_POST, range(1, 401))
    share = sum(s.name.lower().endswith(endings) for s in posts) / len(posts)
    assert share >= 0.7
    # and the ones that end in the place still end in a word that suits a post
    for s in posts:
        assert s.name.lower().endswith(endings) or s.name.lower().endswith(
            THEMES[LOCATION_THEMES[s.location.label]].suffixes
        )


def test_every_type_has_patterns_with_weights_and_endings():
    assert set(PATTERNS) == set(SettlementType) == set(TYPE_SUFFIXES)
    for stype in SettlementType:
        assert all(weight > 0 for weight, _, _ in PATTERNS[stype])


# -- safe, pronounceable and original ------------------------------------------------------------

BAD_WORDS = (
    "puta", "puto", "culo", "caca", "pedo", "pene", "mierd", "sida", "sexo", "polla", "tonto",
    "nazi", "fuck", "shit", "cunt", "dick", "cock", "porn", "rape", "slut", "whore", "anus",
    "arse", "tits", "kkk", "coon", "negr", "pipi",
)  # fmt: skip
_REAL_PLACES_TEXT = """aldeburgh ashford bath bedford berlin blackburn bradford brighton bristol cambridge
    canterbury carlisle chester coventry derby dover dublin durham exeter glasgow hastings
    highbury lancaster leeds lincoln liverpool london longford manchester newcastle norwich
    nottingham oldbury oxford plymouth portsmouth reading salisbury sheffield southampton
    stafford stratford sunderland swansea warwick whitby winchester windsor worcester york
    madrid sevilla toledo valencia granada cordoba malaga bilbao burgos leon lugo vigo oviedo
    paris lyon nice calais dunkirk rome milan turin genoa naples venice florence lisbon porto
    vienna prague warsaw moscow athens sparta thebes troy cairo tunis tripoli algiers rabat
    aden oran tyre sidon beirut damascus baghdad tehran kabul delhi mumbai tokyo kyoto osaka
    seoul beijing lima quito bogota caracas havana miami boston denver dallas austin tulsa
    reno mesa phoenix portland seattle memphis jackson columbus nashville oslo bergen stockholm
    helsinki malmo riga tallinn kiev minsk sofia belgrade zagreb sarajevo tirana skopje
    kerry galway cork sligo derry belfast lisburn newry armagh omagh carmarthen aberdeen
    inverness dundee perth stirling elgin ayr paisley falkirk kendal keswick penrith
    scarborough stamford newark luton watford harlow ilford romford dartford crawley
    horsham worthing hove hull ripon ely wells deal bury bolton wigan stoke crewe slough
    ascot epsom hamilton auckland dunedin darwin hobart cairns sydney durban pretoria"""
REAL_PLACES = frozenset(_REAL_PLACES_TEXT.split())


def test_names_are_plain_ascii_words_that_are_safe_in_a_file_name(every_name):
    shape = re.compile(r"[A-Z][a-z]{3,10}")
    for names in every_name.values():
        for name in names:
            assert shape.fullmatch(name), name
            assert not re.search(r"(.)\1\1|[^aeiouy]{4}", name.lower()), name
    assert file_stem("Aldhaven") == "aldhaven"
    assert file_stem("Ñuñoa: Alta/Baja") == "nunoa_alta_baja"
    assert file_stem("???") == "settlement"


def test_no_name_holds_an_offensive_word_or_is_a_real_place(every_name):
    seen = set().union(*every_name.values())
    bad = re.compile("|".join(BAD_WORDS))
    offensive = sorted(n for n in seen if bad.search(n.lower()))
    assert not offensive, offensive[:20]
    assert not {n for n in seen if n.lower() in REAL_PLACES}


def test_the_parts_are_not_cognates_that_need_translation():
    # plain words in the parts are fine as part of a name, but never a whole-word translation
    # issue: every neutral prefix and theme part is lower case ASCII with no spaces
    parts = {*NEUTRAL_PREFIXES, *STEMS}
    for theme in THEMES.values():
        parts |= {*theme.prefixes, *theme.suffixes}
    assert all(re.fullmatch(r"[a-z]+", p) for p in parts)


# -- variety ----------------------------------------------------------------------------------


class _NameIsFinal(Exception):
    """Raised by the stand-in of ``choose_places``, the first step after the name is final."""


def _names_only(monkeypatch, stype, seeds):
    """The names of the settlements of ``seeds``, with the generation stopped as soon as the name
    is final (nothing after it changes it): the same names, a lot sooner."""

    def stop(settlement):
        raise _NameIsFinal(settlement.name)

    names = []
    with monkeypatch.context() as patch:
        patch.setattr("fantasy_lore.generators.base.choose_places", stop)
        for seed in seeds:
            with pytest.raises(_NameIsFinal) as stopped:
                SYSTEM.generate_settlement(stype, seed=seed)
            names.append(stopped.value.args[0])
    return names


@pytest.mark.parametrize("stype", list(SettlementType))
def test_names_rarely_collide(system, monkeypatch, stype):
    names = _names_only(monkeypatch, stype, range(1, 1001))
    # the stopped generation gives the names of the whole one
    assert names[:20] == [s.name for s in _generated(stype, range(1, 21))]
    collisions = 1 - len(set(names)) / len(names)
    # the roots are few on purpose: a name that sounds well matters more than a unique one
    assert collisions < 0.25, collisions


def test_the_name_seam_rules():
    assert names_module.join_parts("vela", "ia") is None  # not a stem: no vowel dropped
    assert names_module.join_parts("silver", "fair") == "Silverfair"
    assert names_module.join_parts("salt", "ton") is None  # no doubled letter at the seam
    assert names_module.join_parts("moss", "stand") is None  # three s in a row
    assert names_module.join_parts("belan", "hold") == "Belanhold"
    assert names_module.join_parts("belan", "ia") == "Belania"


def test_generating_every_pair_is_fast_enough():
    start = time.perf_counter()
    for stype, label in PAIRS:
        generate_name(stype, label, 1)
    assert time.perf_counter() - start < 1
