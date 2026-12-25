"""Content version 10: many more factions, 36 new kinds, and no "moderate" wealth in the text.

From version 10 a settlement has about twice as many factions (village 1 to 3 up to capital 10 to
14), more named people to lead them, and 36 more kinds of faction (``faction_goals.NEW_KINDS``).
The wealth of a district is told only when it is rich or poor. Versions 1 to 9 are untouched.
"""

import re
from collections import Counter

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType, content
from fantasy_lore.content import since, visible
from fantasy_lore.district_lore import tells_wealth
from fantasy_lore.faction_goals import ALL_KINDS, GOALS, KINDS, METHODS, NEW_KINDS, PRIVATE
from fantasy_lore.faction_lore import KIND_PHRASE
from fantasy_lore.faction_names import NAMES
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.society_factions import COUNTS, COUNTS_10
from fantasy_lore.society_factions_10 import ALWAYS_HIDDEN

TYPES = list(SettlementType)
THEMES = {"money", "land", "faith", "order", "secrets", "folk"}


def _settlements(version, seeds=range(1, 41)):
    return [
        SYSTEM.generate_settlement(t, seed=seed, content=version) for t in TYPES for seed in seeds
    ]


@pytest.fixture(scope="module")
def ten():
    return _settlements(10)


@pytest.fixture(scope="module")
def nine():
    return _settlements(9, range(1, 16))


def test_there_are_fifty_kinds_fourteen_old_and_thirty_six_new():
    assert len(KINDS) == 14 and len(NEW_KINDS) == 36 and len(ALL_KINDS) == 50
    assert set(GOALS) == set(METHODS) == set(NAMES) >= set(ALL_KINDS)
    assert set(NEW_KINDS) <= set(KIND_PHRASE[Language.EN]) & set(KIND_PHRASE[Language.ES])


def test_the_new_kinds_are_a_version_ten_option():
    for kind in NEW_KINDS:
        assert all(since(g) == 10 for g in GOALS[kind]), kind
        assert all(since(m) == 10 for m in METHODS[kind]), kind
        assert visible(GOALS[kind], 9) == []


@pytest.mark.parametrize("kind", NEW_KINDS)
def test_each_new_kind_has_the_texts_it_needs(kind):
    goals, methods, names = GOALS[kind], METHODS[kind], NAMES[kind]
    assert len(goals) >= 40 and len(methods) >= 40 and len(names) >= 40
    themes = Counter(g[0] for g in goals)
    assert set(themes) == THEMES and min(themes.values()) >= 5, themes
    assert len({g[1] for g in goals}) == len(goals) and len({m[0] for m in methods}) == len(methods)
    assert len({n[0] for n in names}) == len(names)
    private = PRIVATE[kind]
    public = len(goals) - len(private)
    assert public >= (0 if kind in ALWAYS_HIDDEN else 28), (kind, public)
    assert len(private) >= 6
    for en, es in names:
        assert en and es and en[0].isupper() and es[0].isupper() and "  " not in en + es
    en_phrase, es_phrase = KIND_PHRASE[Language.EN][kind], KIND_PHRASE[Language.ES][kind]
    assert en_phrase.split()[0] in ("a", "an") and es_phrase.split()[0] in ("un", "una")


def test_the_counts_of_version_ten_double_those_before():
    assert COUNTS_10[SettlementType.VILLAGE] == (1, 3)
    assert COUNTS_10[SettlementType.TRADING_POST] == (2, 4)
    assert COUNTS_10[SettlementType.FORTIFICATION] == (2, 4)
    assert COUNTS_10[SettlementType.VILLA] == (4, 6)
    assert COUNTS_10[SettlementType.CITY] == (6, 9)
    assert COUNTS_10[SettlementType.CAPITAL] == (10, 14)
    for t in TYPES:
        assert COUNTS_10[t][1] > COUNTS[t][1]


def test_a_settlement_has_the_factions_of_its_type_in_version_ten(ten):
    for s in ten:
        low, high = COUNTS_10[s.settlement_type]
        # a faction without a leader is dropped: never above the most, rarely below the least
        assert len(s.society.factions) <= high, (s.settlement_type, s.seed)
    for t in TYPES:
        counts = [len(s.society.factions) for s in ten if s.settlement_type is t]
        low, high = COUNTS_10[t]
        assert min(counts) >= max(1, low - 1) and max(counts) >= high - 1, (t, counts)


