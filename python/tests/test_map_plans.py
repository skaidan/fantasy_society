"""Phase 12, step 6: each notable place gets a building of the map and a link to its plan."""

import copy
import json
from dataclasses import replace

import pytest
from support import PROFILE_DIR, fresh, generate, generate_uncached, profile_of, raw_profile

from fantasy_lore import SettlementType
from fantasy_lore.city_profile import ProfileError, parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.tree import settlement_markdown, settlements_html
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.maps.places import rule_for
from fantasy_lore.maps.plans import PUBLIC_TYPES, identity, place_buildings

T = SettlementType
NAMES = ["underhill", "greenway_wharf", "moonlight"]
SEEDS = range(1, 41)
SCHEMA = json.loads((PROFILE_DIR / "city-profile.schema.json").read_text(encoding="utf-8"))


def listed(settlement):
    """index -> (district, building) of every public building the settlement's map lists."""
    return {b.index: (i, b) for i, d in enumerate(settlement.districts) for b in d.public_buildings}


def without_list(name):
    data = raw_profile(name)
    for district in data["districts"]:
        district.pop("publicBuildings", None)
    return parse_city_profile(data)


def stripped(data):
    """The exported settlement without the fields of this step."""
    data = copy.deepcopy(data)
    for place in data["notable_places"]:
        place.pop("building", None)
        place.pop("plan", None)
    return data


# -- the profile ---------------------------------------------------------------------------------


@pytest.mark.parametrize("name", NAMES)
def test_committed_profiles_carry_the_list(name):
    profile = profile_of(name)
    lists = [d.public_buildings for d in profile.districts]
    assert any(lists)
    for district, items in zip(profile.districts, lists, strict=True):
        assert [b.index for b in items] == sorted(b.index for b in items)
        for b in items:
            assert b.type in PUBLIC_TYPES
            assert b.plan is None or b.plan.startswith("https://watabou.github.io/")
        for kind in PUBLIC_TYPES:
            assert sum(b.type == kind for b in items) == district.buildings.get(kind, 0)


def test_an_old_profile_without_the_key_loads_with_no_list():
    profile = without_list("underhill")
    assert all(d.public_buildings == () for d in profile.districts)


def _python_accepts(data):
    try:
        parse_city_profile(data)
    except ProfileError:
        return False
    return True


def _with(item, name="moonlight"):
    data = raw_profile(name)
    data["districts"][0]["publicBuildings"] = item
    return data


GOOD = {"index": 3, "type": "market", "plan": None}
URL = "https://watabou.github.io/dwellings/?seed=5&tags=small"
BAD = {
    "empty list": [],
    "not a list": {"index": 3},
    "bad type": [{**GOOD, "type": "forge"}],
    "negative index": [{**GOOD, "index": -1}],
    "fractional index": [{**GOOD, "index": 1.5}],
    "missing plan": [{"index": 3, "type": "market"}],
    "extra field": [{**GOOD, "x": 1}],
    "other host": [{**GOOD, "plan": "https://example.com/?seed=1"}],
    "http": [{**GOOD, "plan": "http://watabou.github.io/dwellings/?seed=1"}],
    "fragment": [{**GOOD, "plan": URL + "#x"}],
    "space": [{**GOOD, "plan": URL + " x"}],
    "angle bracket": [{**GOOD, "plan": URL + "<x"}],
    "plan not a string": [{**GOOD, "plan": 5}],
}


@pytest.mark.parametrize("label", BAD)
def test_a_bad_list_is_refused_as_the_schema_refuses_it(label):
    jsonschema = pytest.importorskip("jsonschema")
    data = _with(BAD[label])
    assert not jsonschema.Draft202012Validator(SCHEMA).is_valid(data)
    assert not _python_accepts(data)


def test_a_good_list_is_accepted_by_both():
    jsonschema = pytest.importorskip("jsonschema")
    for item in ([GOOD], [GOOD, {"index": 9, "type": "temple", "plan": URL}]):
        data = _with(item)
        assert jsonschema.Draft202012Validator(SCHEMA).is_valid(data)
        assert _python_accepts(data)


# -- the choice ------------------------------------------------------------------------------------


@pytest.mark.parametrize("name", NAMES)
def test_each_place_gets_a_matching_building_of_its_district_never_shared(name):
    given = 0
    for seed in SEEDS:
        s = generate(T.CITY, seed, name)
        buildings = listed(s)
        taken = []
        for place in s.notable_places:
            if place.building is None:
                assert place.plan is None
                continue
            given += 1
            assert place.district is not None
            district, building = buildings[place.building]
            assert district == place.district
            assert building.type in PUBLIC_TYPES & set(rule_for(place.kind).buildings)
            assert place.plan == building.plan
            taken.append(place.building)
        assert len(taken) == len(set(taken))
    assert given > 20


@pytest.mark.parametrize("name", NAMES)
def test_a_place_with_no_matching_building_gets_none(name):
    seen = 0
    for seed in SEEDS:
        s = generate(T.CITY, seed, name)
        for place in s.notable_places:
            rule = rule_for(place.kind)
            wanted = PUBLIC_TYPES & set(rule.buildings) if rule else set()
            if place.district is None:
                here = []
            else:
                here = [b for b in s.districts[place.district].public_buildings if b.type in wanted]
            if not here:
                seen += 1
                assert place.building is None and place.plan is None
    assert seen > 0


