"""Content version 22: eating and drinking (``docs/FOOD_AND_DRINK.md``)."""

import json
import re
from collections import Counter
from pathlib import Path

import pytest
from support import SYSTEM, check_golden, generate

from fantasy_lore import SettlementType, content
from fantasy_lore import food as fd
from fantasy_lore import food_lines as fl
from fantasy_lore import food_pieces as fp
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.coins import nice, show_both
from fantasy_lore.content_labels import LABELS
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export_foundry import foundry_files
from fantasy_lore.export_obsidian import obsidian_files
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content22"
SWEEP = [(t, seed) for t in T for seed in range(1, 61)]
FISH = {i.en for i in fp.INGREDIENTS if i.cat == "fish"}


def world_town(seed: int = 7, **world):
    """A burg of the fixture world (Zassen) with some fields of its world block changed."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["world"].update(world)
    raw["seed"] = seed
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw))


def words(food, language: Language) -> str:
    parts = [x for d in food.dishes for x in (d.name, d.text)]
    parts += [x for d in food.drinks for x in (d.name, d.text, d.price)]
    parts += [x for t in food.taverns for x in (t.name, t.speciality, t.text, t.crowd, t.price)]
    parts += food.customs
    return "\n".join(x.get(language) for x in parts)


def plates(food) -> str:
    """What is served, in English: the dishes and the house specialities."""
    parts = [f"{d.name.en} {d.text.en}" for d in food.dishes]
    parts += [f"{t.speciality.en} {t.text.en}" for t in food.taverns]
    return "\n".join(parts).lower()


# -- the version --------------------------------------------------------------------------------


def test_the_version_is_at_least_twenty_two_and_has_a_label():
    assert content.CONTENT_VERSION >= 22
    assert LABELS[22] == ("eating and drinking", "comer y beber")


@pytest.mark.parametrize("stype", list(T))
def test_content_twenty_one_and_below_have_no_food(stype):
    s = SYSTEM.generate_settlement(stype, seed=5, content=21)
    assert s.food is None
    assert "food" not in settlement_to_dict(s)
    for language in (EN, ES):
        assert f"\n{fd.HEADING[language]}\n" not in settlement_full(s, language)


def test_the_new_version_moves_nothing_older():
    for stype in T:
        new = settlement_to_dict(generate(stype, 9))
        old = settlement_to_dict(SYSTEM.generate_settlement(stype, seed=9, content=21))
        del new["food"]
        del new["content"], old["content"]
        # the legends are drawn from a space of each content version (``docs/LOCAL_LEGENDS.md``)
        del new["legends"], old["legends"]
        assert new == old, stype


# -- alone ---------------------------------------------------------------------------------------


def test_a_settlement_alone_has_dishes_drinks_and_taverns():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        food = s.food
        assert 3 <= len(food.dishes) <= 6, (stype, seed)
        assert 2 <= len(food.drinks) <= 4, (stype, seed)
        assert len(food.taverns) <= 6 and len(food.customs) <= 2
        assert len({d.name.en for d in food.dishes}) == len(food.dishes)
        assert len({d.name.en for d in food.drinks}) == len(food.drinks)
        assert len({t.name.en for t in food.taverns}) == len(food.taverns)
        text = settlement_full(s, ES)
        assert f"\n{fd.HEADING[ES]}\n" in text
        assert not re.search(r"[{}]", words(food, EN) + words(food, ES)), (stype, seed)


def test_the_same_seed_gives_the_same_food():
    for stype in T:
        again = SYSTEM.generate_settlement(stype, seed=11)
        assert again.food == generate(stype, 11).food


def test_the_rich_and_the_poor_eat_where_there_are_such():
    seen = Counter()
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        rich = any(d.character == "Rich" for d in s.districts)
        kinds = {d.kind for d in s.food.dishes}
        if rich:
            assert "rich" in kinds, (stype, seed)
        if s.festivals:
            assert "festival" in kinds, (stype, seed)
        seen.update(kinds)
    assert set(seen) == {"staple", "rich", "poor", "festival"}


def test_a_festival_dish_names_a_festival_of_the_place():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        for d in s.food.dishes:
            if d.kind == "festival":
                assert any(f.name.es in d.text.es for f in s.festivals), (stype, seed, d.text.es)


# -- conditions ----------------------------------------------------------------------------------


def test_no_fresh_fish_without_water_and_no_fish_at_all_without_it_or_a_trade():
    for stype, seed in [(t, seed) for t in T for seed in range(1, 200)]:
        s = generate(stype, seed)
        tags = fd.food_tags(s)
        goods = {g.good for g in (*s.trade.sells, *s.trade.buys, *s.trade.through)}
        if "waters" in tags or "Fish" in goods:
            continue
        found = [f for f in FISH if re.search(rf"\b{f}\b", plates(s.food))]
        assert not found, (stype, seed, s.location.label, found)


def test_no_grain_in_the_desert_and_no_local_wine_in_the_tundra():
    grains = [i.en for i in fp.INGREDIENTS if i.cat == "grain"]
    for stype, seed in [(t, seed) for t in T for seed in range(1, 200)]:
        s = generate(stype, seed)
        tags = fd.food_tags(s)
        goods = {g.good for g in (*s.trade.sells, *s.trade.buys, *s.trade.through)}
        if "desert" in tags and "Grain" not in goods:
            served = [g for g in grains if re.search(rf"\b{g}\b", plates(s.food))]
            assert set(served) <= {"millet"}, (stype, seed, served)
        if "tundra" in tags:
            wines = {d.en.capitalize() for d in fl.DRINKS if d.family == "wine"}
            for d in s.food.drinks:
                if d.name.en in wines:
                    assert "Wine" in goods, (stype, seed)
                    assert d.price and d.text.en


def test_every_drink_of_ale_and_wine_costs_what_the_price_list_says():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        prices = {p.key: p for p in s.prices.items}
        family = {d.en.capitalize(): d.family for d in fl.DRINKS}
        for d in s.food.drinks:
            kind = family[d.name.en]
            if kind:
                assert prices[kind].shown.en in d.price.en
                assert prices[kind].shown.es in d.price.es
            else:
                assert not d.price


def test_a_meal_costs_the_price_of_the_list_moved_by_the_district():
    moved = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        meal = next(p for p in s.prices.items if p.key == "meal")
        allowed = {meal.shown.en}
        allowed |= {show_both(nice(meal.copper * f), s.prices.currency).en for f in (1.5, 0.75)}
        for t in s.food.taverns:
            assert t.price.en in allowed
            moved += t.price.en != meal.shown.en
    assert moved


def test_the_taverns_are_the_ones_of_the_lore_and_the_map():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        named = [i for i, p in enumerate(s.notable_places) if p.kind in ("Tavern", "Inn")]
        assert [t.place for t in s.food.taverns if t.place is not None][: len(named)] == named[:6]
    s = generate(T.CITY, 3, "greenway_wharf")
    have = s.map.count("tavern") + s.map.count("inn")
    assert len(s.food.taverns) + s.food.more == max(have, len(s.food.taverns))


def test_a_city_with_many_taverns_says_how_many_more():
    s = generate(T.CITY, 3, "moonlight")
    assert s.food.more == 3 and len(s.food.taverns) == 3
    assert "And 3 more taverns and inns." in settlement_full(s, EN)
    assert "Y 3 tabernas y posadas más." in settlement_full(s, ES)


# -- the world -----------------------------------------------------------------------------------


def test_the_food_of_the_map_is_on_the_table():
    goods = [
        {"name": "Dates", "tags": ["food"], "amount": 4},
        {"name": "Olives", "tags": ["food"], "amount": 3},
    ]
    for seed in range(1, 40):
        s = world_town(
            seed,
            goods=goods,
            trade={
                "exports": [],
                "imports": [{"good": "Wine", "from": {"id": 902, "name": "Orlund"}, "amount": 2}],
            },
        )
        served = plates(s.food)
        assert "date" in served or "olive" in served, (seed, served)
        drinks = [d.name.en.lower() for d in s.food.drinks]
        assert any("wine" in d for d in drinks), (seed, drinks)


def test_a_world_without_economy_eats_from_its_land():
    for seed in range(1, 30):
        s = world_town(seed, biome="Hot desert", coast=False, port=False, temperature=30)
        food = s.food
        goods = {g.good for g in (*s.trade.sells, *s.trade.buys, *s.trade.through)}
        if "Fish" not in goods and "waters" not in fd.food_tags(s):
            assert not FISH & set(plates(food).split())
        assert food.dishes and food.drinks


def test_the_faith_and_the_culture_of_the_map_reach_the_table():
    seen = ""
    for seed in range(1, 60):
        s = world_town(seed)
        for custom in s.food.customs:
            seen += custom.en + "\n"
            meat = re.search(r"do not eat (.+?), and", custom.en)
            if meat:
                assert meat.group(1) not in plates(s.food)
    assert "Serpents Spirits" in seen and "Aj'Snaga" in seen


# -- the words -----------------------------------------------------------------------------------


def test_each_table_has_its_volume():
    assert len(fp.BASES) >= 40 and len(fp.INGREDIENTS) >= 80 and len(fp.METHODS) >= 25
    assert len(fl.DRINKS) >= 30 and len(fl.PATTERNS) >= 40 and len(fl.CROWD) >= 30
    assert len(fl.CUSTOMS) >= 25
    assert len(fl.NOUNS) * len(fl.ADJECTIVES) >= 1000
    for table in (fp.BASES, fp.INGREDIENTS, fp.METHODS, fl.DRINKS):
        assert len({x.key for x in table}) == len(table)


@pytest.mark.parametrize(
    ("base", "method", "wanted"),
    [
        ("stew", "smoked", "Guiso ahumado"),
        ("pie", "smoked", "Empanada ahumada"),
        ("noodle", "toasted", "Fideos tostados"),
        ("porridge", "thick", "Gachas espesas"),
        ("dumpling", "leaves", "Albóndigas envueltas en hojas"),
        ("flatbread", "spiced", "Torta especiada"),
    ],
)
def test_the_spanish_of_a_way_agrees_with_the_dish(base, method, wanted):
    b = next(x for x in fp.BASES if x.key == base)
    m = next(x for x in fp.METHODS if x.key == method)
    assert f"{b.es.capitalize()} {fd._agree(m, b)}" == wanted


@pytest.mark.parametrize("kind", list(T))
def test_the_spanish_of_a_sweep_reads_right(kind):
    for seed in range(1, 120):
        text = words(generate(kind, seed).food, ES)
        assert not re.search(r"\b(a|de) el\b|hojases|\bde de\b|  ", text), text
        assert not re.search(r"\b(a|de) (El|La|Los|Las) ", text.replace("«", "\n")), text


def test_a_house_named_as_an_inn_is_one():
    for stype, seed in SWEEP:
        for t in generate(stype, seed).food.taverns:
            if t.place is None:
                if t.name.es.startswith("Posada"):
                    assert t.kind == "inn"
                if t.name.es.startswith("Taberna"):
                    assert t.kind == "tavern"


# -- distinctness --------------------------------------------------------------------------------


def test_the_dish_lists_of_a_type_are_all_different():
    seen = {
        tuple(d.name.en for d in generate(T.VILLAGE, seed).food.dishes) for seed in range(1, 401)
    }
    assert len(seen) >= 398


def test_the_tavern_names_run_to_thousands():
    names = set()
    for seed in range(1, 6000):
        c = fd._Cook.__new__(fd._Cook)
        c.rng = __import__("random").Random(seed)
        names.add(fd._tavern_name(c, "tavern").en)
    assert len(names) > 3500


# -- the players and the formats ------------------------------------------------------------------


def test_the_json_has_both_languages_and_the_exports_the_section():
    s = generate(T.CITY, 3, "greenway_wharf")
    data = settlement_to_dict(s)["food"]
    assert set(data["dishes"][0]["name"]) == {"en", "es"}
    assert settlement_to_dict(s, players=True)["food"] == data  # nothing in it is secret
    named = [t for t in s.food.taverns if t.place is not None]
    assert named
    for language in (EN, ES):
        assert fd.HEADING[language] in settlement_full(s, language, players=True)
        files = obsidian_files(s, [language])
        note = next(
            body
            for path, body in files.items()
            if path.endswith(f"{s.notable_places[named[0].place].name.get(language)}.md")
        )
        assert fd.speciality_line(named[0], language) in note
        assert fd.HEADING[language] in "\n".join(foundry_files(s, [language]).values())


# -- goldens -------------------------------------------------------------------------------------


@pytest.mark.parametrize("language", [EN, ES])
@pytest.mark.parametrize(("stype", "seed"), [(t, seed) for t in T for seed in (22003, 22017)])
def test_content_twenty_two_food_goldens(stype, seed, language):
    s = SYSTEM.generate_settlement(stype, seed=seed, content=22)
    lines = [f"{s.name} ({s.settlement_type.value}, seed {s.seed})", ""]
    for block in fd.food_report_section(s, language).blocks:
        lines.append(f"{block.label}:")
        for item in block.items:
            lines.append(f"- {item.text}")
            lines += [f"  {d}" for d in item.details]
    suffix = "" if language is EN else ".es"
    check_golden(GOLDEN_DIR / f"{stype.value}_{seed}{suffix}.txt", "\n".join(lines) + "\n")


def test_spanish_keeps_the_article_of_a_town_name_in_a_dish():
    seen = False
    for seed in range(1, 80):
        s = SYSTEM.generate_settlement(T.VILLAGE, seed=seed, name="El Paso")
        text = settlement_full(s, ES)
        assert "del Paso" not in text, seed
        seen = seen or "al estilo de El Paso" in text
    assert seen


def test_a_dish_does_not_say_the_embers_twice():
    for stype, seed in SWEEP:
        for d in generate(stype, seed).food.dishes:
            assert "ember-baked" not in d.name.en or "in the embers" not in d.name.en, d.name.en
