"""The many more given names and surnames (``docs/LORE_VARIANTS.md``).

``FEMININE_14``, ``MASCULINE_14`` and ``SURNAMES_14`` follow the rules of a name
(``society.names``); on top of them each is at least two letters away from every other name.
"""

import itertools
import re

from test_society_text import KNOWN, SHAPE

from fantasy_lore import EnclaveGenerator, SettlementType, names
from fantasy_lore.society.names import (
    FEMININE,
    FEMININE_14,
    MASCULINE,
    MASCULINE_14,
    REJECTED,
    SURNAMES,
    SURNAMES_14,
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


def people_names(settlement):
    given, surnames = set(), set()
    for family in settlement.society.families:
        surnames.add(family.surname)
        given.update(m.name.split()[0] for m in family.members)
    given.update(p.name.split()[0] for p in settlement.society.people)
    return given, surnames


def test_large_settlements_draw_the_newer_names():
    system = EnclaveGenerator()
    new_given, new_surnames = set(), set()
    for seed in range(1, 25):
        settlement = system.generate_settlement(SettlementType.CAPITAL, seed=seed)
        given, surnames = people_names(settlement)
        assert given <= {*GIVEN} and surnames <= {*SURNAMES, *SURNAMES_14}
        new_given |= given & {*FEMININE_14, *MASCULINE_14}
        new_surnames |= surnames & set(SURNAMES_14)
    assert len(new_given) > 100 and len(new_surnames) > 40