def test_a_place_that_needs_no_public_type_gets_none():
    checked = 0
    for seed in SEEDS:
        for place in generate(T.CITY, seed, "underhill").notable_places:
            rule = rule_for(place.kind)
            if rule is None or not PUBLIC_TYPES & set(rule.buildings):
                checked += 1
                assert place.building is None
    assert checked > 0


@pytest.mark.parametrize("name", NAMES)
def test_the_choice_is_stable_and_moves_nothing_else(name):
    first = settlement_to_dict(generate_uncached(T.CITY, 5, name))
    second = settlement_to_dict(generate_uncached(T.CITY, 5, name))
    assert first == second
    bare = settlement_to_dict(generate_uncached(T.CITY, 5, without_list(name)))
    assert stripped(first) == bare


def test_the_same_place_gets_the_same_building_whatever_the_order_of_the_others():
    s = fresh(T.CITY, 3, "underhill")
    expected = [(p.building, p.plan) for p in s.notable_places]
    place_buildings(s)
    assert [(p.building, p.plan) for p in s.notable_places] == expected


def test_the_identity_of_a_place_is_stable_text():
    s = generate(T.CITY, 3, "underhill")
    place = s.notable_places[0]
    assert identity(s, place) == f"place:{s.seed}:{place.kind}:{place.name.en}"


def test_two_places_of_one_kind_in_one_district_take_different_buildings():
    s = fresh(T.CITY, 3, "underhill")
    district = next(
        i
        for i, d in enumerate(s.districts)
        if sum(b.type == "tavern" for b in d.public_buildings) >= 2
    )
    taverns = sum(b.type == "tavern" for b in s.districts[district].public_buildings)
    template = s.notable_places[0]
    s.notable_places = []
    for n in range(taverns + 1):
        place = copy.deepcopy(template)
        place.kind, place.district = "Tavern", district
        place.name = replace(place.name, en=f"The Same Name {n % 2}")  # a name twice
        s.notable_places.append(place)
    place_buildings(s)
    got = [p.building for p in s.notable_places if p.building is not None]
    assert len(got) == len(set(got)) == taverns  # the last place finds none left


# -- nothing changes without the list -------------------------------------------------------------


def test_without_the_list_no_place_has_a_building_and_the_export_has_no_new_key():
    for name in NAMES:
        s = generate(T.CITY, 4, without_list(name))
        data = settlement_to_dict(s)
        for place in data["notable_places"]:
            assert "building" not in place and "plan" not in place
        assert all("public_buildings" not in d for d in data["districts"])
        assert "Plan" not in settlement_full(s, Language.EN)
        assert "Plano:" not in settlement_full(s, Language.ES)


@pytest.mark.parametrize("stype", list(T))
def test_a_dice_rolled_settlement_has_none(stype):
    s = generate(stype, 11)
    assert all(p.building is None for p in s.notable_places)
    data = settlement_to_dict(s)
    assert "plan" not in json.dumps(data["notable_places"])
    assert all("public_buildings" not in d for d in data["districts"])


# -- the output --------------------------------------------------------------------------------------


def _with_plan(name="underhill"):
    for seed in SEEDS:
        s = fresh(T.CITY, seed, name)
        if any(p.plan for p in s.notable_places):
            return s
    raise AssertionError("no place with a plan")


def test_the_plan_line_in_the_text_in_both_languages():
    s = _with_plan()
    place = next(p for p in s.notable_places if p.plan)
    en = settlement_full(s, Language.EN)
    es = settlement_full(s, Language.ES)
    assert f"      Plan: {place.plan}\n" in en
    assert f"      Plano: {place.plan}\n" in es
    assert "Plano:" not in en and "Plan:" not in es.replace("Plano:", "")


def test_the_plan_line_follows_the_story_of_its_place():
    s = _with_plan()
    place = next(p for p in s.notable_places if p.plan)
    lines = settlement_full(s, Language.EN).splitlines()
    at = lines.index(f"      Plan: {place.plan}")
    assert lines[at - 1].strip() == place.story.en
    assert lines[at - 2].strip() == place.trait.en


def test_a_null_plan_gets_a_building_in_the_data_and_no_line():
    s = _with_plan()
    place = next(p for p in s.notable_places if p.plan)
    for other in s.notable_places:
        other.plan = None
    data = settlement_to_dict(s)
    entry = data["notable_places"][s.notable_places.index(place)]
    assert entry["building"] == place.building and entry["plan"] is None
    assert "Plan:" not in settlement_full(s, Language.EN)
    assert "[Plan]" not in settlement_markdown(s, [Language.EN])


def test_markdown_has_a_link():
    s = _with_plan()
    place = next(p for p in s.notable_places if p.plan)
    md = settlement_markdown(s)
    assert f"  - [Plan]({place.plan})" in md
    assert f"  - [Plano]({place.plan})" in md


def test_html_has_a_link_with_the_url_escaped():
    s = _with_plan()
    place = next(p for p in s.notable_places if p.plan)
    page = settlements_html([s])
    assert f'<li><a href="{place.plan.replace("&", "&amp;")}">Plan</a></li>' in page
    assert ">Plano</a>" in page


def test_the_json_has_building_and_plan_after_the_district():
    s = _with_plan()
    data = settlement_to_dict(s)
    place = next(p for p in data["notable_places"] if "building" in p)
    keys = list(place)
    assert keys[-3:] == ["district", "building", "plan"]
    assert isinstance(place["building"], int)
    assert place["plan"] is None or place["plan"].startswith("https://watabou.github.io/")
    assert all("public_buildings" not in d for d in data["districts"])
    json.dumps(data)
