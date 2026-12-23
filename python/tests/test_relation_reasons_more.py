"""The relation reasons of content version 5: size, order and the rules of each text.

The reasons are written in ``relation_reasons_5`` and appended by ``relation_reasons`` with
``added_pairs(5, ...)``: every (kind, pair) list has 8 reasons in versions 1 to 4 and 40 in
version 5, the version-1 reasons are a prefix, and each new reason is held to the rules:

* a whole sentence that starts with a slot or a capital word, ends in a full stop and names both
  ends (``<a>`` and ``<b>``, with the forms of a faction only where the end is a faction);
* the gender of a person shows only in a mark: ``{m|f}`` for the source, ``[m|f]`` for the
  target, and never one for a faction; a person's name is the only other way to name them;
* nothing the map may deny (``map_rules.CLAIMS``);
* no near-duplicate of another reason of the same list, and no frame used again and again.
"""

import difflib
import itertools
import re
from collections import Counter

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType, content
from fantasy_lore.content import since, visible
from fantasy_lore.i18n import LocalizedText
from fantasy_lore.map_rules import CLAIMS
from fantasy_lore.models import Faction, Person
from fantasy_lore.relation_reasons import PAIRS, REASONS
from fantasy_lore.relation_render import render_reason

KEYS = [(kind, pair) for kind, pairs in PAIRS.items() for pair in pairs]
NEW = 32
TOTAL = 40
MARK = re.compile(r"\{[^{}]*\}|\[[^\[\]]*\]")
# A pronoun or a possessive of a person's gender, which must sit inside a mark
EN_GENDERED = re.compile(r"\b(he|she|his|her|hers|him|himself|herself)\b", re.IGNORECASE)
# Spanish words that carry a person's gender and have no neutral form
ES_GENDERED = re.compile(r"\b(él|ella|juntos|juntas|solos|solas)\b")
# Spanish "the other" for a person: generic masculine, so "la otra persona" is written instead
ES_OTHER = re.compile(r"\b(el otro|al otro|del otro|ninguno|los dos|uno al otro)\b")
SIMILAR = 0.8  # the English of two reasons of a list never read as alike as this
# What a frame of the first words may be repeated, and "ever since" at most twice a list
FRAME_WORDS, FRAME_MAX, SINCE_MAX = 4, 8, 3


def person(name: str, gender: str) -> Person:
    return Person(
        id=name, name=name, gender=gender, age=30, family="f", profession=LocalizedText("x", "x"),
        role="keeper", trait=LocalizedText("x", "x"), motivation=LocalizedText("x", "x"),
        secret=LocalizedText("x", "x"),
    )  # fmt: skip


def faction() -> Faction:
    return Faction(
        id="faction-x", kind="guild", name=LocalizedText("The Grey Ledger", "El Libro Gris"),
        leader="a", members=[], goal=LocalizedText("x", "x"), method=LocalizedText("x", "x"),
    )  # fmt: skip


def ends(pair: str, ga: str, gb: str) -> tuple[Person | Faction, Person | Faction]:
    source = person("Aria", ga) if pair[0] == "p" else faction()
    target = person("Bram", gb) if pair[1] == "p" else faction()
    return source, target


def new_reasons(kind: str, pair: str) -> list[tuple[int, tuple[str, str]]]:
    return [(i, r) for i, r in enumerate(REASONS[kind, pair]) if since(r) == 5]


# -- size and order ------------------------------------------------------------------------------


def test_the_content_version_is_at_least_five():
    assert content.CONTENT_VERSION >= 5


@pytest.mark.parametrize(("kind", "pair"), KEYS)
def test_each_list_has_forty_reasons_in_version_five_and_eight_in_the_others(kind, pair):
    reasons = REASONS[kind, pair]
    assert len(reasons) == TOTAL
    versions = [since(r) for r in reasons]
    assert versions == [1] * 8 + [5] * NEW  # append only: what a version sees is a prefix
    for version in (1, 2, 3, 4):
        assert visible(reasons, version) == reasons[:8]
    assert visible(reasons, 5) == reasons


def test_every_pair_of_every_kind_has_a_list():
    assert set(REASONS) == set(KEYS) and len(KEYS) == 18


# -- the rules of a text -------------------------------------------------------------------------


@pytest.mark.parametrize(("kind", "pair"), KEYS)
def test_a_new_reason_is_a_sentence_that_names_both_ends(kind, pair):
    for index, reason in new_reasons(kind, pair):
        for text in reason:
            where = (kind, pair, index, text)
            assert text == text.strip() and "  " not in text, where
            assert text.endswith(".") and not text.endswith(".."), where
            assert text.startswith(("<a>", "<b>")) or text[0].isupper(), where
            for slot, end in (("a", pair[0]), ("b", pair[1])):
                assert re.search(rf"<{slot}(_l|_de|_a)?>", text), where
                if end == "p":  # a person has no forms of a faction's name
                    assert f"<{slot}_" not in text, where
            assert "<" not in re.sub(r"<[ab](_l|_de|_a)?>", "", text), where
        en, es = reason
        assert en != es


