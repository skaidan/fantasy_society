"""The general rumours of content version 4: size, order and the rules of each text.

The new variants and templates are written in ``hook_more_general``, ``hook_more_people``,
``hook_more_world``, ``hook_more_places``, ``hook_more_notable`` and ``hook_more_diplomacy``.
Versions 1 to 3 are untouched (their counts are pinned here); every variant and template of
version 4 is held to the rules of the design:

* a rumour and its truth in English and in Spanish, the truth of at least two sentences;
* the slots a text uses are the ones its template fills, and no Spanish text opens a sentence
  with a slot or puts one after "de", "a", "y" or "o" where the slot already carries its article;
* nothing that a template's condition does not guarantee (an inn, a temple, walls, the sea);
* no modern word, no real-world group, nothing sexual or cruel;
* no near-duplicate of another variant, of any version.
"""

import itertools
import re
from collections import Counter
from string import Formatter

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType, content, hooks
from fantasy_lore.content import since, visible
from fantasy_lore.hook_types import HookTemplate
from fantasy_lore.i18n import Language

CATALOG = hooks.CATALOG
V3_TEMPLATES = 104  # what content 3 sees (pinned: versions 1 to 3 are released)
V3_VARIANTS = 127
PLACE_SLOTS = {"place", "of_place", "in_place", "to_place"}
DISTRICT_SLOTS = {"poor", "rich", "empty", "twin"}


def new_variants() -> list[tuple[HookTemplate, int, tuple[str, str], tuple[str, str]]]:
    """Every variant of version 4 or later: (template, index, rumour, truth)."""
    return [
        (t, i, v.rumour, v.truth)
        for t in CATALOG
        for i, v in enumerate(t.variants)
        if since(v) > 3 or since(t) > 3
    ]


def fields(text: str) -> set[str]:
    return {name for _, name, _, _ in Formatter().parse(text) if name}


def allowed_slots(template: HookTemplate) -> set[str]:
    if template.place_family:
        return PLACE_SLOTS
    if template.key.startswith("dist_"):
        return DISTRICT_SLOTS
    if template.sources == ("world",) and template.slots is not None:
        return {"neighbour"}
    return set()


# -- size and order ------------------------------------------------------------------------------


def test_versions_one_to_three_are_where_they_were_and_version_four_adds_the_rest():
    assert content.CONTENT_VERSION >= 4
    assert len(visible(CATALOG, 3)) == V3_TEMPLATES
    assert sum(len(visible(t.variants, 3)) for t in visible(CATALOG, 3)) == V3_VARIANTS
    assert len(visible(CATALOG, 1)) <= V3_TEMPLATES
    fresh = [t for t in CATALOG if since(t) > 3]
    assert len(fresh) >= 50
    assert all(since(t) == 4 for t in fresh)
    total = sum(len(t.variants) for t in CATALOG)
    assert total >= 800, total
    assert len(new_variants()) == total - V3_VARIANTS  # every variant of a new template is new


def test_every_new_variant_carries_version_four_and_comes_after_the_old_ones():
    for template in CATALOG:
        versions = [since(v) for v in template.variants]
        assert versions == sorted(versions), template.key  # append only: a prefix per version
        assert set(versions) <= {1, 2, 3, 4}, template.key
        if since(template) > 3:
            assert set(versions) == {4}, template.key
    # the old content: each template of version 3 keeps all of its variants, in order
    assert all(since(v) <= 3 for t in visible(CATALOG, 3) for v in visible(t.variants, 3))


def test_content_three_and_content_one_do_not_see_a_new_variant():
    for version in (1, 2, 3):
        for template in visible(CATALOG, version):
            assert all(since(v) <= version for v in visible(template.variants, version))


