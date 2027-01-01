"""The world around a burg (Azgaar): the profile block, the mapping tables and the lore it writes.

The base profiles are in ``tests/data/world``: ``fantasy-city world`` wrote them from the small
Azgaar fixtures of the TypeScript tests (``typescript/tests/azgaar/fixtures``), so the two
packages agree on the contract. Every table row of ``docs/AZGAAR_MAPPINGS.md`` has a test here.
"""

import copy
import json
import os
from collections import Counter
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore import tables as dice_tables
from fantasy_lore.city_profile import ProfileError, parse_city_profile
from fantasy_lore.coherence import violations
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.tree import settlement_markdown, settlements_html
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.maps.rules import denied, lacks
from fantasy_lore.world.info import ProfileWorld, WorldError, parse_world
from fantasy_lore.world.rules import (
    group_key,
    world_government,
    world_location,
    world_production,
    world_settlement_type,
)
from fantasy_lore.world.tables import (
    COOPERATIVE,
    FOCUS_BY_GROUP,
    GOVERNMENT,
    HOOK_BY_RELATION,
    MONARCHY_CAPITAL_DICE,
    PRODUCTION_BY_BIOME,
    TERRAIN_BY_BIOME,
    TYPE_BY_GROUP,
)

T = SettlementType
ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).parent / "data" / "world"
GOLDEN = Path(__file__).parent / "snapshots" / "world"
SCHEMA = json.loads(
    (ROOT / "data" / "city_profiles" / "city-profile.schema.json").read_text(encoding="utf-8")
)
BURGS = [1, 2, 3, 16, 20, 30, 69, 94]


def base(burg: int) -> dict:
    """A profile ``fantasy-city world`` wrote from the fixture world (every burg is map-less)."""
    (path,) = DATA.glob(f"{burg}-*.json")
    return json.loads(path.read_text(encoding="utf-8"))


def w(**changes) -> ProfileWorld:
    """A world block, from the capital's, with some fields replaced (None removes one)."""
    data = copy.deepcopy(base(1)["world"])
    for key, value in changes.items():
        if value is None:
            data.pop(key, None)
        else:
            data[key] = value
    return parse_world(data)


def generate(data: dict, **kwargs):
    return EnclaveGenerator().generate_settlement(profile=parse_city_profile(data), **kwargs)


def with_world(burg: int = 1, **changes) -> dict:
    """The profile of a burg with some fields of its world replaced (None removes one)."""
    data = base(burg)
    for key, value in changes.items():
        if value is None:
            data["world"].pop(key, None)
        else:
            data["world"][key] = value
    return data


def without_world(burg: int) -> dict:
    data = base(burg)
    del data["world"], data["mapless"]
    return data


# -- the contract: the schema and Python agree ---------------------------------------------------


def _schema_accepts(data) -> bool:
    jsonschema = pytest.importorskip("jsonschema")
    return jsonschema.Draft202012Validator(SCHEMA).is_valid(data)


def _python_accepts(data) -> bool:
    try:
        parse_city_profile(data)
    except ProfileError:
        return False
    return True


BURG = {"id": 5, "name": "Zassen"}
ECONOMY = {
    "goods": [{"name": "Timber", "tags": ["fuel"], "amount": 2.11}],
    "market": {"center": BURG, "isCenter": False, "dear": ["Salt"], "cheap": []},
    "trade": {
        "exports": [{"good": "Timber", "to": BURG, "amount": 3}],
        "imports": [{"good": "Salt", "from": BURG, "amount": 1.5}],
    },
}


def test_the_economy_is_carried_on_the_world_and_not_yet_told():
    data = base(1)
    data["world"].update(copy.deepcopy(ECONOMY))
    assert _schema_accepts(data) and _python_accepts(data)
    world = parse_city_profile(data).world
    assert world.goods[0].name == "Timber"
    assert world.market.center.id == 5
    assert world.trade.imports[0].partner.name == "Zassen"
    told = settlement_to_dict(generate(data))["world"]
    assert not {"goods", "market", "trade"} & set(told)


