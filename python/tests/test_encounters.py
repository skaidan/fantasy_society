"""The encounter tables (``docs/ENCOUNTERS.md``)."""

import re
from dataclasses import replace

from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.encounters import build as eb
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.markdown import render_markdown
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.formatting import settlement_report
from fantasy_lore.i18n import Language

T = SettlementType
EN, ES = Language.EN, Language.ES
SWEEP = [(t, seed) for t in T for seed in range(1, 41)]


def entries(s):
    return [e for name in eb.TABLES for e in getattr(s.encounters, name).entries]


def sheet_names(s) -> set[str]:
    """Every name of the sheet an entry may use, in English."""
    names = [p.name for p in s.society.people]
    names += [f.name.en for f in s.society.factions if f.public]
    names += [p.name.en for p in s.notable_places] + [p.name.en for p in s.around]
    names += [n.title.en for n in s.notices.items] + [r.law.en for r in s.laws.rules]
    names += [d.name.en for d in (*s.food.dishes, *s.festivals, *s.faith.holy_days)]
    names += [g.name.en for g in (*s.trade.sells, *s.trade.buys)] + [s.faith.name.en]
    names += [e.text.en for e in s.history.events]
    names += [w.hazard_text.en for w in s.weather.seasons if w.hazard]
    return {n.lower() for n in names}


def test_there_are_enough_rows():
    for name, least in (("day", 120), ("night", 120), ("road", 100)):
        found = eb.rows(eb.BLOCKS[name])
        assert len({r.en for r in found}) == len({r.es for r in found}) == len(found) >= least
        for row in (*found, *(r for block in eb.TIE_BLOCKS[name].values() for r in eb.rows(block))):
            assert re.findall(r"\{\w+\}", row.en).count("{x}") <= 1, row.en
            assert row.en.count("{In_d}") == row.es.count("{In_d}") == bool(row.district), row.en


def test_the_tables_agree_with_the_sheet():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        names = sheet_names(s)
        tags = eb.tags_of(s)
        districts = eb.district_tags(s)
        for table in (getattr(s.encounters, n) for n in eb.TABLES):
            assert table.die == eb.DICE[stype] == len(table.entries), (stype, seed)
            assert sum(e.tone == "danger" for e in table.entries) <= table.die // 4
            assert 2 <= sum(bool(e.tie) for e in table.entries) <= 4, (stype, seed)
        for e in entries(s):
            if e.tie:
                assert e.about.en.lower() in names, (stype, seed, e.about.en)
                assert e.about.en.lower() in e.text.en.lower()
                # a name may be contracted with "de" or "a": "del Hondo"
                bare = re.sub(r"^(el|la|los|las) ", "", e.about.es.lower())
                assert bare in e.text.es.lower()
            if e.district is not None:
                assert e.district < len(districts)
            for text in (e.text.en, e.text.es):
                assert not re.search(r"[{}<>]|\b([Dd]e|a) [Ee]l\b", text), (stype, seed, text)
        generic = " ".join(e.text.en for e in entries(s) if not e.tie).lower()
        if "water" not in tags:
            assert not re.search(r"\b(boats?|sailors?|ferry\w*|fishers?)\b", generic), (stype, seed)
        if "desert" in tags or "underground" in tags:
            assert not re.search(r"\b(snow|rain|mud)\b", generic), (stype, seed)
        said = [e.text.en for e in entries(s)]
        assert len(said) == len(set(said)), (stype, seed)


def test_districts_and_siting_choose_the_rows():
    s = generate(T.CITY, 7)
    tags = eb.district_tags(s)
    for row, where in eb._Writer(s).pool("day"):
        for group in row.district:
            assert all(tags[i] & set(group.split("|")) for i in where), row.en
    underground = [r for r in eb.rows(eb.BLOCKS["road"]) if ("underground",) in r.need or r.both]
    assert len(underground) >= max(eb.DICE.values())
    assert any(e.district is not None for s in range(1, 6) for e in entries(generate(T.CITY, s)))


def test_the_tables_differ_from_seed_to_seed():
    # the same sheet with another seed: only the choice of the tables changes
    for stype in T:
        s = generate(stype, 1)
        found = {
            tuple(e.text.en for e in eb.build_encounters(replace(s, seed=seed)).day.entries)
            for seed in range(1, 301)
        }
        assert len(found) >= 280, (stype, len(found))


def test_both_languages_are_written_and_the_players_get_no_table():
    s = SYSTEM.generate_settlement(T.CITY, seed=3)
    heads = {}
    for language, heading in ((EN, "ENCOUNTERS"), (ES, "ENCUENTROS")):
        assert [len(x) for _, x in eb.encounter_tables(s, language)] == [s.encounters.day.die] * 3
        full = render_markdown([settlement_report(s, language)])
        players = render_markdown([settlement_report(s, language, players=True)])
        assert heading in full and heading not in players
        heads[language] = heading.capitalize()
        for files in (obsidian_files, foundry_files):
            assert heads[language] in "".join(files(s, [language]).values())
            assert heads[language] not in "".join(files(s, [language], players=True).values())
    assert len(settlement_to_dict(s)["encounters"]["road"]["entries"]) == s.encounters.road.die
    assert "encounters" not in settlement_to_dict(s, players=True)