def test_the_counts_per_module():
    from fantasy_lore import (
        hook_diplomacy,
        hook_general,
        hook_notable,
        hook_people,
        hook_places,
        hook_world,
    )

    floor = {
        hook_general.GENERAL: 170,
        hook_people.PEOPLE: 140,
        hook_world.WORLD: 220,
        hook_places.PLACES: 110,
        hook_notable.NOTABLE: 95,
        hook_diplomacy.DIPLOMACY: 40,
    }
    for module, minimum in floor.items():
        assert sum(len(t.variants) for t in module) >= minimum


# -- shape of each text --------------------------------------------------------------------------


def test_a_new_variant_has_both_languages_and_a_truth_of_two_sentences():
    for template, i, rumour, truth in new_variants():
        where = (template.key, i)
        for pair in (rumour, truth):
            en, es = pair
            assert en.strip() == en and es.strip() == es, where
            assert en and es and en != es, where
            assert "||" not in en + es, where
        assert truth[0].count(".") >= 2 and truth[1].count(".") >= 2, where
        assert len(truth[0]) > 30 and len(truth[1]) > 30, where
        assert len(rumour[0]) > 30 and len(rumour[1]) > 30, where
        assert re.search(r"\b(the|and|with)\b", rumour[1]) is None, where


def test_a_new_text_uses_only_the_slots_its_template_fills():
    for template, i, rumour, truth in new_variants():
        slots = allowed_slots(template)
        for text in (*rumour, *truth):
            assert fields(text) <= slots, (template.key, i, fields(text))
        if template.place_family:
            assert fields(rumour[0]) & PLACE_SLOTS, (template.key, i)
            assert fields(rumour[1]) & PLACE_SLOTS, (template.key, i)
        if slots == {"neighbour"}:
            assert "neighbour" in fields(rumour[0]) and "neighbour" in fields(rumour[1])


def test_a_district_hook_names_its_districts_in_both_languages():
    for template, i, rumour, truth in new_variants():
        if template.key == "dist_poor_rich":
            for pair in (rumour, truth):
                assert all({"poor", "rich"} <= fields(text) for text in pair), (template.key, i)
        if template.key == "dist_empty":
            assert all("empty" in fields(text) for text in rumour), (template.key, i)
        if template.key == "dist_twin":
            assert all("twin" in fields(text) for text in rumour), (template.key, i)


def test_no_spanish_slot_opens_a_sentence_or_follows_a_preposition_that_it_carries():
    carried = re.compile(r"\b(?:de|a|y|o|del|al)\s+\{(?:poor|rich|empty|twin)\}")
    opening = re.compile(r"(?:^|[.!?¿¡]\s+)\{(?:poor|rich|empty|twin|place)\}")
    for template, i, rumour, truth in new_variants():
        for text in (rumour[1], truth[1]):
            assert not carried.search(text), (template.key, i, text)
            assert not opening.search(text), (template.key, i, text)
            assert "el {place}" not in text and "la {place}" not in text, (template.key, i)
        for text in (rumour[0], truth[0]):
            assert "the {place}" not in text, (template.key, i)  # the slot has its article


# -- what a text may say -------------------------------------------------------------------------

MODERN = (
    r"\b(?:sex\w*|naked|nude|lust\w*|erotic|rape\w*|seduc\w*|brothel\w*|whore\w*|prostitut\w*"
    r"|tortur\w*|mutilat\w*|massacre\w*|slaughter\w*|behead\w*|execut\w*|hanging|hanged|hang"
    r"|flay\w*|disembowel\w*|church\w*|christ\w*|jews?|muslim\w*|islam\w*|catholic\w*|pope|bible"
    r"|saints?|vikings?|gypsy|crusad\w*|phone|police\w*|boss|internet|electric\w*|battery|engine"
    r"|plastic|radio|camera|coffee|tobacco|cigar\w*|potato\w*|tomato\w*|maize|chocolate|computer"
    r"|factory|factories|machine\w*|okay|ok)\b"
)
MODERN_ES = (
    r"\b(?:sex\w*|desnud\w+|tortur\w*|decapit\w*|ejecut\w*|iglesia|cristian\w+|judí\w+|musulm\w+"
    r"|santos?|papa|teléfono|policía|electric\w*|motor|fábrica|máquina|tabaco|cigarr\w*|patata"
    r"|tomate|chocolate|ahorc\w*|horca)\b"
)


