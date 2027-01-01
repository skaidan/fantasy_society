"""The reasons for a head of household who lives alone (``society.family.ALONE_REASONS``).

The rules that every reason keeps (both languages, gender marks, family words only at an age that
fits) are those of ``tests/test_society_text.py``, which reads the whole list.
"""

import pytest

from fantasy_lore.society.build import agree_pair
from fantasy_lore.society.family import ALONE_REASONS


def test_there_are_thirty_reasons():
    assert len(ALONE_REASONS) == 30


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
