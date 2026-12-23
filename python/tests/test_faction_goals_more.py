"""The faction goals and methods of content version 6: size, order and the rules of each text.

The texts are written in ``faction_goals_6`` and appended by ``faction_goals`` with
``added(6, ...)``: every kind has 10 goals and 10 methods in versions 1 to 5 and 60 of each in
version 6, the older ones are a prefix, and each new one is held to the rules:

* a goal is an infinitive and a method a gerund, both a phrase with no capital and no full stop,
  read after "wants to" / "Quiere" and after "works by" / "Actúa" without changing a word;
* no first person, no gendered pronoun, nothing the map may deny (``map_rules.CLAIMS``);
* every goal has a theme, and every theme is there often enough for a rivalry to find a match;
* the goals that a faction would not say in public are marked private, and a public faction
  never gets one;
* no near-duplicate of another option of the same kind, and English goals are unique (the theme
  of a faction is looked up by them).
"""

import dataclasses
import difflib
import itertools
import re
from collections import Counter

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType, content
from fantasy_lore.content import since, visible
from fantasy_lore.faction_goals import ALL_KINDS, GOALS, KINDS, METHODS, PRIVATE, public_goals
from fantasy_lore.faction_lore import _clause_es, factions_master, factions_section
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.map_rules import CLAIMS

THEMES = {"money", "land", "faith", "order", "secrets", "folk"}
OLD, NEW = 10, 50
TOTAL = OLD + NEW
# Goals that a hidden faction of these kinds has often (1 in 5), and the least of the others
MANY_PRIVATE = {"merchants", "criminal", "household", "court"}
EN_PERSON = re.compile(r"\b(i|we|my|our|me|us|you|your|he|she|his|her|hers|him)\b", re.IGNORECASE)
ES_PERSON = re.compile(
    r"\b(yo|nosotros|nosotras|mi|mis|nuestro|nuestra|nuestros|nuestras|tú|usted|él|ella|"
    r"juntos|juntas|solos|solas)\b"
)
SIMILAR = 0.8  # the English of two options of a kind never read as alike as this
# Spanish gerunds of a method and infinitives of a goal
ES_GERUND = re.compile(
    r"^[a-zñáéíóú]+(ando|iendo|yendo|endo|ándo|iéndo|éndo)(se|le|lo|la|les|los|las|me|nos)?\b"
)
ES_INFINITIVE = re.compile(r"^[a-zñáéíóú]+(ar|er|ir|ír|ér|ár)(se)?\b")


def new_goals(kind: str) -> list[tuple[int, tuple[str, str, str]]]:
    return [(i, g) for i, g in enumerate(GOALS[kind]) if since(g) == 6]


def new_methods(kind: str) -> list[tuple[int, tuple[str, str]]]:
    return [(i, m) for i, m in enumerate(METHODS[kind]) if since(m) == 6]


# -- size and order ------------------------------------------------------------------------------


def test_the_content_version_is_at_least_six():
    assert content.CONTENT_VERSION >= 6


def test_there_are_fourteen_kinds():
    assert len(KINDS) == 14 and set(GOALS) == set(METHODS) == set(ALL_KINDS)


@pytest.mark.parametrize("kind", KINDS)
def test_each_kind_has_sixty_in_version_six_and_ten_in_the_others(kind):
    for pool in (GOALS[kind], METHODS[kind]):
        assert len(pool) == TOTAL
        assert [since(o) for o in pool] == [1] * OLD + [
            6
        ] * NEW  # append only: a version is a prefix
        for version in (1, 2, 3, 4, 5):
            assert visible(pool, version) == pool[:OLD]
        assert visible(pool, 6) == pool


# -- the rules of a text -------------------------------------------------------------------------


def _forms(text: str, where: object) -> None:
    assert text == text.strip() and "  " not in text, where
    assert text and not text.endswith(".") and not text[0].isupper(), where
    assert not re.search(r"[|{}\[\]<>]|\d", text), where


