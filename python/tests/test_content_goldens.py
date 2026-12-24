"""Golden files of content versions 2, 3 and 4 (and the people rumours of 4): the full sheet of a few settlements, in both languages.

The goldens of version 1 (every other golden of the suite) were written before version 2 existed
and are generated with content 1, so that they prove version 1 does not move. Those of
``snapshots/content2`` are generated with content 2 and prove that version 2 does not move once
version 3 exists; those of ``snapshots/content3`` cover what version 3 adds (the people's traits,
wants and secrets); those of ``snapshots/content4`` cover version 4 (the general rumours); those of ``snapshots/content5`` cover version 5 (the reasons of the relations); those of ``snapshots/content6`` cover version 6 (the goals and methods of the factions); those of ``snapshots/content7`` cover version 7 (why the head of a household lives alone); those of ``snapshots/content8`` cover version 8 (the notable places); those of ``snapshots/content9`` cover version 9 (the frames in the order of each settlement); those of ``snapshots/content10`` cover version 10 (many more factions and kinds, no moderate wealth in the text); those of ``snapshots/content11`` cover version 11 (the professions and the label prose); those of ``snapshots/content12`` cover version 12 (the districts, and the world and map sentences); those of ``snapshots/content13`` cover version 13 (the ties between towns, in a whole world); those of ``snapshots/content14`` cover version 14 (the given names and surnames); those of ``snapshots/content15`` cover version 15 (Spanish agreement with feminine and plural factions); those of ``snapshots/content16`` cover version 16 (the same agreement in the faction paragraph and the lines of the game master); those of ``snapshots/content17`` cover version 17 (rumours of their own kind for the factions that version 10 added). Rewrite them on purpose with UPDATE_SNAPSHOTS=1, and never the older sets.
"""

from pathlib import Path

import pytest
from support import SYSTEM, check_golden, profile_of

from fantasy_lore import SettlementType
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language

GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content2"
GOLDEN_DIR_3 = Path(__file__).parent / "snapshots" / "content3"
GOLDEN_DIR_4 = Path(__file__).parent / "snapshots" / "content4"
GOLDEN_DIR_4_PEOPLE = Path(__file__).parent / "snapshots" / "content4_people"
GOLDEN_DIR_5 = Path(__file__).parent / "snapshots" / "content5"
GOLDEN_DIR_6 = Path(__file__).parent / "snapshots" / "content6"
GOLDEN_DIR_7 = Path(__file__).parent / "snapshots" / "content7"
GOLDEN_DIR_8 = Path(__file__).parent / "snapshots" / "content8"
GOLDEN_DIR_9 = Path(__file__).parent / "snapshots" / "content9"
GOLDEN_DIR_10 = Path(__file__).parent / "snapshots" / "content10"
GOLDEN_DIR_11 = Path(__file__).parent / "snapshots" / "content11"
GOLDEN_DIR_12 = Path(__file__).parent / "snapshots" / "content12"
GOLDEN_DIR_13 = Path(__file__).parent / "snapshots" / "content13"
GOLDEN_DIR_14 = Path(__file__).parent / "snapshots" / "content14"
GOLDEN_DIR_15 = Path(__file__).parent / "snapshots" / "content15"
GOLDEN_DIR_16 = Path(__file__).parent / "snapshots" / "content16"
GOLDEN_DIR_17 = Path(__file__).parent / "snapshots" / "content17"
CASES = [
    (SettlementType.VILLA, 19773),
    (SettlementType.CITY, 85320),
    (SettlementType.TRADING_POST, 9495),
    (SettlementType.CAPITAL, 7),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES)
def test_content_two_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=2)
    assert settlement.content == 2
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


CASES_3 = [
    (SettlementType.VILLAGE, 4412),
    (SettlementType.CITY, 60211),
    (SettlementType.FORTIFICATION, 1307),
    (SettlementType.CAPITAL, 29),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_3)
def test_content_three_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=3)
    assert settlement.content == 3
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_3 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