def _broken_worlds() -> list[tuple[str, dict]]:
    cases: list[tuple[str, dict]] = []

    def broken(label, change):
        data = base(1)
        change(data)
        cases.append((label, data))

    broken("world not an object", lambda d: d.update(world=[]))
    broken("generator other", lambda d: d["world"].update(generator="watabou"))
    broken("generator missing", lambda d: d["world"].pop("generator"))
    broken("version empty", lambda d: d["world"].update(version=""))
    broken("version number", lambda d: d["world"].update(version=1))
    broken("port missing", lambda d: d["world"].pop("port"))
    broken("port string", lambda d: d["world"].update(port="yes"))
    broken("capitalOfState missing", lambda d: d["world"].pop("capitalOfState"))
    broken("coast number", lambda d: d["world"].update(coast=1))
    broken("island null", lambda d: d["world"].update(island=None))
    broken("extra field", lambda d: d["world"].update(mood="grim"))
    broken("group empty", lambda d: d["world"].update(group=""))
    broken("group too long", lambda d: d["world"].update(group="x" * 121))
    broken("group control", lambda d: d["world"].update(group="a\u0007b"))
    broken("group newline", lambda d: d["world"].update(group="a\nb"))
    broken("group trailing newline", lambda d: d["world"].update(group="ab\n"))
    broken("group tab", lambda d: d["world"].update(group="a\tb"))
    broken("group delete", lambda d: d["world"].update(group="a\x7fb"))
    broken("state without name", lambda d: d["world"]["state"].pop("name"))
    broken("state extra", lambda d: d["world"]["state"].update(capital=1))
    broken("state form number", lambda d: d["world"]["state"].update(form=3))
    broken("state name long", lambda d: d["world"]["state"].update(name="n" * 121))
    broken("province without name", lambda d: d["world"]["province"].pop("name"))
    broken("culture without name", lambda d: d["world"].update(culture={}))
    broken("culture extra", lambda d: d["world"]["culture"].update(base="serpents"))
    broken("religion without name", lambda d: d["world"]["religion"].pop("name"))
    broken("religion deity empty", lambda d: d["world"]["religion"].update(deity=""))
    broken("biome empty", lambda d: d["world"].update(biome=""))
    broken("height float", lambda d: d["world"].update(height=21.5))
    broken("height negative", lambda d: d["world"].update(height=-1))
    broken("height over", lambda d: d["world"].update(height=101))
    broken("height bool", lambda d: d["world"].update(height=True))
    broken("height string", lambda d: d["world"].update(height="21"))
    broken("neighbours not a list", lambda d: d["world"].update(neighbours={}))
    broken("relation unknown", lambda d: d["world"]["neighbours"][0].update(relation="Love"))
    broken("relation lower", lambda d: d["world"]["neighbours"][0].update(relation="enemy"))
    broken("neighbour without name", lambda d: d["world"]["neighbours"][0].pop("name"))
    broken("neighbour extra", lambda d: d["world"]["neighbours"][0].update(id=2))
    broken(
        "thirteen neighbours",
        lambda d: d["world"].update(
            neighbours=[{"name": f"S{i}", "relation": "Ally"} for i in range(13)]
        ),
    )
    broken("mapless false", lambda d: d.update(mapless=False))
    broken("mapless one", lambda d: d.update(mapless=1))
    broken("mapless string", lambda d: d.update(mapless="true"))

    def near(**changes):
        entry = {"id": 16, "name": "Zassen", "direction": "NW", "distance": 110.2, "unit": "km"}
        entry.update(changes)
        entry = {k: v for k, v in entry.items() if v is not None}
        return lambda d: d["world"].update(nearby=[entry])

    broken("id zero", lambda d: d["world"].update(id=0))
    broken("id float", lambda d: d["world"].update(id=1.5))
    broken("id bool", lambda d: d["world"].update(id=True))
    broken("nearby not a list", lambda d: d["world"].update(nearby={}))
    broken(
        "six nearby",
        lambda d: d["world"].update(
            nearby=[{"id": i, "name": f"T{i}", "direction": "N"} for i in range(2, 8)]
        ),
    )
    broken("nearby direction", near(direction="NNW"))
    broken("nearby direction lower", near(direction="nw"))
    broken("nearby by", near(by="air"))
    broken("nearby distance without unit", near(unit=None))
    broken("nearby unit without distance", near(distance=None))
    broken("nearby distance zero", near(distance=0))
    broken("nearby distance negative", near(distance=-3))
    broken("nearby distance string", near(distance="far"))
    broken("nearby distance bool", near(distance=True))
    broken("nearby id zero", near(id=0))
    broken("nearby without name", near(name=None))
    broken("nearby control character", near(name="Za\x07ssen"))
    broken("nearby name long", near(name="x" * 200))
    broken("nearby extra", near(travelDays=3))
    broken("nearby entry not an object", lambda d: d["world"].update(nearby=["Zassen"]))

    def economy(key, change):
        def apply(d):
            d["world"][key] = copy.deepcopy(ECONOMY[key])
            change(d["world"][key])

        return apply

    broken("goods not a list", lambda d: d["world"].update(goods={}))
    broken("nine goods", economy("goods", lambda g: g.extend(g[:1] * 8)))
    broken("good without tags", economy("goods", lambda g: g[0].pop("tags")))
    broken("good amount negative", economy("goods", lambda g: g[0].update(amount=-1)))
    broken("good name control", economy("goods", lambda g: g[0].update(name="a\x07b")))
    broken("market extra", economy("market", lambda m: m.update(id=1)))
    broken("market centre id zero", economy("market", lambda m: m["center"].update(id=0)))
    broken("market isCenter number", economy("market", lambda m: m.update(isCenter=1)))
    broken("six dear", economy("market", lambda m: m.update(dear=["a"] * 6)))
    broken("trade without imports", economy("trade", lambda t: t.pop("imports")))
    broken("export without to", economy("trade", lambda t: t["exports"][0].pop("to")))
    broken("seven imports", economy("trade", lambda t: t.update(imports=t["imports"] * 7)))
    return cases


@pytest.mark.parametrize("burg", BURGS)
def test_the_profiles_of_the_fixture_world_pass_the_schema_and_python(burg):
    data = base(burg)
    assert data["mapless"] is True
    assert _schema_accepts(data)
    assert _python_accepts(data)


@pytest.mark.parametrize(("label", "data"), _broken_worlds(), ids=[c[0] for c in _broken_worlds()])
def test_a_broken_world_gets_the_same_verdict_from_the_schema_and_python(label, data):
    assert not _schema_accepts(data), f"the schema accepts {label}"
    assert not _python_accepts(data), f"python accepts {label}"


def test_edge_worlds_get_the_same_verdict():
    minimal = {"generator": "azgaar", "version": "1.162.0", "port": False, "capitalOfState": False}
    for change in (
        lambda d: d["world"].update(neighbours=[]),
        lambda d: d["world"].pop("neighbours"),
        lambda d: d["world"].update(group="x" * 120),
        lambda d: d["world"].update(height=0),
        lambda d: d["world"].update(height=100.0),
        lambda d: d["world"].update(group="<b>é & \"x\" 'y'</b>"),
        lambda d: d.update(world=minimal),
        lambda d: d.pop("mapless"),
        lambda d: d.pop("world"),
    ):
        data = base(1)
        change(data)
        assert _schema_accepts(data) is True
        assert _python_accepts(data) is True