@pytest.mark.parametrize("kind", KINDS)
def test_a_new_goal_is_an_infinitive_phrase_with_a_theme(kind):
    for index, (theme, en, es) in new_goals(kind):
        where = (kind, index, en)
        assert theme in THEMES, where
        for text in (en, es):
            _forms(text, where)
        assert en != es and len(en.split()) >= 4 and len(en.split()) <= 17, where
        assert not EN_PERSON.search(en), where
        assert not ES_PERSON.search(es), where
        assert ES_INFINITIVE.match(es), where
        assert not es.startswith(("que ", "para ")), where


@pytest.mark.parametrize("kind", KINDS)
def test_a_new_method_is_a_gerund_phrase(kind):
    for index, (en, es) in new_methods(kind):
        where = (kind, index, en)
        for text in (en, es):
            _forms(text, where)
        assert en != es and len(en.split()) >= 3 and len(en.split()) <= 20, where
        assert not EN_PERSON.search(en), where
        assert not ES_PERSON.search(es), where
        assert re.match(r"^[a-z]+ing\b", en), where
        assert ES_GERUND.match(es), where


def test_no_new_goal_or_method_claims_what_the_map_may_deny():
    for kind in KINDS:
        texts = [en for _, (_, en, _) in new_goals(kind)] + [en for _, (en, _) in new_methods(kind)]
        for en in texts:
            for name, claim in CLAIMS.items():
                assert not claim.search(en), (kind, name, en)


@pytest.mark.parametrize("kind", KINDS)
def test_every_theme_is_there_often_enough_in_the_new_goals(kind):
    themes = Counter(g[0] for _, g in new_goals(kind))
    assert set(themes) == THEMES, (kind, themes)
    assert min(themes.values()) >= 4, (kind, themes)
    # and in all of them: a rivalry between two factions of this kind needs a match
    assert min(Counter(g[0] for g in GOALS[kind]).values()) >= 4


@pytest.mark.parametrize("kind", KINDS)
def test_private_goals_are_marked_and_the_public_ones_stay_many(kind):
    private = PRIVATE[kind]
    assert all(0 <= i < TOTAL for i in private)
    assert private >= PRIVATE_OLD.get(
        kind, set()
    )  # the private goals of version 1 are still private
    new_private = [i for i in private if i >= OLD]
    if kind in MANY_PRIVATE:
        assert 8 <= len(new_private) <= 12, (kind, len(new_private))
    else:
        assert 2 <= len(new_private) <= 6, (kind, len(new_private))
    assert len(public_goals(kind)) == TOTAL - len(private)  # in the version 6 draw
    assert TOTAL - len(private) >= 38


PRIVATE_OLD = {
    "guild": {6},
    "merchants": {0, 4, 5, 7},
    "temple": {7},
    "criminal": {3, 5, 7, 8},
    "guard": {5, 9},
    "scholars": {4},
    "veterans": {4},
    "household": {2, 8, 9},
    "court": {2, 4},
}


def test_the_private_goals_of_version_one_are_not_moved():
    for kind in KINDS:
        assert {i for i in PRIVATE[kind] if i < OLD} == PRIVATE_OLD.get(kind, set())


# -- no repetition -------------------------------------------------------------------------------


@pytest.mark.parametrize("kind", KINDS)
def test_english_goals_and_methods_are_unique_in_a_kind(kind):
    # the theme of a faction is found by the English text of its goal
    assert len({g[1] for g in GOALS[kind]}) == TOTAL
    assert len({g[2] for g in GOALS[kind]}) == TOTAL
    assert len({m[0] for m in METHODS[kind]}) == TOTAL
    assert len({m[1] for m in METHODS[kind]}) == TOTAL