CASES_4 = [
    (SettlementType.VILLAGE, 7310),
    (SettlementType.TRADING_POST, 2218),
    (SettlementType.CITY, 40617),
    (SettlementType.CAPITAL, 53),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_4)
def test_content_four_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=4)
    assert settlement.content == 4
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_4 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# Settlements whose rumours about the people are all of version 4 (see ``hook_society_catalog``)
CASES_4_PEOPLE = [
    (SettlementType.TRADING_POST, 9000),
    (SettlementType.VILLA, 9000),
    (SettlementType.CAPITAL, 9004),
    (SettlementType.FORTIFICATION, 9000),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_4_PEOPLE)
def test_content_four_people_rumour_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=4)
    assert settlement.content == 4
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_4_PEOPLE / f"{stype.value}_{seed}{suffix}.txt",
        settlement_full(settlement, language),
    )


# Settlements with many relations, so that the new reasons of version 5 show in the sheet
CASES_5 = [
    (SettlementType.VILLAGE, 5000),
    (SettlementType.VILLA, 5002),
    (SettlementType.CITY, 5000),
    (SettlementType.CAPITAL, 5003),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_5)
def test_content_five_reason_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=5)
    assert settlement.content == 5
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_5 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# Settlements with several factions, so that the goals and methods of version 6 show in the sheet
CASES_6 = [
    (SettlementType.VILLA, 6172),
    (SettlementType.CITY, 6135),
    (SettlementType.CAPITAL, 6114),
    (SettlementType.FORTIFICATION, 6137),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_6)
def test_content_six_faction_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=6)
    assert settlement.content == 6
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_6 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# Settlements with heads who live alone, so that the reasons of version 7 show in the sheet
CASES_7 = [
    (SettlementType.VILLAGE, 7014),
    (SettlementType.CITY, 7006),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_7)
def test_content_seven_alone_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=7)
    assert settlement.content == 7
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_7 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# Settlements with several notable places, so that the traits and stories of version 8 show
CASES_8 = [
    (SettlementType.VILLA, 8003),
    (SettlementType.CITY, 8011),
    (SettlementType.CAPITAL, 8021),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_8)
def test_content_eight_notable_places_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=8)
    assert settlement.content == 8
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_8 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# Settlements with people, factions and several notable places, so that the frames of version 9 show
CASES_9 = [
    (SettlementType.VILLA, 9003),
    (SettlementType.CITY, 9011),
    (SettlementType.CAPITAL, 9021),
    (SettlementType.FORTIFICATION, 9031),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_9)
def test_content_nine_frame_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=9)
    assert settlement.content == 9
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_9 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# A village, a villa, a city and a capital with factions of the new kinds (version 10)
CASES_10 = [
    (SettlementType.VILLAGE, 10001),
    (SettlementType.VILLA, 10003),
    (SettlementType.CITY, 10011),
    (SettlementType.CAPITAL, 10021),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_10)
def test_content_ten_faction_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=10)
    assert settlement.content == 10
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_10 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# Settlements whose people and whose label prose show what version 11 adds
CASES_11 = [
    (SettlementType.TRADING_POST, 11002),
    (SettlementType.VILLAGE, 11001),
    (SettlementType.FORTIFICATION, 11003),
    (SettlementType.VILLA, 11004),
    (SettlementType.CITY, 11005),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES_11)
def test_content_eleven_profession_and_prose_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=11)
    assert settlement.content == 11
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR_11 / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )


# A city and a capital with the districts of the sample profiles, and a burg with a world: the
# district paragraphs and the world and map sentences of version 12
CASES_12 = [
    ("city_underhill", SettlementType.CITY, 12001, "underhill"),
    ("capital_greenway_wharf", SettlementType.CAPITAL, 12002, "greenway_wharf"),
    ("capital_moonlight", SettlementType.CAPITAL, 12003, "moonlight"),
    ("city_rolled", SettlementType.CITY, 12004, None),
    ("village_world", SettlementType.VILLAGE, 12005, "world"),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("name", "stype", "seed", "profile"), CASES_12)