def test_a_profile_without_world_or_mapless_has_none():
    profile = parse_city_profile(without_world(1))
    assert profile.world is None
    assert profile.mapless is False


def test_errors_name_the_field():
    data = base(1)
    data["world"]["state"]["form"] = ""
    with pytest.raises(ProfileError, match=r"world\.state\.form"):
        parse_city_profile(data)
    data = base(1)
    data["world"]["neighbours"][0]["relation"] = "Love"
    with pytest.raises(ProfileError, match=r"world\.neighbours\[0\]\.relation"):
        parse_city_profile(data)
    with pytest.raises(WorldError, match="at most"):
        parse_world({**base(1)["world"], "neighbours": [{"name": "a", "relation": "Ally"}] * 13})


# -- table 1: the group gives the type -------------------------------------------------------------


@pytest.mark.parametrize(
    ("group", "kind"),
    [
        ("capital", T.CAPITAL),
        ("city", T.CITY),
        ("town", T.VILLA),
        ("village", T.VILLAGE),
        ("hamlet", T.VILLAGE),
        ("fort", T.FORTIFICATION),
        ("trading_post", T.TRADING_POST),
        ("caravanserai", T.TRADING_POST),
        ("monastery", T.VILLA),
    ],
)
def test_the_group_gives_the_settlement_type(group, kind):
    assert TYPE_BY_GROUP[group] is kind
    assert generate(with_world(1, group=group)).settlement_type is kind


def test_the_monastery_is_a_religious_villa():
    s = generate(with_world(1, group="monastery"))
    assert s.settlement_type is T.VILLA
    assert s.specialty.label == "Religious"
    assert "specialty" in s.world_set
    assert FOCUS_BY_GROUP["monastery"].label == "Religious"
    assert "specialty" not in generate(with_world(1, group="town")).world_set


def test_a_group_the_user_made_goes_by_population():
    assert world_settlement_type(w(group="my group")) is None
    assert generate(with_world(1, group="Harbour Town")).settlement_type is T.VILLA  # 3,903 people
    small = with_world(1, group="Harbour Town")
    small["population"] = 500
    assert generate(small).settlement_type is T.VILLAGE


def test_the_group_is_read_without_case_or_spaces():
    assert group_key("Trading Post") == "trading_post"
    assert group_key(" CAPITAL ") == "capital"
    assert world_settlement_type(w(group="Trading Post")) is T.TRADING_POST
    assert world_settlement_type(None) is None
    assert world_settlement_type(w(group=None)) is None


def test_an_explicit_type_beats_the_group():
    s = generate(with_world(1, group="city"), settlement_type=T.VILLAGE)
    assert s.settlement_type is T.VILLAGE


# -- table 2: the form of the state gives the government ---------------------------------------------


def state(form, form_name=None):
    data = {"name": "Aland", "fullName": "Aland", "form": form}
    if form_name is not None:
        data["formName"] = form_name
    return w(state=data)


@pytest.mark.parametrize(
    ("form", "form_name", "kind", "expected"),
    [
        ("Monarchy", "Kingdom", T.CITY, "Monarchy"),
        ("Monarchy", "Empire", T.CITY, "Monarchy"),
        ("Monarchy", "Empire", T.CAPITAL, "Empire"),
        ("Monarchy", "EMPIRE", T.CAPITAL, "Empire"),
        ("Republic", "Republic", T.CITY, "Republic"),
        ("Republic", "Oligarchy", T.CITY, "Oligarchy"),
        ("Republic", "Trade Company", T.CITY, "Oligarchy"),
        ("Republic", "Republic", T.CAPITAL, "Representative Democracy"),
        ("Republic", "Oligarchy", T.CAPITAL, "Council of Houses"),
        ("Republic", "Trade Company", T.CAPITAL, "Council of Houses"),
        ("Union", "Union", T.CITY, "Mixed"),
        ("Union", "Free Cities", T.CAPITAL, "Council of Houses"),
        ("Theocracy", "Theocracy", T.CITY, "Theocracy"),
        ("Theocracy", "Theocracy", T.CAPITAL, "Theocracy"),
        ("Anarchy", "Free Territory", T.CITY, "Cooperative"),
        ("Anarchy", "Free Territory", T.CAPITAL, "Cooperative"),
        ("Anarchy", "Free Territory", T.VILLA, "Cooperative"),
        ("Anarchy", "Free Territory", T.VILLAGE, "Cooperative"),
        ("Anarchy", "Free Territory", T.TRADING_POST, "Anarcho-syndicalist commune"),
    ],
)
def test_the_form_gives_the_government(form, form_name, kind, expected):
    entry = world_government(kind, state(form, form_name), 7)
    assert entry is not None
    assert entry.label == expected


@pytest.mark.parametrize(
    ("form", "kind"),
    [
        ("Monarchy", T.VILLA),
        ("Monarchy", T.VILLAGE),
        ("Monarchy", T.TRADING_POST),
        ("Monarchy", T.FORTIFICATION),
        ("Republic", T.VILLAGE),
        ("Union", T.VILLA),
        ("Theocracy", T.TRADING_POST),
        ("Anarchy", T.FORTIFICATION),
        ("Federation", T.CITY),  # a form Azgaar does not have: the dice stay
    ],
)
def test_the_others_keep_their_own_leadership(form, kind):
    assert world_government(kind, state(form, "Whatever"), 7) is None


def test_neutral_lands_and_a_missing_form_keep_the_dice():
    assert world_government(T.CITY, w(state=None), 7) is None
    assert world_government(T.CITY, w(state={"name": "Aland"}), 7) is None