def test_versions_before_ten_have_the_old_counts_and_kinds(nine):
    for s in nine:
        low, high = COUNTS[s.settlement_type]
        assert len(s.society.factions) <= high
        assert {f.kind for f in s.society.factions} <= set(KINDS)


def test_every_new_kind_is_drawn_somewhere(ten):
    seen = {f.kind for s in ten for f in s.society.factions}
    for seed in range(41, 161):  # the next seeds, one at a time, until every new kind is seen
        if set(NEW_KINDS) <= seen:
            break
        seen |= {f.kind for s in _settlements(10, [seed]) for f in s.society.factions}
    assert set(NEW_KINDS) <= seen, set(NEW_KINDS) - seen


def test_every_faction_has_a_leader_and_nobody_leads_two(ten):
    for s in ten:
        people = {p.id for p in s.society.people}
        leaders = [f.leader for f in s.society.factions]
        assert set(leaders) <= people and len(set(leaders)) == len(leaders)
        member_of = Counter(m for f in s.society.factions for m in {f.leader, *f.members})
        assert max(member_of.values(), default=0) <= 2
        assert len({f.id for f in s.society.factions}) == len(s.society.factions)


def test_larger_settlements_have_more_people_in_version_ten(ten, nine):
    for t in (SettlementType.CITY, SettlementType.CAPITAL):
        new = [len(s.society.people) for s in ten if s.settlement_type is t]
        old = [len(s.society.people) for s in nine if s.settlement_type is t]
        assert sum(new) / len(new) > 1.5 * sum(old) / len(old)


def test_hidden_kinds_are_never_public_and_private_goals_stay_in_hidden_factions(ten):
    for s in ten:
        for f in s.society.factions:
            if f.kind in ALWAYS_HIDDEN:
                assert not f.public, f.kind
            if f.public:
                index = [g[1] for g in GOALS[f.kind]].index(f.goal.en)
                assert index not in PRIVATE[f.kind], (f.kind, f.goal.en)


def test_rival_house_only_with_a_noble_house(ten):
    for s in ten:
        kinds = [f.kind for f in s.society.factions]
        if "rival_house" in kinds:
            assert "noble" in kinds and any(f.standing == "noble" for f in s.society.families)


def test_the_text_of_every_new_kind_renders_in_both_languages(ten):
    shown = set()
    for s in ten:
        for language in Language:
            for players in (True, False):
                text = settlement_full(s, language, players=players)
                assert "{" not in text and "<" not in text
        shown |= {f.kind for f in s.society.factions}
    assert shown & set(NEW_KINDS)


def test_rivalries_can_form_between_new_kinds(ten):
    rivals = 0
    for s in ten:
        names = {f.id: f for f in s.society.factions}
        for r in s.society.relations:
            if r.kind == "rivalry" and r.source in names and r.target in names:
                rivals += 1
    assert rivals > 20


# -- wealth ----------------------------------------------------------------------------------


def _with_districts(version):
    out = []
    for t in (SettlementType.CITY, SettlementType.CAPITAL):
        for seed in range(1, 31):
            s = SYSTEM.generate_settlement(t, seed=seed, content=version)
            if s.districts and any(d.character == "Moderate" for d in s.districts):
                out.append(s)
    return out


def test_moderate_wealth_is_not_told_in_version_ten():
    settlements = _with_districts(10)
    assert settlements
    for s in settlements:
        for language in Language:
            text = settlement_full(s, language)
            assert not re.search(r"modest means|medios modestos|, Moderate|carácter Moderad", text)


def test_moderate_wealth_is_still_told_in_version_nine():
    found = False
    for s in _with_districts(9):
        text = settlement_full(s, Language.EN)
        found |= bool(re.search(r", Moderate", text))
    assert found


def test_rich_and_poor_are_still_told_in_version_ten():
    assert tells_wealth("Rich") and tells_wealth("Poor")
    with content.using_content(10):
        assert not tells_wealth("Moderate")
    with content.using_content(9):
        assert tells_wealth("Moderate")
