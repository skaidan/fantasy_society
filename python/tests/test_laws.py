"""Laws and punishments (``docs/LAWS.md``)."""

import json
import re
from pathlib import Path

from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.laws import build as lw
from fantasy_lore.laws import courts as cp
from fantasy_lore.laws import pieces as lp

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
SWEEP = [(t, seed) for t in T for seed in range(1, 26)]
TEMPLE_WORDS = ("temple", "clergy", "rite", "holy day", "altar")
HARBOUR_WORDS = ("harbour", "quay", "ship ", "ballast")  # a river has boats too


def world_town(seed: int = 7, **world):
    """A burg of the fixture world (Zassen) with some fields of its world block changed."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["world"].update(world)
    raw["seed"] = seed
    return SYSTEM.generate_settlement(profile=parse_city_profile(raw))


def texts(code, language: Language) -> list[str]:
    parts = [x for r in code.rules for x in (r.law, r.why)]
    parts += code.justice
    parts += [x for p in code.penalties for x in (p.crime, p.sentence)]
    parts += [n.text for n in code.practice]
    return [x.get(language) for x in parts]


# -- alone ---------------------------------------------------------------------------------------


def test_a_settlement_alone_has_every_part():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        code = s.laws
        assert 3 <= len(code.rules) <= 6, (stype, seed)
        assert 2 <= len(code.justice) <= 3, (stype, seed)
        assert 4 <= len(code.penalties) <= 8, (stype, seed)
        assert 1 <= sum(not n.secret for n in code.practice) <= 2
        assert sum(n.secret for n in code.practice) <= 1
        assert len({r.key for r in code.rules}) == len(code.rules)
        assert len({p.crime.en for p in code.penalties}) == len(code.penalties)
        assert [p.severity for p in code.penalties] == sorted(p.severity for p in code.penalties)
        assert lw.HEADING[ES] in settlement_full(s, ES)


def test_the_same_seed_gives_the_same_laws():
    for stype in T:
        again = SYSTEM.generate_settlement(stype, seed=11)
        assert again.laws == generate(stype, 11).laws


# -- conditions ----------------------------------------------------------------------------------


def test_no_temple_judge_without_a_temple_and_no_harbour_law_inland():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        tags = lw.law_tags(s)
        said = " ".join(texts(s.laws, EN)).lower()
        if not tags & {"temple", "theocracy"}:
            assert not [w for w in TEMPLE_WORDS if re.search(rf"\b{w}\b", said)], (stype, seed)
        if "harbour" not in tags:
            laws = " ".join(r.law.en for r in s.laws.rules).lower()
            assert not [w for w in HARBOUR_WORDS if re.search(rf"\b{w}", laws)], (stype, seed)


def test_only_a_place_with_a_guild_has_a_guild_court():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        if "fac:guild" not in lw.law_tags(s):
            assert not any("guild" in x.en.lower() for x in s.laws.justice), (stype, seed)


def test_anarchy_has_no_magistrate_and_the_worst_is_exile():
    for seed in range(1, 40):
        s = world_town(seed, state={"name": "Free Lands", "form": "Anarchy"})
        tags = lw.law_tags(s)
        assert "anarchy" in tags and not tags & {"crown", "lord", "republic", "council"}
        said = " ".join(x.en.lower() for x in s.laws.justice)
        for word in ("magistrate", "steward", "crown", "court", "commander", "sheriff"):
            assert word not in said, (seed, word, said)
        sentences = " ".join(p.sentence.en for p in s.laws.penalties)
        assert "gallows" not in sentences and "stocks" not in sentences


def test_the_form_of_the_state_reaches_the_court():
    seen: dict[str, str] = {}
    for form in ("Monarchy", "Theocracy"):
        for seed in range(1, 30):
            s = world_town(seed, state={"name": "Somewhere", "form": form})
            seen[form] = seen.get(form, "") + s.laws.justice[0].en
    assert "crown" in seen["Monarchy"]
    assert re.search("[Tt]emple|clergy", seen["Theocracy"])
    assert "crown" not in seen["Theocracy"]


def test_the_notes_of_the_trade_are_laws():
    seen = set()
    for stype, seed in [(t, seed) for t in T for seed in range(1, 41)]:
        s = generate(stype, seed)
        keys = {r.key for r in s.laws.rules}
        for note in s.trade.notes:
            for start, key in lp.NOTE_LAWS.items():
                if start in note.text.en and not note.secret:
                    assert key in keys, (stype, seed, note.text.en)
                    seen.add(key)
    assert {"arms", "holy_day", "toll"} <= seen


def test_every_law_has_a_reason_of_its_own_that_may_follow_it():
    for law in lw.laws():
        assert law.reasons, law.en
        for en, es in law.reasons:
            assert en and es
            assert "{fac}" not in en or "fac:" in str(law.need), law.en
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        by_key = {p.key: p for p in lw.laws()}
        for rule in s.laws.rules:
            said = [en for en, _ in by_key[rule.key].reasons]
            # the history may add a sentence that points at one of its events
            fits = any(rule.why.en == en or rule.why.en.startswith(f"{en} ") for en in said)
            assert fits, (stype, seed, rule.law.en, rule.why.en)


def test_every_crime_has_a_sentence_and_the_temple_only_judges_what_is_its_own():
    everywhere = {t for p in lw.punishments() for group in p.need for t in group}
    for crime in lw.crimes():
        have = everywhere | {f"crime:{t}" for t in lw._crime_tags(crime)}
        for gone in ("anarchy", "leaderless"):
            have.discard(gone)
        assert any(crime.head[0] in p.head and lw.fits(p, have) for p in lw.punishments())
    for stype, seed in SWEEP:
        for p in generate(stype, seed).laws.penalties:
            if re.search(r"fine of .* to the temple|pilgrimage|penance", p.sentence.en):
                assert p.crime.en.startswith(
                    ("Disrespect", "Breaking", "Robbing a temple", "Open heresy", "Brawling",
                     "Public", "Insulting", "Fouling", "Resisting", "Bribing", "Striking",
                     "Maiming")
                ), (p.crime.en, p.sentence.en)  # fmt: skip


# -- money ---------------------------------------------------------------------------------------


def test_the_fines_are_at_the_scale_of_the_prices():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        prices = {p.key: p.copper for p in s.prices.items}
        for p in s.laws.penalties:
            if not p.fine:
                assert "{fine}" not in p.sentence.en
                continue
            assert prices["hand"] * 0.9 <= p.fine <= prices["horse"] * 2.6, (stype, seed, p)
            if "horse" in p.crime.en.lower():
                assert p.fine >= prices["horse"] * 0.9, (stype, seed, p)
            if p.severity == 1:
                assert p.fine <= prices["hand"] * 6, (stype, seed, p)


def test_the_fines_are_in_the_local_money():
    s = world_town(3)
    coins = {c.plural.en for c in s.prices.currency.coins}
    coins |= {c.name.en for c in s.prices.currency.coins}
    for seed in range(1, 20):
        for p in world_town(seed).laws.penalties:
            if p.fine:
                assert any(c in p.sentence.en for c in coins), p.sentence.en


# -- the secrets and the formats ------------------------------------------------------------------


def test_who_is_bought_is_for_the_game_master_only():
    found = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        secret = [n for n in s.laws.practice if n.secret]
        players = settlement_to_dict(s, players=True)["laws"]
        assert all("secret" not in n for n in players["practice"])
        for language in (EN, ES):
            full, hidden = settlement_full(s, language), settlement_full(s, language, players=True)
            for note in secret:
                found += 1
                assert note.text.get(language) in full
                assert note.text.get(language) not in hidden
        hidden_names = [f.name.en for f in s.society.factions if not f.public]
        public = " ".join(n.text.en for n in s.laws.practice if not n.secret)
        assert not any(name in public for name in hidden_names), (stype, seed)
    assert found


def test_the_json_has_both_languages_and_the_exports_the_section():
    s = generate(T.CITY, 3, "greenway_wharf")
    data = settlement_to_dict(s)["laws"]
    assert set(data["rules"][0]["law"]) == {"en", "es"}
    assert set(data["penalties"][0]["sentence"]) == {"en", "es"}
    for language in (EN, ES):
        for files in (obsidian_files(s, [language]), foundry_files(s, [language])):
            assert lw.HEADING[language] in "\n".join(files.values())


# -- the words -----------------------------------------------------------------------------------


def test_each_table_has_its_volume():
    reasons = [r for p in lw.laws() for r in p.reasons]
    assert len(lw.laws()) >= 80 and len(set(reasons)) >= 40
    assert len(lw.parse(cp.COURTS)) + len(lw.parse(cp.EXTRA_COURTS)) >= 30
    assert len(lw.punishments()) >= 40
    assert len(lw.parse(cp.PRACTICE)) + len(lw.parse(cp.SECRET_PRACTICE)) >= 25
    for table in (lw.laws(), lw.punishments(), lw.crimes()):
        assert len({p.en for p in table}) == len(table)
    assert set(lp.NOTE_LAWS.values()) <= {p.note for p in lw.laws()}


def test_the_spanish_reads_right():
    for stype, seed in [(t, seed) for t in T for seed in range(1, 41)]:
        for line in texts(generate(stype, seed).laws, ES):
            assert not re.search(r"[{}]|\b(a|de) el\b|\bde de\b|  |\bdurante el día de el", line), (
                line
            )
            assert not re.search(r"\b(a|de) (El|La|Los|Las) ", line), line


def test_a_town_with_an_article_keeps_it():
    for seed in range(1, 30):
        s = SYSTEM.generate_settlement(T.VILLAGE, seed=seed, name="El Paso")
        assert "del Paso" not in settlement_full(s, ES), seed


# -- distinctness --------------------------------------------------------------------------------


def test_almost_no_two_places_have_the_same_laws():
    seen = {
        tuple(sorted(r.key for r in generate(T.VILLAGE, seed).laws.rules)) for seed in range(1, 201)
    }
    assert len(seen) >= 196
