"""The weather through the year (``docs/WEATHER.md``)."""

import itertools
import json
import re
from pathlib import Path

import pytest
from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.city_profile import ProfileError, parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.festivals.kinds import SEASONS
from fantasy_lore.formatting import settlement_full
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language
from fantasy_lore.weather import build as we
from fantasy_lore.weather import pieces as wp

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
SCHEMA = json.loads(
    (Path(__file__).resolve().parents[2] / "data" / "city_profiles" / "city-profile.schema.json")
    .read_text(encoding="utf-8")
)  # fmt: skip
SWEEP = [(t, seed) for t in T for seed in range(1, 26)]
COLD_WORDS = (
    r"\b(snow\w*|ice|icy|icicles?|frost\w*|sleet|freez\w*|froze\w*|thaw\w*|"
    r"niev\w*|nevad\w*|hiel\w*|hel[aoó]\w*|escarcha|deshiel\w*|carámbano\w*)\b"
)
DRY_WORDS = r"\b(drought|sequía)\b"
SEA_WORDS = r"\b(sea|tide|tides|harbour|gulls?|boats? off|mareas?|del mar|gaviotas)\b"


def raw_world(seed: int, **world) -> dict:
    """A burg of the fixture world (Zassen) with a few things of its own."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["seed"] = seed
    raw["world"].update(world)
    return raw


def made(seed: int, **world):
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw_world(seed, **world)))


def sweep():
    for stype, seed in SWEEP:
        yield generate(stype, seed)


def texts(s, language: Language, *, ties: bool = False) -> str:
    """The weather's own words (a tie quotes names of the lore, which may say anything)."""
    w = s.weather
    found = [w.year, w.omen, w.adventure]
    for e in w.seasons:
        found += [e.sky, e.doing, e.hazard_text]
        if ties:
            found += [e.title, e.tie_text]
    return " ".join(t.get(language) for t in found)


def test_there_are_enough_pieces():
    sky = len(we.lines(wp.SKY, "s")) + len(we.lines(wp.LAND, "s"))
    assert len(we.lines(wp.SKY, "s")) >= 60 and sky >= 120
    assert len(we.lines(wp.DOING, "s")) >= 50
    assert len(we.lines(wp.HAZARDS, "sk")) >= 40
    assert len(we.lines(wp.OMENS)) >= 30
    assert len(we.lines(wp.ADVENTURES, "k")) >= 20
    for block, heads in ((wp.SKY, "s"), (wp.LAND, "s"), (wp.DOING, "s"), (wp.HAZARDS, "sk")):
        english = [line.en for line in we.lines(block, heads)]
        assert len(set(english)) == len(english)
    for line in we.lines(wp.HAZARDS, "sk"):
        assert line.kind in wp.HAZARD_NAMES


def test_every_climate_has_words_for_every_season():
    lands = [(), ("coast",), ("river",), ("mountain",), ("forest",), ("grass", "plains"),
             ("desert",), ("tundra",), ("swamp",)]  # fmt: skip
    for band, land, year in itertools.product(
        ("frozen", "cold", "mild", "hot"), lands, ((), ("wet",), ("dry",))
    ):
        tags = {band, *land, *year}
        if band in ("frozen", "cold"):
            tags |= {"snowy", "freeze"}
        for season in SEASONS:
            keys = [season] + ([we.TROPICAL_SEASONS[season]] if band == "hot" else [])
            for key in keys:
                here = frozenset({*tags, season, key})
                for block in (wp.SKY, wp.LAND, wp.DOING):
                    assert any(key in p.head and we.fits(p, here) for p in we.lines(block, "s")), (
                        band,
                        land,
                        year,
                        key,
                    )
        assert any(we.fits(p, frozenset(tags)) for p in we.lines(wp.OMENS))


def test_every_settlement_has_four_seasons_with_one_or_two_hazards():
    for s in sweep():
        w = s.weather
        assert [e.season for e in w.seasons] == list(SEASONS)
        hazards = [e for e in w.seasons if e.hazard]
        assert 1 <= len(hazards) <= 2
        assert w.worst in {e.season for e in hazards}
        assert 1 <= sum(bool(e.tie) for e in w.seasons) <= 3
        assert w.omen.en and w.adventure.es
        for language in (EN, ES):
            assert not re.search(r"[{}]", texts(s, language, ties=True))
        assert not re.search(r"\b(de|a) el\b", texts(s, ES, ties=True))
        sentences = [x for x in re.split(r"(?<=\.) ", texts(s, EN, ties=True)) if x.strip()]
        assert len(set(sentences)) == len(sentences), sentences