def test_the_capital_of_a_monarchy_rolls_between_two_on_its_own_stream():
    kingdom = state("Monarchy", "Kingdom")
    seen = {world_government(T.CAPITAL, kingdom, seed).label for seed in range(40)}  # type: ignore[union-attr]
    assert seen == set(MONARCHY_CAPITAL_DICE)
    assert world_government(T.CAPITAL, kingdom, 5) == world_government(T.CAPITAL, kingdom, 5)


def test_the_government_roll_moves_nothing_else():
    """Same seed, a monarchy or a theocracy for the same capital: only the government changes."""
    kingdom = with_world(1, state={"name": "A", "form": "Monarchy", "formName": "Kingdom"})
    theocracy = with_world(1, state={"name": "A", "form": "Theocracy", "formName": "Theocracy"})
    a, b = generate(kingdom), generate(theocracy)
    assert a.leadership.label in MONARCHY_CAPITAL_DICE
    assert b.leadership.label == "Theocracy"
    for field in ("specialty", "age", "size", "demographics", "wealth", "shops", "worship_places"):
        assert getattr(a, field) == getattr(b, field)


def test_cooperative_is_in_no_dice_table():
    labels = set()
    for name in dir(dice_tables):
        if name.endswith(("LEADERSHIP", "GOVERNMENT", "COMMANDER_TYPE")):
            for _, row in getattr(dice_tables, name):
                labels.add(row.label)
    assert COOPERATIVE.label not in labels
    for seed in range(60):
        for kind in (T.CITY, T.CAPITAL, T.VILLA, T.VILLAGE):
            s = EnclaveGenerator().generate_settlement(settlement_type=kind, seed=seed)
            assert s.leadership.label != "Cooperative"


def test_the_government_tables_name_entries_of_the_dice_tables():
    city = {e.label for _, e in dice_tables.CITY_GOVERNMENT}
    capital = {e.label for _, e in dice_tables.CAPITAL_GOVERNMENT}
    for form, (city_label, capital_label) in GOVERNMENT.items():
        assert city_label in city, form
        assert capital_label in capital or capital_label == "dice", form
    assert set(MONARCHY_CAPITAL_DICE) <= capital
    assert {"Oligarchy", "Mixed"} <= city
    assert {"Empire", "Council of Houses", "Representative Democracy"} <= capital


def test_a_cooperative_is_ruled_by_stewards_and_has_a_spanish_name():
    data = with_world(2, state={"name": "Free", "form": "Anarchy", "formName": "Free Territory"})
    s = generate(data)
    assert s.leadership.label == "Cooperative"
    assert "leadership" in s.world_set
    assert "Cooperativa" in settlement_full(s, Language.ES)
    assert "Cooperative" in settlement_full(s, Language.EN)
    assert any(p.role == "councillor" for p in s.society.people)
    assert "steward of the cooperative" in " ".join(p.profession.en for p in s.society.people)


@pytest.mark.parametrize("group", ["village", "town", "hamlet"])
def test_anarchy_gives_small_places_a_cooperative_too(group):
    s = generate(with_world(20, group=group, state={"name": "Free", "form": "Anarchy"}))
    assert s.leadership.label == "Cooperative"
    assert "leadership" in s.world_set


def test_a_trading_post_of_an_anarchy_keeps_its_own_commune():
    s = generate(with_world(20, group="trading_post", state={"name": "Free", "form": "Anarchy"}))
    assert s.settlement_type is T.TRADING_POST
    assert s.leadership.label == "Anarcho-syndicalist commune"


# -- table 3: the location ---------------------------------------------------------------------------


def land(**changes):
    nothing = {"biome": None, "height": None, "coast": None, "river": None, "island": None}
    return w(**{"port": False, **nothing, **changes})


LOCATIONS = [
    # water first, then the river, then the height, then the biome
    (T.VILLAGE, {"port": True}, "Coast"),
    (T.VILLAGE, {"coast": True, "river": True, "height": 90}, "Coast"),
    (T.VILLAGE, {"river": True, "height": 90, "biome": "Grassland"}, "River"),
    (T.VILLAGE, {"height": 60, "biome": "Grassland"}, "Mountains"),
    (T.VILLAGE, {"height": 59, "biome": "Grassland"}, "Plains"),
    (T.VILLAGE, {"biome": "Hot desert"}, "Desert"),
    (T.VILLAGE, {"biome": "Cold desert"}, "Desert"),
    (T.VILLAGE, {"biome": "Savanna"}, "Plains"),
    (T.VILLAGE, {"biome": "Grassland"}, "Plains"),
    (T.VILLAGE, {"biome": "Tropical seasonal forest"}, "Forest"),
    (T.VILLAGE, {"biome": "Temperate deciduous forest"}, "Forest"),
    (T.VILLAGE, {"biome": "Tropical rainforest"}, "Forest"),
    (T.VILLAGE, {"biome": "Temperate rainforest"}, "Forest"),
    (T.VILLAGE, {"biome": "Taiga"}, "Forest"),
    (T.VILLAGE, {"biome": "Tundra"}, "Tundra"),
    (T.VILLAGE, {"biome": "Glacier"}, "Tundra"),
    (T.VILLAGE, {"biome": "Wetland"}, "Swamp"),
    (T.VILLA, {"biome": "Wetland"}, "Swamp"),
    (T.TRADING_POST, {"biome": "Cold desert"}, "Desert"),
    # a city has no desert, tundra or swamp
    (T.CITY, {"biome": "Hot desert"}, "Plains"),
    (T.CITY, {"biome": "Glacier"}, "Plains"),
    (T.CITY, {"biome": "Tundra"}, "Plains"),
    (T.CITY, {"biome": "Wetland"}, "Valley"),
    (T.CITY, {"biome": "Taiga"}, "Forest"),
    (T.CITY, {"coast": True}, "Coast"),
    (T.CITY, {"river": True}, "River"),
    (T.CITY, {"height": 75}, "Mountains"),
    # the capital
    (T.CAPITAL, {"port": True}, "Coastal Harbor"),
    (T.CAPITAL, {"coast": True}, "Coastal Harbor"),
    (T.CAPITAL, {"river": True, "island": True}, "River Crossing"),
    (T.CAPITAL, {"island": True, "height": 80}, "Island"),
    (T.CAPITAL, {"height": 60}, "Mountain Pass"),
    (T.CAPITAL, {"biome": "Grassland"}, "Great Plains"),
    (T.CAPITAL, {"biome": "Savanna"}, "Great Plains"),
    (T.CAPITAL, {"biome": "Taiga"}, "Central Valley"),
    (T.CAPITAL, {"biome": "Hot desert"}, "Central Valley"),
    (T.CAPITAL, {"height": 30}, "Central Valley"),
    # the fortification
    (T.FORTIFICATION, {"port": True}, "Coastal Defense"),
    (T.FORTIFICATION, {"river": True, "biome": "Hot desert"}, "River Crossing"),
    (T.FORTIFICATION, {"biome": "Hot desert"}, "Desert Stronghold"),
    (T.FORTIFICATION, {"biome": "Cold desert", "height": 80}, "Desert Stronghold"),
    (T.FORTIFICATION, {"biome": "Taiga"}, "Forest Outpost"),
    (T.FORTIFICATION, {"height": 60, "biome": "Grassland"}, "Mountain Pass"),
    (T.FORTIFICATION, {"island": True, "biome": "Grassland"}, "Island Fortress"),
    (T.FORTIFICATION, {"biome": "Grassland"}, "Plains Fort"),
    (T.FORTIFICATION, {"height": 30}, "Plains Fort"),
]