@pytest.mark.parametrize("kind", KINDS)
def test_no_two_goals_or_methods_of_a_kind_are_alike(kind):
    for pool, column in ((GOALS[kind], 1), (METHODS[kind], 0)):
        for (i, a), (j, b) in itertools.combinations(enumerate(pool), 2):
            if i < OLD and j < OLD:  # version 1 is not edited
                continue
            matcher = difflib.SequenceMatcher(None, a[column], b[column])
            assert matcher.quick_ratio() < SIMILAR or matcher.ratio() < SIMILAR, (kind, i, j)


@pytest.mark.parametrize("kind", KINDS)
def test_a_frame_is_not_used_again_and_again(kind):
    goals = [g[1] for _, g in new_goals(kind)]
    frames = Counter(" ".join(en.split()[:2]) for en in goals)
    assert max(frames.values()) <= 8, frames.most_common(3)
    methods = [m[0] for _, m in new_methods(kind)]
    frames = Counter(m.split()[0] for m in methods)
    assert max(frames.values()) <= 8, frames.most_common(3)


# -- in the text ---------------------------------------------------------------------------------


def _with_public_faction():
    for seed in range(1, 80):
        s = SYSTEM.generate_settlement(SettlementType.CITY, seed=seed)
        if any(f.public for f in s.society.factions):
            return s
    raise AssertionError("no city with a public faction")


def test_every_new_goal_and_method_renders_in_both_languages():
    s = _with_public_faction()
    base = next(f for f in s.society.factions if f.public)
    for kind in KINDS:
        for (_, (_, en, es)), (_, (m_en, m_es)) in zip(
            new_goals(kind), new_methods(kind), strict=True
        ):
            faction = dataclasses.replace(
                base, kind=kind, goal=LocalizedText(en, es), method=LocalizedText(m_en, m_es)
            )
            probe = dataclasses.replace(
                s, society=dataclasses.replace(s.society, factions=[faction], relations=[])
            )
            for language, goal, method in (
                (Language.EN, en, m_en),
                (Language.ES, _clause_es(es), m_es),
            ):
                section = factions_section(probe, language)
                assert goal in section, (kind, language, goal)
                master = factions_master(probe, language)
                assert method in master and goal not in method, (kind, language, method)
                for text in (section, master):
                    assert "  " not in text and " ," not in text and " ." not in text
                    assert "<" not in text and "{" not in text


# -- in a settlement -----------------------------------------------------------------------------

CASES = [(t, seed) for t in SettlementType for seed in range(1, 41)]


def _index(pool, text: str, column: int) -> int:
    return [o[column] for o in pool].index(text)


def test_content_five_draws_only_the_first_ten_and_content_six_draws_new_ones():
    old = new = hidden_private = 0
    for stype, seed in CASES:
        for version in (5, 6):
            s = SYSTEM.generate_settlement(stype, seed=seed, content=version)
            for f in s.society.factions:
                goal = _index(GOALS[f.kind], f.goal.en, 1)
                method = _index(METHODS[f.kind], f.method.en, 0)
                if version == 5:
                    assert goal < OLD and method < OLD, (stype, seed, f.kind)
                else:
                    new += (goal >= OLD) + (method >= OLD)
                    old += (goal < OLD) + (method < OLD)
                    if f.public:
                        assert goal not in PRIVATE[f.kind], (stype, seed, f.goal.en)
                    elif goal in PRIVATE[f.kind]:
                        hidden_private += 1
    assert new > 4 * old  # most of the goals and methods of a settlement are new ones
    assert hidden_private  # and a hidden faction does get a private goal now and then


def test_the_theme_of_every_faction_is_found_and_rivals_share_one():
    from fantasy_lore.society_relations import theme_of

    rivals = 0
    for stype, seed in CASES:
        s = SYSTEM.generate_settlement(stype, seed=seed)
        factions = {f.id: f for f in s.society.factions}
        for f in factions.values():
            assert theme_of(f) in THEMES
        for r in s.society.relations:
            if r.kind == "rivalry" and r.source_type == r.target_type == "faction":
                rivals += 1
                assert theme_of(factions[r.source]) == theme_of(factions[r.target])
    assert rivals