@pytest.mark.parametrize("seed", range(1, 13))
def test_a_hot_desert_has_no_snow(seed):
    s = made(seed, biome="Hot desert", temperature=27, height=80, coast=False, river=False)
    for language in (EN, ES):
        assert not re.search(COLD_WORDS, texts(s, language), re.I), texts(s, language)
    assert s.weather.year_key == "dry"


@pytest.mark.parametrize("seed", range(1, 13))
def test_a_rainforest_has_no_drought_and_no_snow(seed):
    s = made(seed, biome="Tropical rainforest", temperature=26, precipitation=1)
    assert s.weather.year_key == "wet"
    assert not {"drought"} & {e.hazard for e in s.weather.seasons}
    for language in (EN, ES):
        assert not re.search(f"{COLD_WORDS}|{DRY_WORDS}", texts(s, language), re.I)
    assert "the rains" in s.weather.seasons[1].title.en


def test_there_is_no_sea_inland():
    for seed in range(1, 25):
        s = made(seed, coast=False, island=False, port=False)
        assert "coast" not in we.climate_of(s).tags
        assert not re.search(SEA_WORDS, texts(s, EN), re.I), texts(s, EN)
    for s in sweep():
        if "coast" not in we.climate_of(s).tags:
            assert not re.search(SEA_WORDS, texts(s, EN), re.I), texts(s, EN)


BELOW = {
    EN: r"\b(above|below|under\w*|caves?|cavern\w*|rock\w*|gall?er\w*|shafts?|vents?|passages?|"
    r"chambers?|walls?|roofs?|tunnels?|stairs?|entrances?|lamps?|drip\w*|seeps?|deep\w*)\b",
    ES: r"\b(arriba|abajo|bajo|subterr\w+|cuevas?|roca|galer[ií]as?|pozos?|respiraderos?|salas?|"
    r"paredes|techo|túneles|escaleras?|entradas?|candil\w*|got\w+|filtraciones|chimeneas|hond\w+)\b",
}
UNDER_BLOCKS = (
    ("sky", "s"), ("land", "s"), ("doing", "s"), ("hazards", "sk"),
)  # fmt: skip


def underground(stype: T):
    """The settlements of a type that lie under the ground."""
    found = [
        s
        for seed in range(1, 31)
        if "underground" in we.climate_of(s := generate(stype, seed)).tags
    ]
    assert found, stype
    return found


def test_every_underground_piece_is_of_life_below_or_says_above():
    for name, heads in UNDER_BLOCKS:
        for line in we.lines(we.UNDERGROUND[name], heads):
            assert re.search(BELOW[EN], line.en, re.I), line.en
            assert re.search(BELOW[ES], line.es, re.I), line.es


def test_no_surface_piece_reaches_an_underground_settlement():
    surface = {
        line.en
        for name, heads in (*UNDER_BLOCKS, ("omens", ""), ("adventures", "k"))
        for line in we.lines(we.SURFACE[name], heads)
    }
    own = {
        name: [line.en for line in we.lines(we.UNDERGROUND[name], heads)]
        for name, heads in (*UNDER_BLOCKS, ("omens", ""), ("adventures", "k"))
    }
    assert not surface & {x for found in own.values() for x in found}

    def told(text: str, name: str, town: str) -> bool:
        filled = (x.replace("{town}", town).replace("{de_town}", f"of {town}") for x in own[name])
        return any(text == x for x in filled)

    for stype in (T.VILLAGE, T.TRADING_POST, T.VILLA):
        for s in underground(stype):
            w = s.weather
            assert w.year.en.startswith("Above, ")
            for e in w.seasons:
                sky = [x.replace("{town}", s.name) for x in own["sky"]]
                first = next(x for x in sky if e.sky.en.startswith(x))
                assert told(e.sky.en[len(first) + 1 :], "land", s.name), e.sky.en
                assert told(e.doing.en, "doing", s.name), e.doing.en
                if e.hazard:
                    assert told(e.hazard_text.en, "hazards", s.name), e.hazard_text.en
            assert told(w.omen.en, "omens", s.name)
            assert told(w.adventure.en, "adventures", s.name)


