"""Content version 12: more sentences for the districts, and for the world and the map.

The new options exist only from version 12 (versions 1 to 11 give what they gave), they are the
same in both languages, they fill every slot, and they come from a stable hash or from the count
of the districts (no random stream).
"""

import re

import pytest

from fantasy_lore import (
    EnclaveGenerator,
    SettlementType,
    content,
    district_lore,
    map_lore,
    world_lore,
    world_more,
)
from fantasy_lore.i18n import Language
from fantasy_lore.models import District

SYSTEM = EnclaveGenerator()
EN, ES = Language.EN, Language.ES
LEFT_OVER = re.compile(r"\{|\}|\[[^\]]*\|[^\]]*\]")


def _district(flavour: str, wealth: str, number: int = 0, inhabitants: int = 120) -> District:
    return District(
        name=f"Dale{number}",
        population="Medium",
        character=wealth,
        id=f"d{number}",
        type=flavour,
        inhabitants=inhabitants,
    )


# -- the districts ----------------------------------------------------------------------------------


def _new(key):
    return [p for p in district_lore.BODIES[key] if content.since(p) == 12]


@pytest.mark.parametrize("flavour", district_lore.FLAVOURS)
@pytest.mark.parametrize("wealth", ["Rich", "Poor"])
def test_every_rich_and_poor_pool_grows_to_twelve_in_version_twelve(flavour, wealth):
    key = (flavour, wealth)
    old = [p for p in district_lore.BODIES[key] if content.since(p) < 12]
    assert len(old) == 3
    assert len(district_lore.BODIES[key]) == 12 and len(_new(key)) == 9
    assert district_lore.BODIES[key][:3] == old  # appended, never inserted
    with content.using_content(12):
        assert len(district_lore.variants_of(key)) == 12
    for version in range(1, 12):
        with content.using_content(version):
            assert list(district_lore.variants_of(key)) == old


@pytest.mark.parametrize("flavour", district_lore.FLAVOURS)
def test_every_moderate_pool_of_version_ten_grows_to_twelve_in_version_twelve(flavour):
    key = (flavour, "Moderate")
    with content.using_content(12):
        now = list(district_lore.variants_of(key))
    assert len(now) == 12
    with content.using_content(11):
        before = list(district_lore.variants_of(key))
    assert before == now[: len(before)]
    assert all(content.since(p) >= 10 for p in now)
    assert len(before) + len(_new(key)) == 12
    # mixed districts had twelve sentences of version 10 already: nothing is added
    assert (len(_new(key)) == 0) == (flavour == "mixed")


def test_the_moderate_sentences_of_the_old_keys_are_not_read_from_version_ten_and_not_grown():
    for flavour in district_lore.FLAVOURS:
        old = [p for p in district_lore.BODIES[(flavour, "Moderate")] if content.since(p) < 10]
        assert 3 <= len(old) <= 10, flavour  # the three of the first release (mixed has more)


@pytest.mark.parametrize("flavour", district_lore.FLAVOURS)
@pytest.mark.parametrize("wealth", district_lore.WEALTHS)
def test_the_new_sentences_have_the_same_slots_in_both_languages_and_no_duplicates(flavour, wealth):
    pairs = district_lore.BODIES[(flavour, wealth)]
    assert len({en for en, _ in pairs}) == len(pairs) and len({es for _, es in pairs}) == len(pairs)
    for en, es in _new((flavour, wealth)):
        for slot in ("{name}", "{app}", "{tail}"):
            assert en.count(slot) == es.count(slot), (en, es)
        assert en.count("{app}") + en.count("{tail}") == 1 and en.count("{name}") == 1, en
        assert ("[" in en) == ("[" in es), (en, es)
        if wealth == "Moderate":
            for word in ("wealth", "rich", "poor", "means", "money", "riches", "coin"):
                assert word not in en.lower(), en
            for word in ("riqueza", "rico", "pobre", "medios", "dinero", "acomodado"):
                assert word not in es.lower(), es


@pytest.mark.parametrize("language", [EN, ES])
def test_a_district_of_twelve_of_a_kind_reads_twelve_different_sentences(language):
    for flavour in district_lore.FLAVOURS:
        for wealth in district_lore.WEALTHS:
            districts = [_district(flavour, wealth, n) for n in range(12)]
            texts = district_lore.district_paragraphs(districts, language)
            assert len({re.sub(r"Dale\d+", "X", t) for t in texts}) == 12, (flavour, wealth)
            assert not any(LEFT_OVER.search(t) for t in texts)


def test_districts_before_version_twelve_never_read_a_new_sentence():
    new: set[str] = set()
    for key in district_lore.BODIES:
        new |= {en for en, _ in _new(key)}
    for version in (10, 11):
        with content.using_content(version):
            for flavour in district_lore.FLAVOURS:
                for wealth in district_lore.WEALTHS:
                    for en, _ in district_lore.variants_of((flavour, wealth)):
                        assert en not in new


@pytest.mark.parametrize("stype", [SettlementType.CITY, SettlementType.CAPITAL])
def test_cities_and_capitals_of_many_seeds_leave_no_slot_open(stype):
    from fantasy_lore.formatting import settlement_full

    for seed in range(1, 120):
        settlement = SYSTEM.generate_settlement(stype, seed=seed, content=12)
        for language in (EN, ES):
            text = settlement_full(settlement, language)
            assert not LEFT_OVER.search(text.replace("{name}", "")), (stype, seed)


# -- the world and the map ----------------------------------------------------------------------------

SLOT = re.compile(r"\{\w+\}")