@pytest.mark.parametrize(("kind", "changes", "expected"), LOCATIONS)
def test_the_location_rows(kind, changes, expected):
    assert world_location(kind, land(**changes)) == expected


def test_a_world_that_says_nothing_of_the_land_keeps_the_rolled_location():
    for kind in T:
        assert world_location(kind, land()) is None
    assert world_location(T.VILLAGE, land(biome="Marine")) is None
    assert world_location(T.VILLAGE, land(biome="Made up")) is None
    assert world_location(T.VILLAGE, land(port=True)) == "Coast"  # a port is a fact


def test_every_location_the_tables_give_is_an_entry_of_the_dice_table():
    location_tables = {
        T.TRADING_POST: dice_tables.TRADING_POST_LOCATION,
        T.VILLAGE: dice_tables.VILLAGE_LOCATION,
        T.VILLA: dice_tables.VILLA_LOCATION,
        T.CITY: dice_tables.CITY_LOCATION,
        T.CAPITAL: dice_tables.CAPITAL_LOCATION,
        T.FORTIFICATION: dice_tables.FORTIFICATION_LOCATION,
    }
    biomes = [*TERRAIN_BY_BIOME, "Marine"]
    for kind, table in location_tables.items():
        labels = {e.label for _, e in table}
        for biome in biomes:
            for extra in ({}, {"port": True}, {"river": True}, {"height": 80}, {"island": True}):
                found = world_location(kind, land(biome=biome, **extra))
                assert found is None or found in labels, (kind, biome, extra, found)


def test_the_location_is_applied_and_listed_as_set_by_the_world():
    s = generate(with_world(1, coast=True, biome="Taiga"))
    assert s.location.label == "Coastal Harbor"
    assert "location" in s.world_set
    fort = with_world(94, biome="Hot desert", coast=False, river=False, port=False, height=30)
    s = generate(fort)
    assert s.settlement_type is T.FORTIFICATION
    assert s.location.label == "Desert Stronghold"


# -- table 3: the production of a village --------------------------------------------------------------


@pytest.mark.parametrize(
    ("changes", "location", "expected"),
    [
        ({"port": True}, "Coast", "Fishing"),
        ({"coast": True, "biome": "Taiga"}, "Coast", "Fishing"),
        ({"height": 70}, "Mountains", "Mining"),
        ({"biome": "Taiga"}, "Forest", "Forestry"),
        ({"biome": "Temperate rainforest"}, "Forest", "Forestry"),
        ({"biome": "Grassland"}, "Plains", "Agriculture"),
        ({"biome": "Savanna"}, "Plains", "Livestock"),
        ({"biome": "Hot desert"}, "Desert", None),
        ({"biome": "Tundra"}, "Tundra", None),
        ({"river": True, "height": 80, "biome": "Grassland"}, "River", "Agriculture"),
        ({}, "Plains", None),
    ],
)
def test_the_production_of_a_village(changes, location, expected):
    assert world_production(land(**changes), location) == expected


def _village(**changes) -> dict:
    flags = {"coast": False, "port": False, "river": False, "height": 30}
    return with_world(20, group="village", **{**flags, **changes})


def test_a_village_takes_its_production_from_the_land_and_keeps_the_rest():
    s = generate(_village(biome="Taiga"))
    assert s.specialty.label == "Forestry"
    assert "specialty" in s.world_set
    assert "specialty" not in generate(_village(biome="Hot desert")).world_set
    assert PRODUCTION_BY_BIOME["Taiga"] == "Forestry"


def test_the_production_goes_with_the_location_under_the_coherence_rules():
    s = generate(_village(river=True, biome="Taiga", height=90), coherent=True)
    assert s.location.label == "River"
    assert violations(s) == []
    s = generate(_village(biome="Taiga", height=90), coherent=True)
    assert s.location.label == "Mountains"
    assert s.specialty.label == "Mining"
    assert violations(s) == []