@pytest.mark.parametrize("biome", ["Hot desert", "Tropical rainforest", "Tundra", "Grassland"])
def test_every_climate_has_underground_words(biome):
    land = we.BIOME_LAND[biome]
    band = {"Hot desert": "hot", "Tropical rainforest": "hot", "Tundra": "frozen"}.get(
        biome, "mild"
    )
    extra = {"snowy"} if band == "frozen" else set()
    for year in ("wet", "dry"):
        for key in we.EVERY_SEASON:
            here = frozenset({band, year, key, "underground", *land, *extra})
            for name, heads in UNDER_BLOCKS:
                assert any(
                    key in p.head and we.fits(p, here)
                    for p in we.lines(we.UNDERGROUND[name], heads)
                ), (biome, year, key, name)


def test_the_precipitation_chooses_the_year():
    for seed in range(1, 7):
        assert made(seed, precipitation=2).weather.year_key == "dry"
        assert made(seed, precipitation=30).weather.year_key == "wet"
        assert made(seed, precipitation=8).weather.year_key in ("wet", "dry")
    jsonschema = pytest.importorskip("jsonschema")
    jsonschema.validate(raw_world(1, precipitation=8), SCHEMA)


@pytest.mark.parametrize("value", [-1, 256, "8", 1.5, True])
def test_a_bad_precipitation_is_refused(value):
    with pytest.raises(ProfileError):
        parse_city_profile(raw_world(1, precipitation=value))
    jsonschema = pytest.importorskip("jsonschema")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(raw_world(1, precipitation=value), SCHEMA)


def test_the_ties_point_at_the_lore_of_the_same_settlement():
    seen = set()
    for s in sweep():
        assert s.food and s.trade and s.notices
        for e in s.weather.seasons:
            if not e.tie:
                continue
            seen.add(e.tie)
            said = e.tie_text.en.lower()
            if e.tie == "festival":
                names = [
                    f.name.en.removeprefix("The ") for f in s.festivals if f.season == e.season
                ]
            elif e.tie == "food":
                names = [x.name.en for x in (*s.food.dishes, *s.food.drinks)]
            elif e.tie == "good":
                names = [g.name.en for g in (*s.trade.sells, *s.trade.buys)]
            elif e.tie == "place":
                names = [p.name.en.removeprefix("The ") for p in s.around]
            else:
                names = [n.title.en for n in s.notices.items]
                assert e.hazard
            assert any(name.lower() in said for name in names), (e.tie, said)
    assert seen == {"festival", "food", "good", "place", "notice"}


def test_the_sections_have_the_same_shape_in_both_languages():
    s = generate(T.CITY, 7)
    for language, heading, doing in (
        (EN, "WEATHER THROUGH THE YEAR", "What people do: "),
        (ES, "EL TIEMPO DEL AÑO", "Qué hace la gente: "),
    ):
        section = we.weather_report_section(s, language)
        assert section.title == heading
        items = section.blocks[1].items
        assert len(items) == 4
        assert all(item.details[1].startswith(doing) for item in items)
        assert heading in settlement_full(s, language)
    en, es = (we.weather_report_section(s, x).blocks[1].items for x in (EN, ES))
    assert [len(i.details) for i in en] == [len(i.details) for i in es]


def test_the_players_copy_has_everything_but_the_master_lines():
    s = generate(T.VILLA, 11)
    omen, adventure = s.weather.omen.en, s.weather.adventure.en
    full, players = settlement_full(s), settlement_full(s, players=True)
    assert omen in full and adventure in full
    assert omen not in players and adventure not in players
    assert s.weather.seasons[0].sky.en in players
    assert "WEATHER LORE" in lore_text(s, EN) and omen not in lore_text(s, EN, players=True)
    assert "SABER DEL TIEMPO" in lore_text(s, ES)
    data = settlement_to_dict(s, players=True)["weather"]
    assert "omen" not in data and "adventure" not in data and len(data["seasons"]) == 4
    assert settlement_to_dict(s)["weather"]["omen"]["en"] == omen
    for tree in (obsidian_files, foundry_files):
        files = tree(s, (EN,), players=True)
        assert sum("weather" in path.lower() for path in files) == 1
        assert omen not in "".join(files.values())
        assert omen in "".join(tree(s, (EN,)).values())


def test_the_seasons_are_varied():
    sets = {season_set(generate(T.VILLAGE, seed)) for seed in range(1, 121)}
    assert len(sets) >= 110


def season_set(s) -> tuple[str, ...]:
    return tuple(e.sky.en + e.doing.en + e.hazard_text.en for e in s.weather.seasons)


def test_the_same_seed_gives_the_same_weather():
    first = SYSTEM.generate_settlement(T.VILLA, seed=9).weather
    assert first == SYSTEM.generate_settlement(T.VILLA, seed=9).weather