@pytest.mark.parametrize(("kind", "pair"), KEYS)
def test_gender_marks_are_only_for_people_and_every_gendered_word_has_one(kind, pair):
    for index, (en, es) in new_reasons(kind, pair):
        where = (kind, pair, index)
        for text in (en, es):
            if pair[0] == "f":  # a faction has no gender
                assert "{" not in text, (where, text)
            if pair[1] == "f":
                assert "[" not in text, (where, text)
            assert text.count("{") == text.count("}") and text.count("[") == text.count("]")
            for mark in MARK.findall(text):
                assert mark.count("|") == 1 and all(mark[1:-1].split("|")), (where, mark)
        assert not EN_GENDERED.search(MARK.sub("", en)), (where, en)
        assert not ES_GENDERED.search(MARK.sub("", es)), (where, es)
        if pair[0] == "p" and pair[1] == "p":
            assert not ES_OTHER.search(MARK.sub("", es)), (where, es)


@pytest.mark.parametrize(("kind", "pair"), KEYS)
def test_every_new_reason_renders_for_all_genders(kind, pair):
    ga = "fm" if pair[0] == "p" else "m"
    gb = "fm" if pair[1] == "p" else "m"
    for index, (en, es) in new_reasons(kind, pair):
        seen = {}
        for a, b in itertools.product(ga, gb):
            source, target = ends(pair, a, b)
            out = render_reason(kind, pair, index, source, target)
            seen[a, b] = out
            for text in (out.en, out.es):
                for bad in "<>{}[]|":
                    assert bad not in text, (kind, pair, index, text)
                assert text[0].isupper() and text.endswith(".")
                assert "  " not in text and " ," not in text and " ." not in text
                if pair[0] == "p":
                    assert "Aria" in text
                if pair[1] == "p":
                    assert "Bram" in text
                if "f" in pair:
                    assert "Grey Ledger" in text or "Libro Gris" in text
        if "{" in en + es:  # the gender of the source changes the text
            assert seen["f", gb[0]] != seen["m", gb[0]], (kind, pair, index)
        if "[" in en + es:
            assert seen[ga[0], "f"] != seen[ga[0], "m"], (kind, pair, index)


def test_no_new_reason_claims_what_the_map_may_deny():
    for kind, pair in KEYS:
        for index, (en, _) in new_reasons(kind, pair):
            for name, claim in CLAIMS.items():
                assert not claim.search(en), (kind, pair, index, name, en)


# -- no repetition -------------------------------------------------------------------------------


@pytest.mark.parametrize(("kind", "pair"), KEYS)
def test_no_two_reasons_of_a_list_are_alike(kind, pair):
    reasons = REASONS[kind, pair]
    assert len({en for en, _ in reasons}) == TOTAL and len({es for _, es in reasons}) == TOTAL
    for (i, (a, _)), (j, (b, _)) in itertools.combinations(enumerate(reasons), 2):
        if i < 8 and j < 8:  # version 1 is not edited
            continue
        matcher = difflib.SequenceMatcher(None, a, b)
        assert matcher.quick_ratio() < SIMILAR or matcher.ratio() < SIMILAR, (kind, pair, i, j)


@pytest.mark.parametrize(("kind", "pair"), KEYS)
def test_a_frame_is_not_used_again_and_again(kind, pair):
    reasons = [en for en, _ in REASONS[kind, pair]]
    frames = Counter(" ".join(re.sub(r"<[^>]*>", "X", en).split()[:FRAME_WORDS]) for en in reasons)
    assert max(frames.values()) <= FRAME_MAX, frames.most_common(3)
    assert sum(1 for en in reasons if "ever since" in en) <= SINCE_MAX


# -- in a settlement -----------------------------------------------------------------------------


def _indexes(s, relation) -> list[int]:
    """The indexes of the reasons of the list of ``relation`` that read as its reason."""
    people = {p.id: p for p in s.society.people}
    factions = {f.id: f for f in s.society.factions}
    source = (people if relation.source_type == "person" else factions)[relation.source]
    target = (people if relation.target_type == "person" else factions)[relation.target]
    pair = ("p" if relation.source_type == "person" else "f") + (
        "p" if relation.target_type == "person" else "f"
    )
    # the reasons are read as the version of the settlement reads them (the Spanish of version 15
    # agrees with the names of the factions)
    with content.using_content(s.content):
        return [
            i
            for i in range(len(REASONS[relation.kind, pair]))
            if render_reason(relation.kind, pair, i, source, target) == relation.reason
        ]


CASES = [(t, seed) for t in SettlementType for seed in (3, 11, 42, 97)]


def test_content_four_draws_only_the_first_eight_and_content_five_draws_new_ones():
    old, new, total = 0, 0, 0
    for stype, seed in CASES:
        for version in (4, 5):
            s = SYSTEM.generate_settlement(stype, seed=seed, content=version)
            for r in s.society.relations:
                found = _indexes(s, r)
                assert found, (stype, seed, r.reason.en)
                total += 1
                if version == 4:
                    assert min(found) < 8 and max(found) < 8, (stype, seed, r.reason.en)
                elif min(found) >= 8:
                    new += 1
                else:
                    old += 1
    assert total and new > old  # most of the reasons of a settlement are new ones