# -- coherence never moves what the world set ----------------------------------------------------------


def test_coherence_leaves_the_fields_of_the_world_alone():
    for burg in BURGS:
        plain = generate(base(burg))
        coherent = generate(base(burg), coherent=True)
        for field in plain.world_set:
            assert getattr(plain, field) == getattr(coherent, field), (burg, field)
        assert violations(coherent) == []


def test_a_theocracy_of_the_world_stays_even_if_coherence_would_move_it():
    theocracy = with_world(1, state={"name": "A", "form": "Theocracy", "formName": "Theocracy"})
    s = generate(theocracy, coherent=True)
    assert s.leadership.label == "Theocracy"
    s.worship_places = []
    assert violations(s) == []  # the rule is not held against what the world fixed


# -- tables 4 and 5: the religion and the culture ----------------------------------------------------------


def test_the_faith_is_in_the_places_of_worship_and_the_religious_order():
    saw_order = False
    for seed in range(1, 60):
        data = base(1)
        data["seed"] = seed
        s = generate(data)
        for place in (p for p in s.notable_places if p.group == "worship"):
            assert "Lal'raz Faith" in place.story.en
            assert "Kassesh, The White Transcendent" in place.story.en
            assert "Lal'raz Faith" in place.story.es
        if any(f.kind == "temple" for f in s.society.factions if f.public):
            assert "a religious order of Lal'raz Faith" in settlement_full(s, Language.EN)
            assert "una orden religiosa de Lal'raz Faith" in settlement_full(s, Language.ES)
            saw_order = True
    assert saw_order


@pytest.mark.usefixtures("first_wording")
def test_without_a_religion_the_places_say_nothing_of_a_faith():
    s = generate(with_world(1, religion=None))
    assert all("Faith" not in p.story.en for p in s.notable_places)
    s = generate(with_world(1, religion={"name": "Quiet Path"}))
    for place in (p for p in s.notable_places if p.group == "worship"):
        assert place.story.en.endswith("Its keepers follow Quiet Path.")
        assert place.story.es.endswith("Sus guardianes siguen Quiet Path.")


def test_the_culture_is_in_the_paragraph_and_our_names_for_people_stay():
    a = generate(with_world(1, culture=None))
    b = generate(base(1))
    assert "Aj'Snaga" in b.lore.en
    assert [p.name for p in a.society.people] == [p.name for p in b.society.people]


# -- the lore, the report and the renderers ------------------------------------------------------------------


@pytest.mark.usefixtures("first_wording")
def test_the_paragraph_tells_the_world_in_both_languages():
    s = generate(base(1))
    en, es = s.lore.en, s.lore.es
    assert "Lal'raz is the capital of the Shas'nek Theocracy." in en
    assert "It lies in Lal'raz Parish" in en
    assert "the country around it is temperate deciduous forest" in en
    assert "Its people are of the Aj'Snaga culture" in en
    assert "the faith here is Lal'raz Faith, which honours Kassesh, The White Transcendent." in en
    assert "Shas'nek is wary of Blesia." in en
    assert "Lal'raz es la capital del estado de Shas'nek Theocracy." in es
    assert "Se halla en Lal'raz Parish" in es
    assert "el paisaje de alrededor es de bosque caducifolio templado" in es
    assert "Su gente pertenece a la cultura Aj'Snaga" in es
    assert "la fe de aquí es Lal'raz Faith, que venera a Kassesh, The White Transcendent." in es
    assert "Shas'nek desconfía de Blesia." in es


@pytest.mark.usefixtures("first_wording")
def test_the_neighbours_are_told_by_relation():
    neighbours = [
        {"name": "Ana", "relation": "Ally"},
        {"name": "Bo", "relation": "Friendly"},
        {"name": "Cy", "relation": "Neutral"},
        {"name": "Di", "relation": "Unknown"},
        {"name": "Ed", "relation": "Rival"},
        {"name": "Fe", "relation": "Enemy"},
        {"name": "Gus", "relation": "Vassal"},
        {"name": "Hal", "relation": "Suzerain"},
    ]
    s = generate(with_world(2, neighbours=neighbours))
    assert (
        "is allied with Ana, on friendly terms with Bo, a rival of Ed, at war with Fe, "
        "a vassal of Gus and suzerain over Hal." in s.lore.en
    )
    assert (
        "mantiene una alianza con Ana, tiene buenas relaciones con Bo, es rival de Ed, "
        "está en guerra con Fe, rinde vasallaje a Gus y ejerce el señorío sobre Hal." in s.lore.es
    )
    assert "Cy" not in s.lore.en.split("RUMOURS")[0]  # neutral states are only in the report
    assert "Cy (neutral)" in settlement_full(s, Language.EN)


def test_the_world_section_of_the_full_report():
    s = generate(base(1))
    en = settlement_full(s, Language.EN)
    assert "\nWORLD\n" in en
    for line in (
        "State: Shas'nek Theocracy",
        "Form of government: theocracy",
        "Province: Lal'raz Parish",
        "Culture: Aj'Snaga",
        "Religion: Lal'raz Faith (Organized, Syncretism)",
        "Deity: Kassesh, The White Transcendent",
        "Biome: temperate deciduous forest",
        "Neighbours: Blesia (suspicion)",
    ):
        assert line in en
    es = settlement_full(s, Language.ES)
    assert "\nMUNDO\n" in es
    for line in (
        "Estado: Shas'nek Theocracy",
        "Forma de gobierno: teocracia",
        "Provincia: Lal'raz Parish",
        "Cultura: Aj'Snaga",
        "Religión: Lal'raz Faith (organizada, sincretismo)",
        "Deidad: Kassesh, The White Transcendent",
        "Bioma: bosque caducifolio templado",
        "Vecinos: Blesia (recelo)",
    ):
        assert line in es


