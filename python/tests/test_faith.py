"""The faith of a settlement (``docs/FAITH.md``)."""

import json
import re
from pathlib import Path

from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.faith import build as fb
from fantasy_lore.faith import clergy as cl
from fantasy_lore.faith import minor as mi
from fantasy_lore.faith import pieces as fp
from fantasy_lore.formatting import settlement_full
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
SWEEP = [(t, seed) for t in T for seed in range(1, 26)]


def sentences(s, language: Language) -> list[str]:
    lines = [x for _, found in fb.faith_blocks(s, language) for x in found]
    lines += fb.master_lines(s, language)
    return [x for x in re.split(r"(?<=[.?!])\s+", " ".join(lines)) if len(x) > 25]


def test_there_are_enough_pieces():
    volumes = {
        (fp.NAMES,): 40, (fp.ABOUT,): 30, (fp.TENETS,): 80, (fp.PRACTICES,): 40,
        (cl.ORDER,): 30, (cl.MOODS, cl.SIGNS): 40, (mi.MINOR,): 25, (mi.SECRETS,): 30,
        (mi.HOOKS,): 25,
    }  # fmt: skip
    for blocks, least in volumes.items():
        headed = blocks[0] in (fp.PRACTICES, cl.MOODS)
        found = [r for block in blocks for r in fb.rows(block, headed)]
        assert len({r.en for r in found}) == len(found) >= least
        assert len({r.es for r in found}) == len(found)


def test_the_faith_agrees_with_the_sheet():
    distinct = set()
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        f = s.faith
        distinct.add(frozenset(t.en for t in f.tenets))
        assert 3 <= len(f.tenets) <= 5 and 2 <= len(f.holy_days) <= 4 and len(f.others) <= 2
        seasons = {x.key: x.season for x in s.festivals}
        assert all(seasons[d.festival] == d.season for d in f.holy_days if d.festival)
        assert len({d.season for d in f.holy_days}) == len(f.holy_days)
        people = {p.id: p for p in s.society.people}
        assert f.clergy == [p.id for p in fb.clergy_of(s)]
        assert all(people[i].name in f.clergy_text.en for i in f.clergy)
        if s.worship_places:
            assert f.clergy
        if f.law:
            rule = next(r for r in s.laws.rules if r.key == f.law)
            assert rule.law.en in f.forbids.en and rule.law.es in f.forbids.es
        if stype in (T.VILLAGE, T.TRADING_POST):
            assert "cathedral" not in " ".join(sentences(s, EN)).lower()
        for language in (EN, ES):
            found = sentences(s, language)
            assert len(found) == len(set(found)), (stype, seed)
            assert not re.search(r"[{}<>]|\b([Dd]e|a) [Ee]l\b", " ".join(found)), (stype, seed)
        assert [len(x) for _, x in fb.faith_blocks(s, EN)] == [
            len(x) for _, x in fb.faith_blocks(s, ES)
        ]
    assert len(distinct) >= len(SWEEP) - 3


def test_the_world_and_the_missing_temple_drive_the_faith():
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["world"]["religion"] = {
        "name": "Olmar Rite", "type": "Organized", "form": "Monotheism", "deity": "Aun, The Wheel",
    }  # fmt: skip
    f = SYSTEM.generate_settlement(profile=parse_city_profile(raw)).faith
    assert (f.name.en, f.name.es, f.form, f.shape) == (
        "Olmar Rite", "Olmar Rite", "organized", "one",
    )  # fmt: skip
    assert "Aun, The Wheel" in f.worshipped.en and "Aun, The Wheel" in f.worshipped.es
    # without a place of worship nobody is a priest and no house of prayer is mentioned
    for seed in range(1, 13):
        s = SYSTEM.generate_settlement(T.VILLAGE, seed=seed)
        s.worship_places = []
        s.society.people = [p for p in s.society.people if p.role != "worship"]
        s.leadership = s.leadership.__class__("Council")
        s.faith = fb.build_faith(s)
        assert not s.faith.clergy
        said = " ".join(sentences(s, EN))
        assert "house of prayer" not in said and "Serving here" not in said
    # underground and a fortification say what they are
    raw["location"] = "underground"
    for seed in range(1, 6):
        f = generate(T.FORTIFICATION, seed).faith
        soldiers = [r.en for r in fb.rows(fp.TENETS) if any("fort" in g for g in r.need)]
        assert any(t.en in soldiers for t in f.tenets)


def test_players_copy_and_exports():
    s = generate(T.CITY, 5)
    secret, hook = s.faith.secret, s.faith.hook
    for language, heading in ((EN, "\nFAITH\n"), (ES, "\nLA FE\n")):
        full = settlement_full(s, language)
        players = settlement_full(s, language, players=True)
        assert heading in full and heading in players
        assert secret.get(language) in lore_text(s, language)
        for text in (players, lore_text(s, language, players=True)):
            assert secret.get(language) not in text and hook.get(language) not in text
        for files in (obsidian_files, foundry_files):
            whole = "".join(files(s, [language]).values())
            assert s.faith.tenets[0].get(language) in whole
    data = settlement_to_dict(s)["faith"]
    assert data["secret"] and data["holy_days"]
    assert not {"secret", "hook"} & set(settlement_to_dict(s, players=True)["faith"])
