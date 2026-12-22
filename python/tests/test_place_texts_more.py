"""Content version 8: many more traits and stories of the notable places."""

import difflib
import re

import pytest
from test_notable_places import FORBIDDEN_EN, FORBIDDEN_ES

from fantasy_lore import EnclaveGenerator, SettlementType, places
from fantasy_lore.content import since
from fantasy_lore.places_text import STORIES, TRAITS
from fantasy_lore.places_text_8 import STORIES_8, TRAITS_8

SYSTEM = EnclaveGenerator()
FAMILIES = sorted(TRAITS)
V1 = {"tavern": 12, "inn": 12, "smith": 12, "healer": 12, "temple": 12, "shrine": 12}
# the version-1 lists are a prefix of every pool; the rest are the version-8 texts
POOLS = [("trait", TRAITS, TRAITS_8), ("story", STORIES, STORIES_8)]

# words that would say something about the household of the keeper (how many live there, a
# spouse, children or kin, or that the keeper lives alone) and the gendered forms for people
HOUSEHOLD_EN = re.compile(
    r"\b(wife|husband|spouse|children|kids?|sons?|daughters?|mother|father|"
    r"brothers?|sisters?|siblings?|parents?|famil(y|ies)|households?|kin|relatives?|heirs?|"
    r"widows?|orphans?|alone|owners|keepers|innkeepers|smiths|healers|priests)\b",
    re.I,
)
HOUSEHOLD_ES = re.compile(
    r"\b(espos[oa]s?|cónyuges?|hij[oa]s?|famili[ao]s?|madres?|padres?|herman[oa]s?|abuel[oa]s?|"
    r"viud[oa]s?|herederos?|herederas?|parientes?|huérfan[oa]s?|dueños|dueñas|viv(?:e|en|ir|ía|ían) sol[oa]s?|a solas)\b",
    re.I,
)


def _new(kind_pool, family):
    pool = kind_pool[family]
    return [pair for pair in pool if since(pair) == 8]


def test_every_family_has_many_more_traits_and_stories_in_version_8():
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            assert len(pool[family]) >= 8 + 25, family
            assert len(_new(pool, family)) >= 25, family


def test_the_older_texts_come_first_and_the_new_ones_are_marked():
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            marks = [since(pair) for pair in pool[family]]
            assert marks == sorted(marks), family
            assert set(marks) == {1, 8}, family
            assert marks.count(1) == V1.get(family, 8), family


def test_the_new_texts_have_the_shape_of_the_old_ones():
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            for en, es in _new(pool, family):
                for text in (en, es):
                    assert text[0].isupper() or text[0] in "¿¡", text
                    assert text.endswith((".", "?", "!")), text
                    assert len(re.findall(r"[.!?](?:\s|$)", text)) <= 3, text
                    assert "{" not in text and "|" not in text and "  " not in text, text
                assert len(en) <= 190, en


def test_the_new_texts_state_nothing_about_the_settlement():
    pattern_en = re.compile(rf"\b({FORBIDDEN_EN})\b", re.I)
    pattern_es = re.compile(rf"\b({FORBIDDEN_ES})\b", re.I)
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            for en, es in _new(pool, family):
                assert not pattern_en.search(en), (family, en)
                assert not pattern_es.search(es), (family, es)


def test_the_new_texts_say_nothing_about_the_household_of_the_keeper():
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            for en, es in _new(pool, family):
                assert not HOUSEHOLD_EN.search(en), (family, en)
                assert not HOUSEHOLD_ES.search(es), (family, es)


def test_the_new_texts_have_no_gender_marks():
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            for en, es in _new(pool, family):
                assert "{" not in es and "{" not in en, (family, es)


def test_no_text_repeats_or_is_nearly_the_same_as_another():
    for family in FAMILIES:
        for _kind, pool, _block in POOLS:
            texts = [en.lower() for en, _es in pool[family]]
            assert len(set(texts)) == len(texts), family
            spanish = [es.lower() for _en, es in pool[family]]
            assert len(set(spanish)) == len(spanish), family
            for i, a in enumerate(texts):
                for b in texts[i + 1 :]:
                    assert difflib.SequenceMatcher(None, a, b).quick_ratio() < 0.95 or (
                        difflib.SequenceMatcher(None, a, b).ratio() < 0.8
                    ), (family, a, b)


@pytest.mark.parametrize("stype", list(SettlementType))
def test_content_7_draws_only_the_old_texts_and_content_8_may_draw_the_new(stype):
    drawn_new = 0
    for seed in range(1, 60):
        for content in (7, 8):
            s = SYSTEM.generate_settlement(stype, seed=seed, content=content)
            for p in s.notable_places:
                family = places.family_of(p.kind)
                for kind, pool, _block in POOLS:
                    text = getattr(p, kind)
                    pair = (text.en, text.es)
                    assert pair in pool[family]
                    is_old = pair in pool[family][: V1.get(family, 8)]
                    if content == 7:
                        assert is_old, (family, kind, text.en)
                    elif not is_old:
                        drawn_new += 1
    assert drawn_new
