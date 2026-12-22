"""The reasons of content version 7 for a head of household who lives alone.

They are appended to ``society_family.ALONE_REASONS`` with ``added(7, ...)``; the rules that
every reason keeps (both languages, gender marks, family words only at an age that fits) are
those of ``tests/test_society_text.py``, which reads the whole list.
"""

import random

import pytest

from fantasy_lore.content import since, using_content, visible
from fantasy_lore.society import agree_pair
from fantasy_lore.society_family import ALONE_REASONS, alone_reason


def test_version_seven_has_thirty_reasons_and_the_old_six_come_first():
    assert len(ALONE_REASONS) == 30
    assert [since(r) for r in ALONE_REASONS[:6]] == [1] * 6
    assert all(since(r) == 7 for r in ALONE_REASONS[6:])
    with using_content(6):
        assert len(visible(ALONE_REASONS)) == 6
    with using_content(7):
        assert len(visible(ALONE_REASONS)) == 30


def test_the_new_reasons_are_unique_and_varied_in_age():
    en = [r.en for _, _, r in ALONE_REASONS]
    es = [r.es for _, _, r in ALONE_REASONS]
    assert len(set(en)) == len(en) and len(set(es)) == len(es)
    assert {kind for _, kind, _ in ALONE_REASONS} == {"any", "worship"}
    assert min(age for age, _, _ in ALONE_REASONS) <= 18


@pytest.mark.parametrize("gender", ["m", "f"])
def test_every_new_reason_renders_in_both_genders(gender):
    for age, _, reason in ALONE_REASONS[6:]:
        assert age >= 18
        out = agree_pair(reason, gender)
        for text in (out.en, out.es):
            assert not any(mark in text for mark in "{}|"), text
            assert text[0].islower() and not text.endswith(".")


def test_version_six_never_draws_a_new_reason_and_version_seven_does():
    new = {r.en for _, _, r in ALONE_REASONS[6:]}
    rng = random.Random(7)
    with using_content(6):
        assert not any(alone_reason(60, True, rng).en in new for _ in range(200))
    with using_content(7):
        assert any(alone_reason(60, True, rng).en in new for _ in range(200))