def test_the_players_copy_has_the_world_too():
    players = settlement_full(generate(base(1)), Language.EN, players=True)
    assert "\nWORLD\n" in players
    assert "State: Shas'nek Theocracy" in players


@pytest.mark.usefixtures("first_wording")
def test_a_part_the_world_lacks_is_left_out():
    bare = with_world(
        1, state=None, province=None, culture=None, religion=None, biome=None, height=None
    )
    bare["world"]["neighbours"] = []
    s = generate(bare)
    full = settlement_full(s, Language.EN)
    assert "\nWORLD\n" in full  # the group is still there
    for label in (
        "State:",
        "Province:",
        "Culture:",
        "Religion:",
        "Biome:",
        "Neighbours:",
        "Height:",
    ):
        assert label not in full
    assert f"{s.name} belongs to" not in s.lore.en  # the sentence of the state
    data = base(1)
    data["world"] = {"generator": "azgaar", "version": "1", "port": False, "capitalOfState": False}
    assert "\nWORLD\n" not in settlement_full(generate(data), Language.EN)


def test_the_json_has_the_world_and_nothing_empty():
    data = settlement_to_dict(generate(base(1)))
    world = data["world"]
    assert world["state"]["full_name"] == "Shas'nek Theocracy"
    assert world["religion"]["deity"] == "Kassesh, The White Transcendent"
    assert world["neighbours"] == [{"name": "Blesia", "relation": "Suspicion"}]
    assert "world_set" not in data
    assert data["map"]["mapless"] is True

    def has_none(value):
        if isinstance(value, dict):
            return any(v is None or has_none(v) for v in value.values())
        if isinstance(value, list):
            return any(has_none(v) for v in value)
        return False

    assert not has_none(world)
    json.dumps(data)


def test_a_profile_without_world_has_no_new_keys_in_the_json():
    out = settlement_to_dict(generate(without_world(1)))
    assert "world" not in out
    assert "world_set" not in out
    assert "mapless" not in out["map"]


def test_the_names_are_escaped_in_html_and_never_translated():
    hostile = '<script>alert("x")</script> & Co'
    data = with_world(
        1,
        state={"name": hostile, "fullName": hostile, "form": "Monarchy", "formName": hostile},
        province={"name": hostile},
        culture={"name": hostile},
        religion={"name": hostile, "deity": hostile},
        neighbours=[{"name": hostile, "relation": "Enemy"}],
    )
    s = generate(data)
    html = settlements_html([s])
    assert "<script>alert" not in html
    assert "&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt; &amp; Co" in html
    assert r'\<script\>alert("x")\</script\> \& Co' in settlement_markdown(
        s
    )  # escaped as every name
    assert hostile in s.lore.es


def test_the_html_and_markdown_have_the_world_section():
    s = generate(base(1))
    assert "WORLD" in settlements_html([s])
    assert "Kassesh, The White Transcendent" in settlements_html([s])
    assert "Kassesh, The White Transcendent" in settlement_markdown(s)


# -- the rumours about the neighbours ------------------------------------------------------------------------


def _hook_keys(data, seeds=range(1, 61)):
    keys: Counter = Counter()
    for seed in seeds:
        d = copy.deepcopy(data)
        d["seed"] = seed
        for hook in generate(d).hooks:
            keys[hook.key] += 1
    return keys


@pytest.mark.parametrize(
    ("relation", "key"),
    [
        ("Ally", "world_friendship"),
        ("Friendly", "world_friendship"),
        ("Suspicion", "world_tension"),
        ("Rival", "world_tension"),
        ("Enemy", "world_conflict"),
        ("Vassal", "world_tribute_owed"),
        ("Suzerain", "world_tribute_due"),
    ],
)
@pytest.mark.usefixtures("first_wording")
def test_a_relation_gives_its_hook_and_the_hook_names_the_neighbour(relation, key):
    assert key == "world_" + HOOK_BY_RELATION[relation]
    data = with_world(2, neighbours=[{"name": "Zorbia", "relation": relation}])
    found = 0
    for seed in range(1, 80):
        d = copy.deepcopy(data)
        d["seed"] = seed
        for hook in generate(d).hooks:
            if hook.key.startswith(key):  # the pact is a friendship too
                found += 1
                for text in (hook.rumour.en, hook.rumour.es):
                    assert "Zorbia" in text
                for text in (hook.truth.en, hook.truth.es):
                    assert "{" not in text
    assert found > 0


def test_neutral_and_unknown_neighbours_give_no_hook():
    neighbours = [{"name": "A", "relation": "Neutral"}, {"name": "B", "relation": "Unknown"}]
    keys = _hook_keys(with_world(2, neighbours=neighbours), range(1, 30))
    assert not [k for k in keys if k.startswith("world_")]


def test_without_a_world_there_are_no_diplomacy_hooks():
    keys = _hook_keys(without_world(2), range(1, 30))
    assert not [k for k in keys if k.startswith("world_")]


def test_a_hook_names_the_neighbour_of_its_relation_and_no_other():
    neighbours = [{"name": "Orsk", "relation": "Enemy"}, {"name": "Pell", "relation": "Ally"}]
    data = with_world(2, neighbours=neighbours)
    for seed in range(1, 40):
        d = copy.deepcopy(data)
        d["seed"] = seed
        for hook in generate(d).hooks:
            if hook.key == "world_conflict":
                assert "Orsk" in hook.rumour.en
                assert "Pell" not in hook.rumour.en
            if hook.key == "world_friendship":
                assert "Pell" in hook.rumour.en
                assert "Orsk" not in hook.rumour.en