def test_no_new_text_is_modern_real_world_sexual_or_cruel():
    for template, i, rumour, truth in new_variants():
        for text in (rumour[0], truth[0]):
            assert not re.search(MODERN, text, re.I), (template.key, i, text)
        for text in (rumour[1], truth[1]):
            assert not re.search(MODERN_ES, text, re.I), (template.key, i, text)


def test_a_new_text_names_a_building_or_a_trade_only_where_the_template_guarantees_it():
    """The same rule as ``test_hooks``, here for the new texts alone (it also holds for old ones)."""
    from test_hooks import _LINT  # the single list of the rule

    for template, i, rumour, truth in new_variants():
        en = " ".join((rumour[0], truth[0])).lower()
        es = " ".join((rumour[1], truth[1])).lower()
        for pattern_en, pattern_es, guarantee in _LINT:
            for text, pattern in ((en, pattern_en), (es, pattern_es)):
                if re.search(pattern, text):
                    assert guarantee(template), (template.key, i, pattern)


def test_no_new_text_says_what_a_settlement_type_would_deny():
    place_en = r"\b(?:town|towns|city|cities|village|villages|villagers?|hamlet|castle|fortress)\b"
    place_es = r"\b(?:ciudad|pueblo|aldea|aldeanos?|castillo|fortaleza)\b"
    for template, i, rumour, truth in new_variants():
        if template.key.startswith(("fort_", "np_", "loc_", "adv_", "spec_")):
            continue  # these speak of their own kind of place, as the old texts of the same templates do
        for text in (rumour[0], truth[0]):
            assert not re.search(place_en, text, re.I), (template.key, i, text)
        for text in (rumour[1], truth[1]):
            assert not re.search(place_es, text, re.I), (template.key, i, text)


# -- no duplicates -------------------------------------------------------------------------------


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-záéíóúñü']+", text.lower()))


def jaccard(a: set[str], b: set[str]) -> float:
    return len(a & b) / len(a | b)


def test_no_text_is_repeated_and_no_two_variants_are_near_duplicates():
    every = [(t.key, v) for t in CATALOG for v in t.variants]
    for lang in (0, 1):
        for part in ("rumour", "truth"):
            texts = Counter(getattr(v, part)[lang] for _, v in every)
            assert max(texts.values()) == 1, (lang, part)
    sets = [
        (key, [words(v.rumour[0]), words(v.truth[0]), words(v.rumour[1]), words(v.truth[1])])
        for key, v in every
    ]
    for (k1, a), (k2, b) in itertools.combinations(sets, 2):
        for x, y in zip(a, b, strict=True):
            assert jaccard(x, y) < 0.6, (k1, k2)


def test_the_keys_of_the_catalogue_are_unique():
    keys = [t.key for t in CATALOG]
    assert len(keys) == len(set(keys))


# -- they render ---------------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_new_rumours_render_in_both_languages_without_a_slot_left_over(stype):
    seen: set[str] = set()
    for seed in range(1, 120):
        settlement = SYSTEM.generate_settlement(stype, seed=seed)
        assert settlement.content >= 4
        for item in settlement.hooks:
            for lang in (Language.EN, Language.ES):
                for text in (item.rumour.get(lang), item.truth.get(lang)):
                    assert text and "{" not in text and "}" not in text
            seen.add(item.key)
    assert len(seen) >= 25  # the new variety is reachable


def test_every_new_template_is_reachable_by_some_settlement_type():
    for template in CATALOG:
        if since(template) > 3:
            assert template.types, template.key