def test_content_twelve_district_and_world_goldens(name, stype, seed, profile, language):
    if profile == "world":
        from test_world import _cases

        from fantasy_lore.city_profile import parse_city_profile

        loaded = parse_city_profile(_cases()["map_and_world"])
    else:
        loaded = profile_of(profile) if profile else None
    settlement = SYSTEM.generate_settlement(stype, seed=seed, profile=loaded, content=12)
    assert settlement.content == 12
    suffix = "" if language is Language.EN else ".es"
    check_golden(GOLDEN_DIR_12 / f"{name}{suffix}.txt", settlement_full(settlement, language))


# A whole world (the sample profiles of tests/data/whole): ties exist only in a world run, so the
# pages of version 13 are the golden of its wordings, secrets and colours
@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize("fmt", ["markdown", "json"])
def test_content_thirteen_world_goldens(tmp_path, fmt, language):
    from test_world_run import run

    out = tmp_path / "out"
    run(out, fmt=fmt, language=language, content=13)
    folder = GOLDEN_DIR_13 / f"{language.value}-{fmt}"
    for page in sorted(out.iterdir()):
        check_golden(folder / page.name, page.read_text("utf-8"))


# A city and a capital whose families, people and lists of names show the names of version 14
CASES_14 = [
    ("city_underhill", SettlementType.CITY, 14001, "underhill"),
    ("capital_moonlight", SettlementType.CAPITAL, 14002, "moonlight"),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("name", "stype", "seed", "profile"), CASES_14)
def test_content_fourteen_name_goldens(name, stype, seed, profile, language):
    settlement = SYSTEM.generate_settlement(
        stype, seed=seed, profile=profile_of(profile), content=14
    )
    assert settlement.content == 14
    suffix = "" if language is Language.EN else ".es"
    check_golden(GOLDEN_DIR_14 / f"{name}{suffix}.txt", settlement_full(settlement, language))


# A city and a capital whose factions are feminine and plural, so that the Spanish of their
# reasons, rumours, goals and methods agrees with them
CASES_15 = [
    ("city_underhill", SettlementType.CITY, 15022, "underhill"),
    ("capital_moonlight", SettlementType.CAPITAL, 15007, "moonlight"),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("name", "stype", "seed", "profile"), CASES_15)
def test_content_fifteen_agreement_goldens(name, stype, seed, profile, language):
    settlement = SYSTEM.generate_settlement(
        stype, seed=seed, profile=profile_of(profile), content=15
    )
    assert settlement.content == 15
    suffix = "" if language is Language.EN else ".es"
    check_golden(GOLDEN_DIR_15 / f"{name}{suffix}.txt", settlement_full(settlement, language))


# The same city and capital as version 15, so that the difference reads clearly: the sentences
# after the opening of each faction paragraph, and the lines of the game master, agree with the name
CASES_16 = CASES_15


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("name", "stype", "seed", "profile"), CASES_16)
def test_content_sixteen_agreement_goldens(name, stype, seed, profile, language):
    settlement = SYSTEM.generate_settlement(
        stype, seed=seed, profile=profile_of(profile), content=16
    )
    assert settlement.content == 16
    suffix = "" if language is Language.EN else ".es"
    check_golden(GOLDEN_DIR_16 / f"{name}{suffix}.txt", settlement_full(settlement, language))


# A city and a capital that tell a rumour of their own kind about a faction of a kind that
# version 10 added (the troupe of a feminine name and the alchemists of a plural one)
CASES_17 = [
    ("city_underhill", SettlementType.CITY, 17003, "underhill"),
    ("capital_moonlight", SettlementType.CAPITAL, 17000, "moonlight"),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("name", "stype", "seed", "profile"), CASES_17)
def test_content_seventeen_newer_kind_rumour_goldens(name, stype, seed, profile, language):
    settlement = SYSTEM.generate_settlement(
        stype, seed=seed, profile=profile_of(profile), content=17
    )
    assert settlement.content == 17
    suffix = "" if language is Language.EN else ".es"
    check_golden(GOLDEN_DIR_17 / f"{name}{suffix}.txt", settlement_full(settlement, language))
