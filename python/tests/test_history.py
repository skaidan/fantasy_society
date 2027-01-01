"""A short history (``docs/HISTORY.md``)."""

import json
import re
from functools import cache
from pathlib import Path

import pytest
from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.city_profile import ProfileError, parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.festivals.kinds import TAGS
from fantasy_lore.formatting import settlement_full
from fantasy_lore.history import build as hy
from fantasy_lore.history import pieces as hp
from fantasy_lore.history import world_pieces as wp
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
SWEEP = [(t, seed) for t in T for seed in range(1, 26)]
CHRONICLE = [
    {
        "type": "war",
        "name": "Alder-Brackian War",
        "year": 1027,
        "end": 1028,
        "role": "defender",
        "states": ["Brack"],
        "tags": ["war"],
    },
    {
        "type": "vassalage",
        "name": "Cresh under Blesia",
        "year": 1132,
        "role": "suzerain",
        "states": ["Cresh"],
    },
    {
        "type": "war",
        "name": "Vornian Campaign",
        "year": 1190,
        "role": "attacker",
        "states": ["Vorn"],
        "allies": ["Dorn"],
    },
]
CALENDAR = {"year": 1200, "era": "Orrun Era", "eraShort": "KE"}


def raw_world(seed: int, history=CHRONICLE, calendar=CALENDAR) -> dict:
    """A burg of the fixture world (Zassen) with a Chronicle of its own."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["seed"] = seed
    if history:
        raw["world"]["history"] = history
    if calendar:
        raw["world"]["calendar"] = calendar
    return raw


@cache
def world_town(seed: int):
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw_world(seed)))


def every_text(history, language: Language) -> list[str]:
    parts = [history.founding, *[e.text for e in history.events], *history.memory, history.truth]
    return [p.get(language) for p in parts]


# -- alone ---------------------------------------------------------------------------------------


def test_every_settlement_has_a_history_in_order():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        h = s.history
        assert 3 <= len(h.events) <= 5, (stype, seed)
        agos = [e.ago for e in h.events]
        assert agos == sorted(agos, reverse=True) and len(set(agos)) == len(agos)
        # nothing before the founding, nothing after the present, no calendar, no year
        assert all(0 <= a < h.founded_ago for a in agos), (stype, seed)
        assert h.founded_year is None and all(e.year is None for e in h.events)
        assert 1 <= len(h.memory) <= 2
        low, high = hy.AGES[hy.BANDS[s.age.label]]
        assert low <= h.founded_ago <= high
        assert len({e.key for e in h.events}) == len(h.events)


def test_the_same_seed_gives_the_same_history():
    for stype in T:
        again = SYSTEM.generate_settlement(stype, seed=11)
        assert again.history == generate(stype, 11).history


def test_no_mark_is_left_in_a_text():
    for stype, seed in SWEEP:
        for language in (EN, ES):
            for text in every_text(generate(stype, seed).history, language):
                assert not re.search(r"[{}<>|]", text), (stype, seed, text)


# -- conditions ----------------------------------------------------------------------------------


def test_events_fit_the_place():
    kinds = {k.key: k for k in hy.kinds()}
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        tags = hy.tags_of(s)
        for e in s.history.events:
            kind = kinds[e.key]
            assert hy.fits(kind, tags), (stype, seed, e.key)
            if kind.theme == "flood":
                assert tags & {"river", "coast", "wet", "swamp", "mountain"}, (stype, seed, e.key)
            if kind.theme == "siege":
                assert "walls" in tags
        keys = [e.key for e in s.history.events]
        for siege in ("siege", "night_assault"):
            if "new_wall" in keys and siege in keys:
                assert keys.index("new_wall") < keys.index(siege)


def test_the_pieces_are_many_and_their_conditions_known():
    assert len(hy.lines(hp.REASONS)) >= 40
    assert len(hy.lines(hp.FOUNDERS, 1)) >= 30
    assert len(hy.kinds()) >= 80
    assert len(hy.lines(wp.WORLD_LINES, 1)) >= 60
    memories = [hy.lines(hp.MEMORIES, 1), hy.lines(hp.GRUDGES), hy.lines(hp.STATE_GRUDGES)]
    assert sum(len(m) for m in memories) >= 30
    assert len({k.key for k in hy.kinds()}) == len(hy.kinds())
    # the tags of the festivals, of the laws and prices and of the history itself
    known = set(TAGS) | {"young", "old", "walls", "plaza", "temple", "noble", "rich", "poor"}
    known |= {"crown", "lord", "lawless", "quiet", "harbour"}
    for piece in (*hy.kinds(), *hy.lines(hp.REASONS), *hy.lines(wp.WORLD_LINES, 1)):
        asked = {t for group in piece.need for t in group} | set(piece.avoid)
        assert {t for t in asked - known if not t.startswith("fac:")} == set(), piece


# -- distinctness --------------------------------------------------------------------------------


def shape(history) -> tuple:
    """A history without its dates and names: what was told."""
    return (
        history.founding.en.split(",", 1)[1],
        tuple(e.key for e in history.events),
    )


@pytest.mark.parametrize("stype", list(T), ids=[t.value for t in T])
def test_almost_no_two_histories_are_alike(stype):
    found = [shape(generate(stype, seed).history) for seed in range(1, 101)]
    assert len(set(found)) >= 99


def test_the_burgs_of_a_world_differ_too():
    found = [shape(world_town(seed).history) for seed in range(1, 101)]
    assert len(set(found)) >= 98


# -- a world -------------------------------------------------------------------------------------


def test_the_wars_of_its_state_come_with_their_years_and_names():
    seen = set()
    for seed in range(1, 41):
        s = world_town(seed)
        h = s.history
        told = " ".join(e.text.en for e in h.events)
        for e in h.events:
            assert e.year == 1200 - e.ago and e.year <= 1200
        assert h.founded_year == 1200 - h.founded_ago
        assert "of the Orrun Era" in h.founding.en and "de la Era de Orrun" in h.founding.es
        # the war still going on is younger than the youngest town but for a few
        if h.founded_ago > 10:
            war = next(e for e in h.events if e.year == 1190)
            assert war.world and "Vorn" in war.text.en and "Vorn" in war.text.es
            assert war.when.en == "Year 1190 of the Orrun Era"
            assert war.when.es == "Año 1190 de la Era de Orrun"
        if h.founded_ago > 173:
            assert "Brack" in told and "1028" in told
            seen.add("old")
        assert all(e.key != "levy" for e in h.events)
    assert seen == {"old"}


def test_without_a_chronicle_a_world_has_its_own_years():
    s = SYSTEM.generate_settlement(profile=parse_city_profile(raw_world(3, history=None)))
    assert s.history.events and not any(e.world for e in s.history.events)
    assert s.history.founded_year == 1200 - s.history.founded_ago


def test_without_a_calendar_the_world_counts_years_ago():
    s = SYSTEM.generate_settlement(profile=parse_city_profile(raw_world(3, calendar=None)))
    assert s.history.founded_year is None
    assert all(e.year is None and e.when.en.endswith(("ago", "year")) for e in s.history.events)


def test_nothing_of_the_chronicle_before_the_founding():
    old = [{**CHRONICLE[0], "year": 1, "end": 2}]
    for seed in range(1, 15):
        s = SYSTEM.generate_settlement(profile=parse_city_profile(raw_world(seed, history=old)))
        if s.history.founded_ago < 1199:
            assert not any(e.world for e in s.history.events)


def test_every_kind_of_event_of_the_chronicle_is_told():
    cases = [
        ("war", "defender", [], 1150, None),
        ("war", "attacker", [], 1150, 1150),
        ("battle", "defender", [], 1150, None),
        ("battle", None, [], 1150, None),
        ("vassalage", "vassal", [], 1150, 1160),
        ("vassalage", "suzerain", [], 1150, None),
        ("alliance", "ally", [], 1150, None),
        ("custom", "first", ["independence"], 1150, 1150),
        ("custom", "other", ["independence"], 1150, 1150),
        ("custom", "first", ["cession"], 1150, 1150),
        ("custom", "other", ["cession"], 1150, 1150),
        ("custom", "first", ["capital"], 1150, 1150),
        ("custom", "first", ["annexation"], 1150, 1150),
        ("custom", "other", ["annexation"], 1150, 1150),
        ("custom", None, [], 1150, 1150),
    ]
    for type_, role, tags, year, end in cases:
        event = {"type": type_, "name": "Ember Thing", "year": year, "states": ["Vorn"]}
        event.update({k: v for k, v in (("role", role), ("end", end), ("tags", tags)) if v})
        for seed in range(1, 6):
            raw = raw_world(seed, history=[event])
            s = SYSTEM.generate_settlement(profile=parse_city_profile(raw))
            for e in s.history.events:
                if e.world:
                    for text in (e.text.en, e.text.es):
                        assert not re.search(r"[{}<>|]", text), (type_, role, text)
                        if tags != ["capital"]:  # a moved capital names the town's own state
                            assert "Vorn" in text or "Ember Thing" in text, (type_, role, text)


@pytest.mark.parametrize(
    "bad",
    [
        {"history": []},
        {"history": [{"type": "war", "name": "W"}]},
        {"history": [{"type": "War!", "name": "W", "year": 1}]},
        {"history": [{"type": "war", "name": "W", "year": 1, "role": "boss"}]},
        {"history": [{"type": "war", "name": "W", "year": 1, "states": []}]},
        {"history": [{"type": "war", "name": "W\n", "year": 1}]},
        {"history": [{"type": "war", "name": "W", "year": 1.5}]},
        {"calendar": {"era": "E"}},
        {"calendar": {"year": "1200"}},
    ],
)
def test_a_broken_history_is_refused(bad):
    raw = raw_world(1, history=None, calendar=None)
    raw["world"].update(bad)
    with pytest.raises(ProfileError):
        parse_city_profile(raw)


# -- the outputs ---------------------------------------------------------------------------------


def test_the_secret_is_for_the_game_master_only():
    s = next(s for s in (generate(T.CITY, n) for n in range(1, 30)) if s.history.truth.en)
    for language in (EN, ES):
        secret = s.history.truth.get(language)
        assert secret in lore_text(s, language) and secret in settlement_full(s, language)
        assert secret not in lore_text(s, language, players=True)
    assert settlement_to_dict(s)["history"]["truth"]["en"] == s.history.truth.en
    assert "truth" not in settlement_to_dict(s, players=True)["history"]


def test_every_format_tells_it():
    s = world_town(1)
    first = s.history.events[0]
    for language in (EN, ES):
        assert hy.HEADING[language] in settlement_full(s, language)
        assert first.text.get(language) in settlement_full(s, language)
        for files in (obsidian_files(s, [language]), foundry_files(s, [language])):
            assert any(s.history.memory[0].get(language)[:20] in text for text in files.values())
    data = settlement_to_dict(s)
    assert data["history"]["founded_year"] == s.history.founded_year
    assert "history" not in data["world"] and "calendar" not in data["world"]