def _slots(text: str) -> list[str]:
    return sorted(SLOT.findall(text))


def test_every_slot_has_three_wordings_and_the_new_ones_are_of_version_twelve():
    assert len(world_more.OPTIONS) == 60
    for slot, options in world_more.OPTIONS.items():
        assert len(options) == 3, slot
        assert [content.since(o) for o in options] == [1, 12, 12], slot
        assert len({en for en, _ in options}) == 3 and len({es for _, es in options}) == 3, slot
        assert all(en.strip() and es.strip() for en, es in options), slot


def test_the_new_wordings_keep_the_placeholders_of_the_old_one_in_both_languages():
    for slot, (old, *new) in world_more.OPTIONS.items():
        for en, es in new:
            assert _slots(en) == _slots(old[0]), (slot, en)
            # {has} is the old Spanish verb: the new Spanish lines choose their own
            assert [p for p in _slots(es) if p != "{has}"] == [
                p for p in _slots(old[1]) if p != "{has}"
            ], (slot, es)


def test_the_old_wordings_are_the_text_of_the_tables_of_the_code():
    for kind in map_lore.NOUNS:
        for lvl in range(4):
            assert world_more.OPTIONS[f"map_lore:PHRASES:{kind}:{lvl}"][0] == (
                map_lore.PHRASES_EN[kind][lvl],
                map_lore.PHRASES_ES[kind][lvl],
            )
    assert world_more.OPTIONS["map_lore:NO_MAP_SENTENCE:1"][0] == (
        map_lore.NO_MAP_SENTENCE[EN],
        map_lore.NO_MAP_SENTENCE[ES],
    )
    for relation, text in world_lore.STATE_EN.items():
        old = world_more.OPTIONS[f"world_lore:relations_clauses:{relation}"][0]
        assert old == (text, world_lore.STATE_ES[relation])


@pytest.mark.parametrize("version", range(1, 12))
def test_before_version_twelve_every_slot_says_its_old_wording(version):
    fields = {
        name: "X"
        for name in ("name", "full", "biome", "culture", "religion", "deity", "state", "clauses")
    } | {
        n: "X" for n in ("prefix", "has", "have", "none", "blazon", "meaning", "markers", "listed")
    }
    with content.using_content(version):
        for slot, options in world_more.OPTIONS.items():
            for key in ("a", "b", "c", "d"):
                for language, position in ((EN, 0), (ES, 1)):
                    assert world_more.say(slot, key, language, **fields) == options[0][
                        position
                    ].format(**fields)


def test_from_version_twelve_every_wording_is_used_by_some_settlement_and_en_es_agree():
    seen: dict[str, set[int]] = {slot: set() for slot in world_more.OPTIONS}
    with content.using_content(12):
        for slot, options in world_more.OPTIONS.items():
            for number in range(60):
                key = f"{number}/Name"
                pair = options[
                    [
                        i
                        for i, o in enumerate(options)
                        if world_more.say(slot, key, EN, **_blank(o[0]))
                        == o[0].format(**_blank(o[0]))
                    ][0]
                ]
                position = options.index(pair)
                assert world_more.say(slot, key, ES, **_blank(pair[1])) == pair[1].format(
                    **_blank(pair[1])
                )
                seen[slot].add(position)
    assert all(len(found) == 3 for found in seen.values()), [
        s for s, f in seen.items() if len(f) < 3
    ]


def _blank(text: str) -> dict[str, str]:
    return {name[1:-1]: "X" for name in SLOT.findall(text)}


def _world_cases() -> list[str]:
    from test_world import _cases

    return list(_cases())


@pytest.mark.parametrize(
    "stype",
    [SettlementType.CAPITAL, SettlementType.CITY, SettlementType.FORTIFICATION],
    ids=lambda t: t.name,
)
@pytest.mark.parametrize("case", _world_cases())
def test_the_sentences_of_the_world_and_the_map_fill_every_slot_in_both_languages(case, stype):
    from test_world import _cases

    from fantasy_lore.city_profile import parse_city_profile
    from fantasy_lore.formatting import settlement_full

    profile = parse_city_profile(_cases()[case])
    for seed in range(1, 16):
        settlement = SYSTEM.generate_settlement(stype, seed=seed, profile=profile, content=12)
        for language in (EN, ES):
            text = settlement_full(settlement, language)
            assert not LEFT_OVER.search(text), (seed, language)
            assert "  " not in settlement.lore.en and "  " not in settlement.lore.es


def test_the_world_and_map_text_of_version_twelve_differs_from_version_eleven():
    from test_world import _cases

    from fantasy_lore.city_profile import parse_city_profile

    profile = parse_city_profile(_cases()["map_and_world"])
    differing = 0
    for seed in range(1, 21):
        old, new = (
            SYSTEM.generate_settlement(
                SettlementType.CITY, seed=seed, profile=profile, content=version
            ).lore.en
            for version in (11, 12)
        )
        differing += old != new
    assert differing >= 10


def test_the_first_district_of_a_kind_reads_a_new_sentence_often_in_version_twelve_never_before():
    new = {en for key in district_lore.BODIES for en, _ in _new(key)}
    for version, expect in ((11, False), (12, True)):
        shown = 0
        for seed in range(60):
            districts = [_district("merchant", "Rich", seed)]
            with content.using_content(version):
                text = district_lore.district_paragraphs(districts, EN)[0]
            template_hit = any(
                district_lore.matches(n.replace("{name}", "{name}"), text) for n in new
            )
            shown += template_hit
        assert (shown > 20) == expect, version
        assert expect or shown == 0
