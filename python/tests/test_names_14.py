"""Content version 14: many more given names and surnames (``docs/LORE_VARIANTS.md``, step 10).

The names are plain strings and cannot carry ``added(...)``, so the new ones are the tuples
``FEMININE_14``, ``MASCULINE_14`` and ``SURNAMES_14`` and ``pool_for`` gives the pool a version
sees. The rules of a name are the same as for the old ones (``society_names``); on top of them a
new name is at least two letters away from every other name, old or new.
"""

import itertools
import re

import pytest
from test_society_text import KNOWN, SHAPE

from fantasy_lore import EnclaveGenerator, SettlementType, content, names
from fantasy_lore.society_names import (
    FEMININE,
    FEMININE_14,
    MASCULINE,
    MASCULINE_14,
    NAMES_FROM,
    REJECTED,
    SURNAMES,
    SURNAMES_14,
    pool_for,
)

NEW = (FEMININE_14, MASCULINE_14, SURNAMES_14)
GIVEN = (*FEMININE, *MASCULINE, *FEMININE_14, *MASCULINE_14)
EVERYTHING = (*GIVEN, *SURNAMES, *SURNAMES_14)


def one_edit_apart(a: str, b: str) -> bool:
    """True when ``a`` and ``b`` are equal or differ by one letter (changed, added or removed)."""
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b, strict=True)) == 1
    short, long = sorted((a, b), key=len)
    i = 0
    while i < len(short) and short[i] == long[i]:
        i += 1
    return short[i:] == long[i + 1 :]


def test_the_new_pools_have_the_size_the_design_asks_for():
    assert (len(FEMININE_14), len(MASCULINE_14), len(SURNAMES_14)) == (171, 171, 400)
    assert len(FEMININE) + len(FEMININE_14) + len(MASCULINE) + len(MASCULINE_14) == 600
    assert len(SURNAMES) + len(SURNAMES_14) == 600


def test_version_one_names_are_the_ones_of_the_first_release():
    assert (len(FEMININE), len(MASCULINE), len(SURNAMES)) == (131, 127, 200)
    assert FEMININE[:3] == ("Adrel", "Aldis", "Alenne") and SURNAMES[-1] == "Ivanmar"


def test_new_names_follow_the_rules_of_the_old_ones():
    for name in (n for pool in NEW for n in pool):
        assert SHAPE.match(name), name
        low = name.lower()
        assert low not in KNOWN, name
        assert not any(bad in low for bad in ("w", "th", "sh", "ph", "gh", "ck", "kn")), name
        assert not any(bad in low for bad in REJECTED), name
        assert not re.search(r"(.)\1\1|[^aeiouy]{4}", low), name


def test_no_name_is_in_two_pools_or_a_place_root_or_a_letter_from_another():
    assert len(EVERYTHING) == len(set(EVERYTHING))
    assert len({n.lower() for n in EVERYTHING}) == len(EVERYTHING)
    roots = set(names._ALL_STEMS)
    assert not roots & {n.lower() for pool in NEW for n in pool}
    for kind in (GIVEN, (*SURNAMES, *SURNAMES_14)):
        new = {n for pool in NEW for n in pool}
        for a, b in itertools.combinations(sorted(kind), 2):
            if a in new or b in new:
                assert not one_edit_apart(a.lower(), b.lower()), (a, b)


def test_a_new_surname_is_two_letters_from_every_given_name_and_the_other_way_round():
    surnames = [n.lower() for n in (*SURNAMES, *SURNAMES_14)]
    for name in (n for pool in (FEMININE_14, MASCULINE_14) for n in pool):
        assert not any(one_edit_apart(name.lower(), s) for s in surnames), name
    given = [n.lower() for n in GIVEN]
    for name in SURNAMES_14:
        assert not any(one_edit_apart(name.lower(), g) for g in given), name


def test_new_names_read_feminine_and_masculine_like_the_old_ones():
    assert sum(n.endswith(("a", "e")) for n in FEMININE_14) >= 0.9 * len(FEMININE_14)
    assert not any(n.endswith("a") for n in MASCULINE_14)
    # the first letters and the endings are spread, so the new names do not all look alike
    for pool in NEW:
        assert len({n[0] for n in pool}) >= 18
        ends = [n[-3:] for n in pool]
        assert max(ends.count(e) for e in set(ends)) <= len(pool) * 0.1, pool[0]


def test_a_version_sees_the_old_pool_below_fourteen_and_both_from_fourteen():
    assert NAMES_FROM == 14
    for old, new in zip((FEMININE, MASCULINE, SURNAMES), NEW, strict=True):
        for version in range(1, 14):
            assert pool_for(old, new, version) is old
        assert pool_for(old, new, 14) == old + new
        assert pool_for(old, new, 14)[: len(old)] == old  # what an older version sees is a prefix


def people_names(settlement):
    given, surnames = set(), set()
    for family in settlement.society.families:
        surnames.add(family.surname)
        given.update(m.name.split()[0] for m in family.members)
    given.update(p.name.split()[0] for p in settlement.society.people)
    return given, surnames


@pytest.mark.parametrize("version", [1, 5, 13])
def test_an_older_version_draws_only_the_old_names(version):
    system = EnclaveGenerator()
    old_given = {*FEMININE, *MASCULINE}
    for seed in range(1, 25):
        for kind in (SettlementType.CITY, SettlementType.CAPITAL):
            given, surnames = people_names(
                system.generate_settlement(kind, seed=seed, content=version)
            )
            assert given <= old_given and surnames <= set(SURNAMES), (version, kind, seed)


def test_a_large_settlement_of_version_fourteen_draws_new_names():
    system = EnclaveGenerator()
    new_given, new_surnames = set(), set()
    for seed in range(1, 25):
        settlement = system.generate_settlement(SettlementType.CAPITAL, seed=seed, content=14)
        assert settlement.content == 14
        given, surnames = people_names(settlement)
        assert given <= {*GIVEN} and surnames <= {*SURNAMES, *SURNAMES_14}
        new_given |= given & {*FEMININE_14, *MASCULINE_14}
        new_surnames |= surnames & set(SURNAMES_14)
    assert len(new_given) > 100 and len(new_surnames) > 40


def test_the_latest_version_is_the_one_with_the_new_names():
    assert content.CONTENT_VERSION >= NAMES_FROM
    system = EnclaveGenerator()
    old = system.generate_settlement(SettlementType.CITY, seed=7, content=13)
    new = system.generate_settlement(SettlementType.CITY, seed=7)
    assert people_names(old) != people_names(new)
    assert all(
        n.split()[0] in {*FEMININE, *MASCULINE} for n in (p.name for p in old.society.people)
    )
