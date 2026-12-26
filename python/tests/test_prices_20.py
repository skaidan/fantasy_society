"""Content version 20: prices and market days.

From version 20 every settlement has a price list, the money it counts in and the days its market is
held. The catalogue is ``price_items``, the money ``coins``, the choice ``prices``; the design and
the table of map variables are in ``docs/PRICES_AND_MARKETS.md``. Versions 1 to 19 give exactly what
they gave: no key in the JSON, no section in the text.
"""

import dataclasses
import json
import re
import statistics
from pathlib import Path

import pytest
from support import SYSTEM, check_golden, fresh, generate

from fantasy_lore import SettlementType, content
from fantasy_lore import coins as cn
from fantasy_lore import price_items as items
from fantasy_lore import prices as pr
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.content_labels import LABELS
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export_foundry import foundry_files
from fantasy_lore.export_obsidian import obsidian_files
from fantasy_lore.formatting import settlement_full, settlement_report
from fantasy_lore.i18n import Language
from fantasy_lore.models import Entry
from fantasy_lore.world_info import WorldError, WorldNearby, WorldState, parse_world

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content20"
SWEEP = [(t, seed) for t in T for seed in range(1, 31)]


def prices_of(s) -> dict[str, int]:
    return {p.key: p.copper for p in s.prices.items}


def price(s, key: str) -> int:
    return prices_of(s)[key]


def remade(s, **changes):
    """The same settlement with some of its fields changed, its prices made again."""
    s = fresh(s.settlement_type, s.seed)
    for key, value in changes.items():
        setattr(s, key, value)
    s.prices = pr.build_prices(s)
    return s


