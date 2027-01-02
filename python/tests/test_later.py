"""Time passes: ``--after`` (``docs/TIME_PASSES.md``)."""

import json

import pytest
from support import PROFILE_DIR, SYSTEM, generate

from fantasy_lore import SettlementType, web
from fantasy_lore.cli import main
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language

T = SettlementType
SWEEP = [(t, seed) for t in T for seed in range(1, 13)]


def later(stype, seed, after=4, census=False):
    return SYSTEM.generate_settlement(stype, seed=seed, after=after, census=census)


def members(s):
    return {m.name: (f, m) for f in s.society.families for m in f.members}


def told(s):
    return [(e.season, e.kind, e.text, e.secret) for e in s.later.events]


def test_without_after_there_is_nothing_new():
    s = generate(T.VILLA, 3)
    assert s.later is None
    assert "later" not in json.loads(SYSTEM.export_to_json(s))
    for language in Language:
        assert "SINCE THEN" not in settlement_full(s, language)


def test_a_longer_time_includes_the_shorter():
    for stype in T:
        long = told(later(stype, 5, 8))
        for seasons in (1, 2, 4):
            short = told(later(stype, 5, seasons))
            assert short == long[: len(short)], (stype, seasons)
            assert all(e[0] <= seasons for e in short)
        assert long == told(later(stype, 5, 8))


def test_the_sheet_follows_what_happened():
    gone_seen = 0
    for stype, seed in SWEEP:
        before = generate(stype, seed)
        s = later(stype, seed, 8, census=stype is T.VILLAGE)
        now = members(s)
        people = {p.id: p for p in s.society.people}
        factions = {f.id for f in s.society.factions}
        assert len(s.society.people) == len(before.society.people), (stype, seed)
        for family in s.society.families:
            assert people[family.head].name in [m.name for m in family.members], (stype, seed)
            assert [m.kinship for m in family.members].count("head") == 1
        for person in s.society.people:
            assert now[person.name][1].person == person.id, (stype, seed, person.name)
        for faction in s.society.factions:
            assert {faction.leader, *faction.members} <= set(people), (stype, seed)
        for r in s.society.relations:
            for ident, kind in ((r.source, r.source_type), (r.target, r.target_type)):
                assert ident in (people if kind == "person" else factions), (stype, seed, ident)
        gone = set(members(before)) - set(now)
        gone_seen += len(gone)
        for language in Language:
            text = settlement_full(s, language, players=True)
            start, end = (
                ("SINCE THEN", "STEP 1")
                if language is Language.EN
                else ("DESDE ENTONCES", "PASO 1")
            )
            rest = text[: text.index(start)] + text[text.index(end) :]
            for name in gone:
                assert name not in rest, (stype, seed, name)
    assert gone_seen > 20


def test_marriages_are_between_adults_who_are_not_kin():
    found = 0
    for stype, seed in SWEEP:
        before = members(generate(stype, seed))
        s = later(stype, seed, 4)
        now = members(s)
        for event in s.later.events:
            if event.kind != "marriage":
                continue
            # those of the sheet at the start who changed family and are now somebody's spouse
            moved = [
                (family, m)
                for name, (family, m) in now.items()
                if m.kinship == "spouse"
                and name in before
                and before[name][0].id != family.id
                and name in event.text.en
            ]
            for family, m in moved:
                head = next(x for x in family.members if x.kinship == "head")
                assert m.age >= 18 and head.age >= 18
                assert before[m.name][0].surname != family.surname, (stype, seed)
                found += 1
    assert found > 5


def test_both_languages_and_the_players_copy():
    for stype in T:
        s = later(stype, 9)
        for event in s.later.events:
            assert bool(event.text.en) == bool(event.text.es)
            assert bool(event.secret.en) == bool(event.secret.es)
            for text in (event.text.en, event.text.es, event.secret.en, event.secret.es):
                assert "{" not in text and "}" not in text, (stype, text)
        full = json.loads(SYSTEM.export_to_json(s))["later"]
        players = json.loads(SYSTEM.export_to_json(s, players=True))["later"]
        assert full["seasons"] == 4 and len(full["events"]) == len(s.later.events)
        assert all("secret" not in e and e["text"]["en"] for e in players["events"])
        text = settlement_full(s, Language.ES, players=True)
        assert "DESDE ENTONCES" in text and "POR DETRÁS" not in text


def test_the_lists_are_varied():
    for stype in T:
        seen = set()
        for seed in range(24):
            events = later(stype, seed).later.events
            lines = [e.text.es for e in events if e.text.es]
            assert len(lines) == len(set(lines)), (stype, seed)
            assert len(events) <= 12
            seen.add(tuple(e.text.en for e in events))
        assert len(seen) >= 22, stype


def test_the_command_line_and_the_web_page(capsys):
    assert main(["generate", "-t", "village", "-s", "2", "--after", "2", "-l", "en"]) == 0
    assert "SINCE THEN" in capsys.readouterr().out
    assert main(["generate", "-t", "village", "-s", "2", "--after", "9"]) == 2
    capsys.readouterr()
    profile = web_profile().read_text(encoding="utf-8")
    assert "SINCE THEN" in web.render(profile, "html", "en", after=4)
    assert "SINCE THEN" not in web.render(profile, "html", "en")


def web_profile():
    return PROFILE_DIR / "underhill.json"


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_the_folder_exports_have_it(fmt):
    files = json.loads(
        web.export_files(web_profile().read_text(encoding="utf-8"), fmt, "en", after=4)
    )
    assert "SINCE THEN" in "".join(files.values())