# -- a map-less burg --------------------------------------------------------------------------------------------


def test_a_mapless_burg_keeps_the_places_the_dice_gave():
    """No counts are facts: the inns, taverns, markets and worship places stay as rolled."""
    s = generate(base(1))
    assert s.map is not None
    assert s.map.mapless
    assert s.worship_places
    assert any(x in s.shops + s.services for x in ("Inn", "Grand Inns", "Tavern"))


def test_a_mapless_burg_says_there_is_no_city_map_and_denies_nothing_it_cannot_know():
    s = generate(base(1))
    full = settlement_full(s, Language.EN)
    assert "City map: none: the buildings are not known" in full
    for absent in ("Taverns:", "Inns:", "Markets:", "Guardhouses:"):
        assert absent not in full
    assert "Walls: yes" in full
    assert "Open water: yes" in full
    assert "No map of its streets and buildings exists" in s.lore.en
    es = settlement_full(s, Language.ES)
    assert "Mapa de la ciudad: ninguno: no se conocen los edificios" in es
    assert "No existe un mapa de sus calles y edificios" in s.lore.es
    assert "market" not in denied(s)
    assert "walls" not in denied(s)  # the sheet says it has walls
    assert not lacks(s, "noble_estate")


def test_the_facts_of_the_sheet_still_hold():
    no_walls = base(2)
    no_walls["features"]["walls"] = False
    s = generate(no_walls)
    assert {"walls", "gates"} <= denied(s)
    assert "Walls: no" in settlement_full(s, Language.EN)
    temple = base(2)
    temple["buildings"] = {"temple": 1}
    assert "Temples: 1" in settlement_full(generate(temple), Language.EN)


def test_a_profile_with_a_map_and_a_world_has_both():
    """A burg whose watabou map was fetched: the map counts are facts, the world is on top."""
    data = json.loads((ROOT / "data" / "city_profiles" / "underhill.json").read_text("utf-8"))
    data["world"] = copy.deepcopy(base(2)["world"])
    data["world"]["group"] = "city"
    s = generate(data)
    assert s.settlement_type is T.CITY
    assert s.map is not None
    assert not s.map.mapless
    assert [d.name for d in s.districts] == [d["name"] for d in data["districts"]]
    full = settlement_full(s, Language.EN)
    assert "\nWORLD\n" in full
    assert "\nMAP\n" in full
    assert "City map:" not in full


# -- determinism ---------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("burg", BURGS)
def test_the_same_profile_gives_the_same_settlement(burg):
    a, b = generate(base(burg)), generate(base(burg))
    assert settlement_to_dict(a) == settlement_to_dict(b)
    assert settlement_full(a, Language.EN) == settlement_full(b, Language.EN)
    assert settlement_full(a, Language.ES) == settlement_full(b, Language.ES)


def test_the_world_changes_nothing_a_table_does_not_name():
    """Same seed and type with and without a world: the fields the world did not set are equal."""
    for burg in (1, 2, 20, 94):
        s = generate(base(burg))
        bare = EnclaveGenerator().generate_settlement(
            settlement_type=s.settlement_type, profile=parse_city_profile(without_world(burg))
        )
        for field in ("age", "size", "demographics", "wealth", "attitude", "crime_rate"):
            assert getattr(s, field) == getattr(bare, field), (burg, field)
        for field in ("location", "leadership", "specialty"):
            if field not in s.world_set:
                assert getattr(s, field) == getattr(bare, field), (burg, field)


# -- the goldens ---------------------------------------------------------------------------------------------------------


def _cases() -> dict[str, dict]:
    underhill = json.loads((ROOT / "data" / "city_profiles" / "underhill.json").read_text("utf-8"))
    underhill["world"] = copy.deepcopy(base(2)["world"])
    underhill["world"]["group"] = "city"
    anarchy_state = {
        "name": "Vrask",
        "fullName": "Free Territory of Vrask",
        "form": "Anarchy",
        "formName": "Free Territory",
    }
    return {
        "capital": base(1),
        "city": with_world(3, group="city"),
        "villa": base(69),
        "village": base(20),
        "fortification": base(94),
        "trading_post": with_world(30, group="trading_post"),
        "monastery": with_world(69, group="monastery"),
        "anarchy": with_world(2, state=anarchy_state),
        "map_and_world": underhill,
    }


@pytest.mark.parametrize("name", list(_cases()))
def test_world_goldens(name):
    system = EnclaveGenerator()
    s = system.generate_settlement(profile=parse_city_profile(_cases()[name]))
    outputs = {
        f"{name}.json": system.export_to_json(s),
        f"{name}.full.txt": settlement_full(s, Language.EN),
        f"{name}.full.es.txt": settlement_full(s, Language.ES),
    }
    for file, text in outputs.items():
        text = text.replace("\r\n", "\n")
        path = GOLDEN / file
        if os.environ.get("UPDATE_SNAPSHOTS") == "1":
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            continue
        assert path.exists(), f"{file} is missing; run with UPDATE_SNAPSHOTS=1"
        assert text == path.read_text(encoding="utf-8").replace("\r\n", "\n"), file


def test_the_goldens_cover_every_type_the_tables_can_make():
    kinds = {
        EnclaveGenerator().generate_settlement(profile=parse_city_profile(d)).settlement_type
        for d in _cases().values()
    }
    assert kinds == set(T)


def test_the_web_page_renders_a_profile_with_a_world():
    from fantasy_lore import web

    text = json.dumps(base(1))
    html = web.render(text, "html", "es")
    assert "MUNDO" in html
    assert "Kassesh, The White Transcendent" in html
    assert "WORLD" in web.render(text, "markdown", "en", True, True)