def town(**world):
    """A burg of the fixture world (Zassen) with some fields of its world block changed."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["world"].update(world)
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw))


def with_world(s, **changes):
    """``s`` with its world block changed (nothing else) and its prices made again."""
    s = fresh(s.settlement_type, s.seed) if s.world is None else s
    changes.setdefault("product", None)  # the output per person moves with the people: ask for it
    other = dataclasses.replace(s, world=dataclasses.replace(s.world, **changes))
    other.prices = pr.build_prices(other)
    return other


def bare(s):
    """A burg with no trade, land or places that make anything cheap or dear: only its map facts."""
    import copy

    other = copy.deepcopy(s)
    other.specialty, other.location = Entry("Mixed"), Entry("Valley")
    other.shops, other.services, other.notable_places = [], [], []
    other.world = dataclasses.replace(
        other.world, port=False, coast=False, river=False, island=False, biome=None
    )
    return other


@pytest.fixture(scope="module")
def zassen():
    return town()


# -- the version -----------------------------------------------------------------------------


def test_the_version_is_at_least_twenty_and_has_a_label():
    assert content.CONTENT_VERSION >= 20
    assert LABELS[20] == ("prices and market days", "precios y días de mercado")


@pytest.mark.parametrize("stype", list(T))
def test_content_nineteen_and_below_have_no_prices(stype):
    s = SYSTEM.generate_settlement(stype, seed=5, content=19)
    assert s.prices is None
    assert "prices" not in settlement_to_dict(s)
    for language in (EN, ES):
        assert pr.HEADING[language] not in settlement_full(s, language)


# -- the list ----------------------------------------------------------------------------------


def test_every_settlement_has_a_price_list_of_25_to_40_things_in_the_groups():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        count = len(s.prices.items)
        assert 25 <= count <= 40, (stype, seed, count)
        assert {p.group for p in s.prices.items} >= {
            "food",
            "lodging",
            "travel",
            "gear",
            "services",
        }
        keys = [p.key for p in s.prices.items]
        assert len(set(keys)) == len(keys)


def test_a_price_is_positive_and_the_same_for_the_same_seed():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        assert all(p.copper >= 1 for p in s.prices.items)
        again = SYSTEM.generate_settlement(stype, seed=seed)
        assert prices_of(again) == prices_of(s)
        assert again.prices.market == s.prices.market


def test_the_better_thing_always_costs_more_than_the_lesser_one():
    for stype, seed in SWEEP:
        p = prices_of(generate(stype, seed))
        for lower, higher in items.ORDER:
            assert p[lower] < p[higher], (stype, seed, lower, higher)
    assert ("meal", "good_meal") in items.ORDER
    assert ("bed", "room") in items.ORDER
    assert ("mule", "horse") in items.ORDER


def test_the_order_is_enforced_even_when_the_factors_would_break_it():
    s = fresh(T.VILLAGE, 3)
    place = pr.place_of(s)
    # a desert makes the lesser thing very dear and an inn makes the better one very cheap
    raw = {"meal": 30.0, "good_meal": 12.0}
    copper = {k: cn.nice(v) for k, v in raw.items()}
    pr._fix_order(copper)
    assert copper["meal"] < copper["good_meal"]
    assert place.level > 0


def test_the_boat_is_only_for_places_with_water():
    wet = [
        generate(t, n)
        for t, n in SWEEP
        if {"water", "coast", "river"} & pr.price_tags(generate(t, n))
    ]
    dry = [
        generate(t, n)
        for t, n in SWEEP
        if not {"water", "coast", "river", "port", "island"} & pr.price_tags(generate(t, n))
    ]
    assert wet and dry
    assert all("boat" in prices_of(s) for s in wet)
    assert all("boat" not in prices_of(s) for s in dry)


def test_the_local_things_come_from_what_the_place_lives_from():
    s = remade(generate(T.VILLAGE, 4), specialty=Entry("Mining"))
    assert "local_mine" in prices_of(s)
    assert 1 <= len([p for p in s.prices.items if p.group == "local"]) <= 2
    cheap = [p for p in s.prices.items if p.key == "local_mine"][0]
    assert cheap.mood == "cheap"
    assert "made here" in cheap.why.en or "se hace aquí" in cheap.why.es


# -- the direction of the factors ----------------------------------------------------------------


def test_a_herding_place_sells_horses_cheaper_than_the_median():
    base = [generate(T.VILLAGE, n) for n in range(1, 61)]
    median = statistics.median(price(s, "horse") for s in base)
    herd = remade(
        base[0],
        specialty=Entry("Livestock"),
        location=Entry("Plains"),
        services=[],
        notable_places=[],
    )
    assert price(herd, "horse") < median
    farm = remade(
        base[0],
        specialty=Entry("Agriculture"),
        location=Entry("Forest"),
        services=[],
        notable_places=[],
    )
    assert price(herd, "horse") < price(farm, "horse")
    assert [p for p in herd.prices.items if p.key == "horse"][0].mood == "cheap"


def test_a_place_with_stables_sells_horses_cheaper():
    s = fresh(T.VILLAGE, 2)
    plain = remade(
        s,
        services=[],
        shops=[],
        notable_places=[],
        specialty=Entry("Agriculture"),
        location=Entry("Forest"),
    )
    stable = remade(plain, services=["Stable"])
    assert price(stable, "horse") < price(plain, "horse")
    assert price(stable, "stabling") <= price(plain, "stabling")


def test_a_coastal_place_sells_fish_cheaper_and_a_desert_dearer():
    s = generate(T.VILLAGE, 6)
    coast = remade(s, location=Entry("Coast"), specialty=Entry("Agriculture"))
    inland = remade(s, location=Entry("Mountains"), specialty=Entry("Agriculture"))
    fishing = remade(s, location=Entry("Coast"), specialty=Entry("Fishing"))
    assert price(coast, "fish") < price(inland, "fish")
    assert price(fishing, "fish") <= price(coast, "fish")
    assert price(coast, "fish") < prices_of(remade(s, location=Entry("Desert")))["fish"]


def test_wood_is_dearer_in_a_desert_and_cheaper_in_a_forest():
    s = generate(T.VILLAGE, 8)
    desert = remade(s, location=Entry("Desert"), specialty=Entry("Agriculture"))
    plains = remade(s, location=Entry("Plains"), specialty=Entry("Agriculture"))
    forest = remade(s, location=Entry("Forest"), specialty=Entry("Forestry"))
    assert price(desert, "firewood") > price(forest, "firewood")
    assert price(plains, "firewood") > price(forest, "firewood")
    assert price(desert, "water") > price(plains, "water")
    assert price(desert, "cart") > price(forest, "cart")


def test_a_rich_place_costs_more_than_a_poor_one_for_every_thing():
    s = generate(T.VILLAGE, 11)
    poor = remade(s, wealth=Entry("Poor"))
    rich = remade(s, wealth=Entry("Wealthy"))
    for key, copper in prices_of(poor).items():
        assert prices_of(rich)[key] >= copper, key
    assert sum(prices_of(rich).values()) > sum(prices_of(poor).values())


def test_a_rich_city_costs_more_than_a_poor_village_for_the_same_thing():
    city = remade(generate(T.CITY, 3), wealth=Entry("Very Wealthy"))
    village = remade(generate(T.VILLAGE, 3), wealth=Entry("Impoverished"))
    common = prices_of(city).keys() & prices_of(village).keys()
    assert {"bed", "room", "good_meal", "healer", "scribe", "lawyer", "meal"} <= common
    for key in ("bed", "room", "good_meal", "healer", "scribe", "lawyer", "meal", "fine_wine"):
        assert price(city, key) > price(village, key), key


def test_a_crime_ridden_place_makes_what_runs_a_risk_dearer():
    s = generate(T.CITY, 9)
    safe = remade(s, crime_rate=Entry("Low"))
    wild = remade(s, crime_rate=Entry("Very High"))
    for key in ("guide", "messenger", "hired_sword"):
        assert price(wild, key) > price(safe, key), key
    assert price(wild, "bread") == price(safe, "bread")


def test_a_place_with_no_smith_pays_more_for_arms():
    s = generate(T.VILLAGE, 13)
    smith = remade(
        s, shops=["Blacksmith"], services=[], notable_places=[], specialty=Entry("Agriculture")
    )
    none = remade(s, shops=[], services=[], notable_places=[], specialty=Entry("Agriculture"))
    assert price(none, "sword") > price(smith, "sword")


def test_a_note_says_why_a_price_is_cheap_or_dear_in_both_languages():
    seen = {"cheap": 0, "dear": 0}
    for stype, seed in SWEEP:
        for p in generate(stype, seed).prices.items:
            if not p.mood:
                assert not p.why
                continue
            seen[p.mood] += 1
            assert p.why.en.startswith(("cheap: ", "dear: "))
            assert p.why.es.startswith(("precio bajo: ", "precio alto: "))
            assert p.why.en.startswith(p.mood)
    assert seen["cheap"] > 50 and seen["dear"] > 50


# -- rounding and showing ----------------------------------------------------------------------


def test_a_price_shows_at_most_two_coins_and_small_prices_are_copper():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        for p in s.prices.items:
            parts = cn.split(p.copper)
            assert 1 <= len(parts) <= 2, (p.key, p.copper)
            if p.copper < 20:
                assert [kind for _, kind in parts] == ["copper"], p.key
            assert cn.nice(p.copper) == p.copper or p.key in (
                "meal",
                "good_meal",
                "mule",
                "horse",
                "room",
                "sword",
                "hired_sword",
                "dagger",
                "bread",
                "bed",
            )


def test_the_rounding_is_natural_and_never_reaches_three_coins():
    for value in range(1, 30000, 7):
        shown = cn.nice(value)
        assert len(cn.split(shown)) <= 2
        assert shown >= 1
        assert abs(shown - value) <= max(2, value * 0.12), (value, shown)
    assert cn.nice(374) == 370
    assert cn.nice(7) == 7
    assert cn.nice(13) == 13
    assert cn.split(cn.nice(374)) == [(3, "gold"), (7, "silver")]
    assert cn.split(7) == [(7, "copper")]


def test_the_spanish_coins_agree_in_number_with_the_count():
    s = generate(T.CITY, 3, None)
    neutral = cn.currency_of(fresh(T.CITY, 3))
    assert cn.show(1, neutral, ES) == "1 moneda de cobre"
    assert cn.show(2, neutral, ES) == "2 monedas de cobre"
    assert cn.show(100, neutral, ES) == "1 moneda de oro"
    assert cn.show(110, neutral, ES) == "1 moneda de oro y 1 de plata"
    assert cn.show(250, neutral, ES) == "2 monedas de oro y 5 de plata"
    assert cn.show(15, neutral, EN) == "15 copper"
    assert cn.show(130, neutral, EN) == "1 gold and 3 silver"
    assert s is not None


@pytest.mark.parametrize("family", range(len(cn.FAMILIES)))
def test_every_family_of_coins_reads_in_both_languages(family):
    gold, silver, copper = cn.FAMILIES[family]
    coins = [
        cn.Coin(
            kind, value, cn.LocalizedText(w.en, w.es), cn.LocalizedText(w.en_pl, w.es_pl), w.gender
        )
        for (kind, value), w in zip(cn.KINDS, (gold, silver, copper), strict=True)
    ]
    money = cn.Currency("state", coins)
    assert cn.show(100, money, EN) == f"1 {gold.en}"
    assert cn.show(200, money, EN) == f"2 {gold.en_pl}"
    assert cn.show(100, money, ES) == f"1 {gold.es}"
    assert cn.show(200, money, ES) == f"2 {gold.es_pl}"
    assert cn.show(15, money, ES) == f"15 {copper.es_pl}"
    assert cn.show(1, money, ES) == f"1 {copper.es}"
    both = cn.show(110, money, ES)
    assert both == f"1 {gold.es} y 1 {silver.es}"
    assert not silver.es.lower().startswith(("i", "hi")) and not copper.es.lower().startswith(
        ("i", "hi")
    )
    assert cn.rate_line(money, ES) == f"1 {gold.es} = 10 {silver.es_pl} = 100 {copper.es_pl}"
    for word in (gold, silver, copper):
        assert word.gender in ("f", "m")
        assert word.es_pl != word.es


def test_the_families_have_different_coins():
    assert len({tuple(w.en for w in f) for f in cn.FAMILIES}) == len(cn.FAMILIES)
    assert len({f[0].en for f in cn.FAMILIES}) == len(cn.FAMILIES)


# -- the currency -----------------------------------------------------------------------------


def test_outside_a_world_the_money_is_plain_gold_silver_and_copper():
    s = generate(T.CITY, 3)
    assert s.world is None
    assert s.prices.currency.source == "neutral"
    assert [c.name.en for c in s.prices.currency.coins] == ["gold", "silver", "copper"]
    assert [c.copper for c in s.prices.currency.coins] == [100, 10, 1]
    assert cn.rate_line(s.prices.currency, EN) == "1 gold = 10 silver = 100 copper"


def test_a_world_that_names_its_money_counts_in_it_as_the_gold_coin(zassen):
    named = with_world(zassen, currency="crown")
    assert named.prices.currency.source == "map"
    gold = named.prices.currency.coins[0]
    assert (gold.name.en, gold.plural.en, gold.name.es, gold.plural.es) == (
        "crown",
        "crowns",
        "corona",
        "coronas",
    )
    assert gold.gender == "f"
    assert gold.copper == 100
    assert "coronas" in cn.rate_line(named.prices.currency, ES) or "corona" in cn.rate_line(
        named.prices.currency, ES
    )
    for p in named.prices.items:
        if p.copper >= 100:
            assert "crown" in p.shown.en
            assert "corona" in p.shown.es


def test_a_world_without_a_named_money_counts_in_the_coins_of_its_state(zassen):
    unnamed = with_world(zassen, currency=None)
    assert unnamed.world.currency is None
    assert unnamed.prices.currency.source == "state"
    family = cn.FAMILIES[cn._stable("state:Blesia", len(cn.FAMILIES))]
    assert [c.name.en for c in unnamed.prices.currency.coins] == [w.en for w in family]


def test_the_same_state_has_the_same_coins_and_a_named_money_is_the_same_everywhere():
    entries = {}
    for path in sorted(WHOLE.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        raw["world"]["currency"] = "florin"
        s = SYSTEM.generate_settlement(profile=parse_city_profile(raw))
        entries[path.name] = s
    by_state: dict[str, set[tuple[str, ...]]] = {}
    for s in entries.values():
        coins = tuple(c.name.en for c in s.prices.currency.coins)
        assert coins[0] == "florin"
        by_state.setdefault(s.world.state.name, set()).add(coins)
    assert all(len(group) == 1 for group in by_state.values())
    assert len(by_state) >= 3


def test_azgaars_own_units_have_a_spanish_name_and_a_gender():
    expected = {
        "uncia": "f",
        "mark": "m",
        "crown": "f",
        "sovereign": "m",
        "talent": "m",
        "florin": "m",
    }
    for unit, gender in expected.items():
        word = cn.unit_word(unit)
        assert word.gender == gender
        assert word.en == unit
    assert cn.unit_word("Mark").es == "marco"
    assert cn.unit_word("florin").es_pl == "florines"


def test_a_unit_the_user_wrote_keeps_its_name_and_takes_the_regular_plurals():
    word = cn.unit_word("Skerrit")
    assert (word.en, word.en_pl) == ("Skerrit", "Skerrits")
    assert (word.es, word.es_pl) == ("Skerrit", "Skerrites")
    assert cn.unit_word("Ducas").en_pl == "Ducas"
    assert cn.unit_word("Ducas").es_pl == "Ducas"
    assert cn.unit_word("Lira").es_pl == "Liras"


def test_the_family_follows_the_state_then_the_culture_then_the_burg(zassen):
    state = cn.family_key(zassen)
    assert state == "state:Blesia"
    no_state = dataclasses.replace(zassen, world=dataclasses.replace(zassen.world, state=None))
    assert cn.family_key(no_state).startswith("culture:")
    nothing = dataclasses.replace(no_state, world=dataclasses.replace(no_state.world, culture=None))
    assert cn.family_key(nothing) == f"burg:{zassen.name}"


# -- the market ---------------------------------------------------------------------------------


def test_the_market_is_held_as_often_as_the_kind_of_place_says():
    rules = {t: set() for t in T}
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        rules[stype].add(s.prices.market.rule)
        assert s.prices.market.when.en and s.prices.market.when.es
    assert rules[T.CAPITAL] == {"daily"} and rules[T.CITY] == {"daily"}
    assert rules[T.VILLA] == {"weekly"}
    assert rules[T.VILLAGE] == {"monthly", "weekly"}
    assert rules[T.TRADING_POST] <= {"daily", "weekly"}
    assert rules[T.FORTIFICATION] <= {"daily", "weekly"}


def test_a_hamlet_has_a_monthly_fair_and_a_bigger_village_a_weekly_market():
    hamlet = remade(generate(T.VILLAGE, 2), size=Entry("Tiny"))
    big = remade(generate(T.VILLAGE, 2), size=Entry("Large"))
    assert hamlet.prices.market.rule == "monthly"
    assert re.search(
        r"once a month, (at the new moon|at the full moon|on the first day)",
        hamlet.prices.market.when.en,
    )
    assert re.search(r"una vez al mes, (con la luna|el primer día)", hamlet.prices.market.when.es)
    assert big.prices.market.rule == "weekly"
    assert re.fullmatch(
        r"On the (first|second|third|fourth|fifth|sixth|seventh) day of every week",
        big.prices.market.when.en,
    )
    assert re.fullmatch(
        r"El (primer|segundo|tercer|cuarto|quinto|sexto|séptimo) día de cada semana",
        big.prices.market.when.es,
    )


def test_a_daily_market_names_the_day_of_the_big_market():
    s = generate(T.CITY, 3)
    assert re.search(r"the big market is on the \w+ day of the week", s.prices.market.when.en)
    assert re.search(r"el mercado grande es el \w+ día de la semana", s.prices.market.when.es)
    day = {generate(T.CITY, n).prices.market.when.en for n in range(1, 20)}
    assert len(day) > 3


def test_a_map_without_a_market_has_none_and_says_so():
    s = generate(T.CITY, 3, "underhill")
    assert s.map.count("market")
    import copy

    bare = copy.deepcopy(s)
    bare.map.buildings.pop("market")
    bare.prices = pr.build_prices(bare)
    assert bare.prices.market.rule == "none"
    assert "No fixed market" in bare.prices.market.when.en
    assert "No hay mercado fijo" in bare.prices.market.when.es
    assert not bare.prices.market.where
    assert price(bare, "bread") > price(s, "bread") or price(bare, "ale") >= price(s, "ale")


def test_the_market_stands_in_the_district_of_the_map_that_has_the_market():
    s = generate(T.CITY, 3, "underhill")
    best = max(s.districts, key=lambda d: d.buildings.get("market", 0))
    assert best.buildings.get("market", 0) > 0
    assert s.prices.market.where.en == f"in the district called {best.name}"
    assert s.prices.market.where.es == f"en el distrito llamado {best.name}"


def test_what_is_sold_most_comes_from_what_the_place_lives_from():
    s = remade(generate(T.VILLAGE, 3), specialty=Entry("Fishing"), location=Entry("Coast"))
    assert s.prices.market.sells.en.startswith("fish, salt and nets")
    assert s.prices.market.sells.es.startswith("pescado, sal y redes")


def test_a_great_fair_is_tied_to_a_festival_where_one_fits():
    tied = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        market = s.prices.market
        if market.fair_festival:
            tied += 1
            festival = next(f for f in s.festivals if f.key == market.fair_festival)
            assert festival.name.en in market.fair.en
            assert festival.name.es in market.fair.es
            assert market.fair_festival in pr.FAIR_FESTIVALS
        elif stype in pr.GREAT_FAIR_TYPES:
            assert re.fullmatch(
                r"A great fair is held once a year, in (spring|summer|autumn)", market.fair.en
            )
            assert re.fullmatch(
                r"Una vez al año, en (primavera|verano|otoño), se celebra una gran feria",
                market.fair.es,
            )
        else:
            assert not market.fair
    assert tied > 10


# -- the variables of the map -------------------------------------------------------------------


def test_the_fixture_burgs_carry_what_the_prices_read():
    seen = set()
    for path in sorted(WHOLE.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        s = SYSTEM.generate_settlement(profile=parse_city_profile(raw))
        w = s.world
        assert w.people and w.temperature is not None and w.culture_type
        assert w.product and w.treasury is not None
        seen |= set(w.features)
    assert {"walls", "citadel", "plaza"} <= seen


def test_more_people_make_lodging_food_and_services_dearer(zassen):
    small = with_world(zassen, people=200)
    big = with_world(zassen, people=40000)
    for key in ("bed", "room", "good_meal", "healer", "scribe", "hired_sword"):
        assert price(big, key) > price(small, key), key
    assert price(big, "sword") >= price(small, "sword")
    assert price(big, "bed") / price(small, "bed") >= 1.2


def test_a_port_lowers_what_comes_from_elsewhere_and_the_passage(zassen):
    on = with_world(zassen, port=True)
    off = with_world(zassen, port=False)
    for key in ("sword", "bow", "mail", "wine", "lantern", "dagger"):
        assert price(on, key) < price(off, key), key
    assert price(on, "bread") == price(off, "bread")
    note = [p for p in on.prices.items if p.key == "rope"][0]
    assert note.mood == "cheap" and "port" in note.why.en or note.why.en.startswith("cheap")


def test_a_road_lowers_the_price_of_imports_and_no_route_raises_it(zassen):
    def nearby(by):
        return tuple(WorldNearby(i, f"B{i}", "N", "town", "Blesia", 50.0, "km", by) for i in (1, 2))

    road = with_world(zassen, nearby=nearby("road"))
    trail = with_world(zassen, nearby=nearby("trail"))
    none = with_world(zassen, nearby=nearby(None))
    for key in ("sword", "mail"):
        assert price(road, key) < price(trail, key) < price(none, key), key
    assert price(road, "wine") <= price(trail, "wine") < price(none, "wine")
    assert price(road, "messenger") <= price(none, "messenger")
    assert "road" in pr.price_tags(road) and "isolated" in pr.price_tags(none)


def test_a_sea_route_makes_the_passage_cheaper(zassen):
    sea = tuple(WorldNearby(i, f"B{i}", "N", "town", "Blesia", 50.0, "km", "sea") for i in (1, 2))
    road = tuple(WorldNearby(i, f"B{i}", "N", "town", "Blesia", 50.0, "km", "road") for i in (1, 2))
    a = with_world(zassen, port=True, coast=True, nearby=sea)
    b = with_world(zassen, port=False, coast=True, nearby=road)
    assert price(a, "boat") < price(b, "boat")


def test_the_plaza_lowers_imports_and_raises_the_market(zassen):
    on = with_world(zassen, features=("plaza",))
    off = with_world(zassen, features=())
    for key in ("sword", "wine", "lantern"):
        assert price(on, key) < price(off, key), key


def test_the_plaza_flag_changes_the_market_days():
    def rule(stype, plaza):
        s = fresh(stype, 4)
        s.world = parse_world(
            {"generator": "azgaar", "version": "1", "port": False, "capitalOfState": False,
             "people": 900, "features": ["plaza"] if plaza else []}
        )  # fmt: skip
        s.prices = pr.build_prices(s)
        return s.prices.market.rule

    order = ["none", "monthly", "weekly", "daily"]
    for stype in (T.VILLAGE, T.VILLA, T.CITY):
        on, off = rule(stype, True), rule(stype, False)
        assert order.index(on) > order.index(off) or (on == "daily" and off == "weekly"), stype
    assert rule(T.CITY, False) == "weekly" and rule(T.CITY, True) == "daily"
    assert rule(T.VILLA, True) == "daily" and rule(T.VILLA, False) == "monthly"
    hamlet = fresh(T.VILLAGE, 4)
    hamlet.size = Entry("Tiny")
    hamlet.world = parse_world(
        {"generator": "azgaar", "version": "1", "port": False, "capitalOfState": False,
         "people": 90, "features": []}
    )  # fmt: skip
    assert pr.build_prices(hamlet).market.rule == "none"
    hamlet.world = dataclasses.replace(hamlet.world, features=("plaza",))
    assert pr.build_prices(hamlet).market.rule == "weekly"


def test_a_world_that_says_nothing_of_the_plaza_leaves_the_market_as_the_type_says():
    s = fresh(T.CITY, 4)
    s.world = parse_world(
        {"generator": "azgaar", "version": "1", "port": False, "capitalOfState": False}
    )
    s.prices = pr.build_prices(s)
    assert s.prices.market.rule == "daily"


def test_a_burg_far_from_the_capital_pays_more_for_imports(zassen):
    def near(distance):
        return (WorldNearby(7, "Capital", "N", "capital", "Blesia", distance, "km", "road"),)

    close = with_world(zassen, nearby=near(20.0))
    far = with_world(zassen, nearby=near(1200.0))
    assert price(far, "sword") > price(close, "sword")
    miles = with_world(
        zassen, nearby=(WorldNearby(7, "Capital", "N", "capital", "Blesia", 750.0, "mi", "road"),)
    )
    assert price(miles, "sword") == price(far, "sword")
    unknown = with_world(
        zassen,
        nearby=(
            WorldNearby(
                7, "Capital", "N", "capital", "Blesia", 99999.0, "leagues of the old road", "road"
            ),
        ),
    )
    assert price(unknown, "sword") == price(close, "sword")


def test_the_culture_of_the_burg_moves_what_it_knows(zassen):
    dry = {"port": False, "coast": False, "river": False, "island": False}
    assert price(with_world(zassen, culture_type="Naval", **dry), "fish") <= price(
        with_world(zassen, culture_type="Generic", **dry), "fish"
    )
    isle = {**dry, "island": True}
    assert price(with_world(zassen, culture_type="Naval", **isle), "boat") < price(
        with_world(zassen, culture_type="Generic", **isle), "boat"
    )
    flat = bare(zassen)
    generic = with_world(flat, culture_type="Generic")
    nomad = with_world(flat, culture_type="Nomadic")
    assert price(nomad, "horse") < price(generic, "horse")
    highland = with_world(flat, culture_type="Highland")
    assert price(highland, "mule") < price(generic, "mule")
    hunting = with_world(flat, culture_type="Hunting")
    assert price(hunting, "bow") < price(generic, "bow")


def test_the_temperature_of_the_cell_moves_fuel_and_water(zassen):
    cold = with_world(zassen, temperature=-6)
    mild = with_world(zassen, temperature=14)
    hot = with_world(zassen, temperature=30)
    assert price(cold, "firewood") > price(mild, "firewood")
    assert price(hot, "water") > price(mild, "water")
    assert price(cold, "bath") >= price(mild, "bath")


def test_a_high_cell_makes_the_mountain_prices(zassen):
    high = with_world(zassen, height=80)
    low = with_world(zassen, height=30)
    assert price(high, "mule") <= price(low, "mule")
    assert price(high, "cart") > price(low, "cart")


def test_the_walls_make_room_inside_them_dearer(zassen):
    walled = with_world(zassen, features=("walls",))
    open_ = with_world(zassen, features=())
    assert "walls" in pr.price_tags(walled)
    assert price(walled, "room") >= price(open_, "room")
    assert price(walled, "bed") >= price(open_, "bed")


def test_the_shanty_town_makes_beds_and_hands_cheaper(zassen):
    shanty = with_world(zassen, features=("shanty",))
    none = with_world(zassen, features=())
    assert price(shanty, "bed") < price(none, "bed")
    assert price(shanty, "hand") < price(none, "hand")


def test_the_temple_and_the_citadel_make_healers_and_swords_cheaper(zassen):
    temple = with_world(zassen, features=("temple",))
    citadel = with_world(zassen, features=("citadel",))
    none = with_world(zassen, features=())
    assert price(temple, "healer") <= price(none, "healer")
    assert price(citadel, "sword") < price(none, "sword")
    assert price(citadel, "hired_sword") < price(none, "hired_sword")


def test_the_capital_of_a_state_is_dearer_for_lodging_and_services(zassen):
    cap = with_world(zassen, capital_of_state=True)
    not_cap = with_world(zassen, capital_of_state=False)
    for key in ("healer", "lawyer"):
        assert price(cap, key) > price(not_cap, key), key
    for key in ("bed", "room"):
        assert price(cap, key) >= price(not_cap, key), key
    assert price(cap, "bread") == price(not_cap, "bread")


def test_the_sales_tax_of_the_state_moves_every_price(zassen):
    free = with_world(zassen, sales_tax=0.0)
    taxed = with_world(zassen, sales_tax=0.15)
    for key in ("room", "sword", "horse", "healer", "lawyer"):
        assert price(taxed, key) > price(free, key), key
    assert price(taxed, "bread") >= price(free, "bread")
    assert price(taxed, "horse") / price(free, "horse") == pytest.approx(1.15, abs=0.05)


def test_the_form_of_the_state_sets_the_tax_when_the_economy_says_nothing(zassen):
    def taxed(form):
        state = WorldState("Blesia", None, form, None)
        return price(with_world(zassen, state=state, sales_tax=None), "horse")

    assert taxed("Anarchy") < taxed("Republic") < taxed("Monarchy") < taxed("Union")


def test_the_output_of_the_economy_makes_a_rich_burg_dearer(zassen):
    poor = with_world(zassen, product=3.0, people=3000)
    rich = with_world(zassen, product=300.0, people=3000)
    assert price(rich, "room") > price(poor, "room")
    assert price(rich, "horse") > price(poor, "horse")
    nothing = with_world(zassen, product=None)
    assert price(poor, "room") <= price(nothing, "room") <= price(rich, "room")


def test_two_burgs_that_differ_in_one_variable_only_differ_there(zassen):
    base = with_world(zassen)
    other = with_world(zassen, culture_type="Naval")
    changed = {k for k in prices_of(base) if prices_of(base)[k] != prices_of(other).get(k)}
    assert changed <= {
        "fish",
        "boat",
        "bread",
        "rope",
        "meal",
        "mule",
        "horse",
        "stabling",
        "bow",
        "water",
        "bath",
    }
    assert changed


def test_a_burg_of_the_same_state_with_the_same_facts_has_the_same_prices(zassen):
    a = with_world(zassen)
    b = with_world(zassen, group="town")
    assert prices_of(a) == prices_of(b)


def test_the_profile_accepts_and_refuses_what_the_prices_read():
    base = {"generator": "azgaar", "version": "1", "port": False, "capitalOfState": False}
    ok = parse_world({**base, "currency": "crown", "people": 100, "features": ["walls", "plaza"],
                      "temperature": -4, "economy": {"product": 1.5, "treasury": 0, "salesTax": 0.1},
                      "culture": {"name": "X", "type": "Naval"}})  # fmt: skip
    assert (ok.currency, ok.people, ok.features, ok.temperature) == (
        "crown",
        100,
        ("walls", "plaza"),
        -4,
    )
    assert (ok.product, ok.treasury, ok.sales_tax, ok.culture_type) == (1.5, 0.0, 0.1, "Naval")
    bad = [
        {"currency": ""}, {"currency": "a\u0001"}, {"people": 0}, {"people": 1.5}, {"people": True},
        {"features": ["castle"]}, {"features": ["walls", "walls"]}, {"features": "walls"},
        {"temperature": 120}, {"economy": {}}, {"economy": {"gold": 1}}, {"economy": {"salesTax": 2}},
        {"economy": {"product": "x"}}, {"culture": {"name": "X", "kind": "Y"}},
    ]  # fmt: skip
    for extra in bad:
        with pytest.raises(WorldError):
            parse_world({**base, **extra})


# -- the sheet, the JSON, the exports ---------------------------------------------------------------


def test_the_sheet_has_the_section_in_both_languages_and_every_price():
    for language in (EN, ES):
        s = generate(T.CITY, 3)
        report = settlement_report(s, language)
        section = next(x for x in report.sections if x.title == pr.HEADING[language])
        text = settlement_full(s, language)
        assert pr.HEADING[language] in text
        for p in s.prices.items:
            assert p.shown.get(language) in text
        assert section.blocks
        assert not re.search(r"[{}]|<[a-z_]+>|\bNone\b", text[text.index(pr.HEADING[language]) :])


def test_the_json_has_the_prices_and_the_market():
    data = settlement_to_dict(generate(T.CITY, 3))
    prices = data["prices"]
    assert prices["currency"]["source"] == "neutral"
    assert [c["kind"] for c in prices["currency"]["coins"]] == ["gold", "silver", "copper"]
    assert {"key", "group", "name", "copper", "shown"} <= set(prices["items"][0])
    assert prices["market"]["rule"] == "daily"
    assert set(prices["market"]) <= {"rule", "when", "where", "sells", "fair", "fair_festival"}
    usual = [i for i in prices["items"] if "why" not in i]
    noted = [i for i in prices["items"] if "why" in i]
    assert usual and noted
    assert all("mood" in i for i in noted) and all("mood" not in i for i in usual)
    assert settlement_to_dict(generate(T.CITY, 3), players=True)["prices"] == prices
    json.dumps(data)


def test_the_exports_have_the_prices_for_the_players_and_the_game_master():
    s = generate(T.VILLAGE, 4)
    for language in (EN, ES):
        for players in (False, True):
            vault = "\n".join(obsidian_files(s, [language], players=players).values())
            assert pr.HEADING[language].title().split()[0] in vault.title()
            assert s.prices.items[0].shown.get(language) in vault
            journal = "\n".join(foundry_files(s, [language], players=players).values())
            assert pr.HEADING[language] in journal


# -- goldens ----------------------------------------------------------------------------------

CASES_20 = [(stype, seed) for stype in T for seed in (20003, 20017)]


def _golden_text(s, language: Language) -> str:
    section = pr.prices_report_section(s, language)
    assert section is not None
    lines = [f"{s.name} ({s.settlement_type.value}, seed {s.seed})", ""]
    for block in section.blocks:
        if hasattr(block, "rows"):
            lines += [f"{label}: {value}" for label, value in block.rows]
        else:
            lines += [block.label + ":", *[f"  {i.text}" for i in block.items]]
    return "\n".join(lines) + "\n"


@pytest.mark.parametrize("language", [EN, ES])
@pytest.mark.parametrize(("stype", "seed"), CASES_20)
def test_content_twenty_price_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=20)
    suffix = "" if language is EN else ".es"
    check_golden(
        GOLDEN_DIR / f"{stype.value}_{seed}{suffix}.txt", _golden_text(settlement, language)
    )
