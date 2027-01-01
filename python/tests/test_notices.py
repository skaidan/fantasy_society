"""The notice board (``docs/NOTICE_BOARD.md``)."""

import json
import re
from collections import Counter
from functools import cache
from pathlib import Path

import pytest
from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.formatting import settlement_full
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language
from fantasy_lore.notices import build as nt
from fantasy_lore.notices import pieces as np

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
SWEEP = [(t, seed) for t in T for seed in range(1, 26)]
WAR = {"type": "war", "name": "Alder War", "year": 1199, "role": "defender", "states": ["Brack"]}


def raw_world(seed: int, **world) -> dict:
    """A burg of the fixture world (Zassen) with a few things of its own."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["seed"] = seed
    raw["world"].update(world)
    return raw


@cache
def world_town(seed: int, war: bool = False):
    extra = {"history": [WAR], "calendar": {"year": 1200, "era": "Orrun Era"}} if war else {}
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw_world(seed, **extra)))


def boards():
    for stype, seed in SWEEP:
        yield generate(stype, seed)


def every_text(n: nt.Notice, language: Language) -> list[str]:
    parts = (n.title, n.text, n.signed, n.reward_text, n.deadline, n.truth, n.seal)
    return [p.get(language) for p in parts]


# -- the pieces ----------------------------------------------------------------------------------


def test_there_are_enough_pieces():
    assert len(nt.kinds()) >= 60
    assert len({k.key for k in nt.kinds()}) == len(nt.kinds())
    assert len(nt.pieces(np.TITLES)) >= 40
    texts = sum(len(k.texts) for k in nt.kinds())
    assert texts >= 60 and len(nt.pieces(np.OPENINGS)) >= 60
    assert len(nt.pieces(np.DEADLINES)) >= 30
    truths = len(nt.pieces(np.TRUTHS)) + sum(len(k.truths) for k in nt.kinds())
    assert truths >= 40
    voices = {p.head for p in nt.pieces(np.OPENINGS)}
    assert voices == {p.head for p in nt.pieces(np.CLOSINGS)}
    assert {v for k in nt.kinds() for v in k.voices} <= voices
    for k in nt.kinds():
        assert k.category in nt.CATEGORIES and k.texts
        assert k.pay in (*nt.PAY, "fine", "kind", "none")


# -- alone ---------------------------------------------------------------------------------------


def test_every_settlement_has_a_board_of_the_right_size():
    for s in boards():
        board = s.notices
        low, high = nt.COUNT[s.settlement_type]
        assert low <= len(board.items) <= high, (s.settlement_type, s.seed)
        assert len({n.title.en for n in board.items}) == len(board.items)
        assert board.where.en and board.where.es
        ties = [n for n in board.items if n.tie]
        assert 1 <= len(ties) <= 2, (s.settlement_type, s.seed)
        assert all(n.truth for n in ties)


def test_the_same_seed_gives_the_same_board():
    for stype in T:
        again = SYSTEM.generate_settlement(stype, seed=11)
        assert again.notices == generate(stype, 11).notices


def test_no_mark_is_left_in_a_text():
    for s in boards():
        for language in (EN, ES):
            for n in s.notices.items:
                for text in every_text(n, language):
                    assert not re.search(r"[{}<>|\[\]]|\(\(", text), (s.seed, n.key, text)
                assert " de el " not in n.text.es and " a el " not in n.text.es


def test_a_village_may_have_only_word_at_the_well():
    found = {s.notices.written for s in (generate(T.VILLAGE, n) for n in range(1, 60))}
    assert found == {True, False}


# -- conditions ----------------------------------------------------------------------------------


def test_every_kind_fits_the_place():
    kinds = {k.key: k for k in nt.kinds()}
    for s in boards():
        tags = nt.tags_of(s)
        for n in s.notices.items:
            if n.key in kinds:
                assert nt.fits(kinds[n.key], tags), (s.settlement_type, s.seed, n.key)


def test_no_sea_without_a_port_or_coast_and_no_bounty_without_a_crime():
    for s in boards():
        tags = nt.tags_of(s)
        crimes = [p.crime.en.lower() for p in s.laws.penalties]
        for n in s.notices.items:
            if n.route == "by sea" or n.key in ("escort_sea", "labour_docks"):
                assert tags & {"coast", "port", "harbour"}, (s.seed, n.key)
            if n.key.startswith("wanted_"):
                assert any(c in n.text.en.lower() for c in crimes), (s.seed, n.text.en)


def test_nobody_offers_more_than_they_can_pay():
    paid = 0
    for s in boards():
        for n in s.notices.items:
            if n.reward:
                paid += 1
                most = nt.means(s, n.poster_kind, n.poster_id)
                assert n.reward <= most, (s.settlement_type, s.seed, n.key, n.reward, most)
                assert n.reward_text.en and n.reward_text.es
    assert paid > 350


def test_a_theocracy_posts_through_the_temple():
    seen = 0
    for stype in (T.CITY, T.CAPITAL, T.VILLA):
        for seed in range(1, 120):
            s = generate(stype, seed)
            if "theocracy" not in nt.tags_of(s):
                continue
            seen += 1
            assert s.notices.where.en == "On the temple door"
            assert all(n.seal for n in s.notices.items)
            assert not {n.voice for n in s.notices.items} & {"decree", "watch"}
        if seen > 3:
            break
    assert seen


def test_war_notices_need_a_war():
    war = {"levy", "war_supplies", "spy"}
    assert not war & {n.key for s in boards() for n in s.notices.items}
    found = {n.key for seed in range(1, 30) for n in world_town(seed, True).notices.items}
    assert war & found


# -- in a world ----------------------------------------------------------------------------------


def test_an_escort_goes_to_a_named_neighbour_by_its_route():
    nearby = {n.name: n.by for n in world_town(1).world.nearby}
    seen = 0
    for seed in range(1, 40):
        for n in world_town(seed).notices.items:
            if n.town:
                assert n.town in nearby, (seed, n.town)
                if nearby[n.town] in ("road", "trail"):
                    assert n.route == f"by the {nearby[n.town]}"
                assert n.town in n.text.en and n.town in n.text.es
                seen += n.key.startswith("escort")
    assert seen


# -- distinctness --------------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_almost_no_two_boards_are_alike(stype):
    found = [generate(stype, seed).notices for seed in range(1, 101)]
    boards_ = {tuple(sorted(n.text.en for n in b.items)) for b in found}
    assert len(boards_) >= 99
    texts = [n.text.en for b in found for n in b.items]
    assert len(set(texts)) >= 0.95 * len(texts)


def test_the_notices_of_a_world_are_not_repeated():
    texts = Counter(n.text.en for seed in range(1, 80) for n in world_town(seed).notices.items)
    total = sum(texts.values())
    assert sum(c - 1 for c in texts.values()) <= 0.05 * total


# -- the outputs ---------------------------------------------------------------------------------


def test_the_truths_are_for_the_game_master_only():
    for seed in range(1, 12):
        s = generate(T.CITY, seed)
        full = settlement_to_dict(s)["notices"]["items"]
        assert any("truth" in n for n in full)
        players = settlement_to_dict(s, players=True)["notices"]["items"]
        assert not any("truth" in n or "tie" in n for n in players)
        for language in (EN, ES):
            truths = [n.truth.get(language) for n in s.notices.items if n.truth]
            master = lore_text(s, language)
            assert all(t in master and t in settlement_full(s, language) for t in truths)
            for shown in (
                lore_text(s, language, players=True),
                settlement_full(s, language, players=True),
                *obsidian_files(s, [language], players=True).values(),
                *foundry_files(s, [language], players=True).values(),
            ):
                assert not any(t in shown for t in truths)


def test_every_format_shows_the_board():
    s = world_town(2)
    first = s.notices.items[0]
    for language in (EN, ES):
        full = settlement_full(s, language)
        assert nt.HEADING[language] in full and first.text.get(language) in full
        for files in (obsidian_files(s, [language]), foundry_files(s, [language])):
            assert any(first.title.get(language)[:12] in text for text in files.values())
    assert settlement_to_dict(s)["notices"]["items"][0]["title"]["en"] == first.title.en


def test_a_notice_links_to_who_posted_it():
    s = next(
        s
        for s in (generate(T.CITY, n) for n in range(1, 40))
        if any(n.poster_kind == "person" for n in s.notices.items)
    )
    n = next(n for n in s.notices.items if n.poster_kind == "person")
    person = next(p for p in s.society.people if p.id == n.poster_id)
    index = obsidian_files(s, [EN])
    home = next(text for name, text in index.items() if nt.HEADING[EN] in text)
    assert re.search(rf"\[\[[^\]]*{re.escape(person.name)}[^\]]*\]\]", home)


# -- Spanish -------------------------------------------------------------------------------------

ENGLISH = re.compile(r"\b(the|and|with|who|for sale|wanted|reward|ask for)\b", re.I)


def test_the_spanish_board_is_spanish():
    for s in boards():
        for n in s.notices.items:
            text = f"{n.title.es} {n.text.es} {n.deadline.es}"
            for name in [s.name, n.town, n.signed.es.split(",")[0]]:
                text = text.replace(name, "") if name else text
            for f in s.society.factions:
                text = text.replace(f.name.es, "")
            text = text.replace(n.signed.en.split(",")[0], "")
            assert not ENGLISH.search(text), (s.settlement_type, s.seed, n.key, text)
