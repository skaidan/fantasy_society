"""Society, step 2: factions and relations (structure, invariants, no leaks)."""

import functools
import json
import math
from collections import Counter

import pytest
from support import PROFILES, generate, generate_uncached, profile_of

from fantasy_lore import EnclaveGenerator, SettlementType, tables
from fantasy_lore.factions import lore as faction_lore
from fantasy_lore.factions.goals import ALL_KINDS, GOALS, KINDS, METHODS
from fantasy_lore.factions.names import NAMES
from fantasy_lore.factions.relation_reasons import ALWAYS_SECRET, PAIRS, REASONS
from fantasy_lore.factions.relation_render import render_reason
from fantasy_lore.festivals.build import festivals_section
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language, LocalizedText, contract_es
from fantasy_lore.models import Entry, Faction, Person, Settlement
from fantasy_lore.society import factions as sf
from fantasy_lore.society.build import agree
from fantasy_lore.society.relations import HOSTILE_KINDS

T = SettlementType


@functools.cache
def generated(stype, seed):
    """A settlement, shared by the tests of this module."""
    return EnclaveGenerator().generate_settlement(stype, seed=seed)


SEEDS = range(1, 81)
RANGES = sf.COUNTS


def all_cases():
    return [(t, sd) for t in T for sd in SEEDS]


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_counts_per_type(t):
    low, high = RANGES[t]
    seen = Counter(len(generated(t, sd).society.factions) for sd in SEEDS)
    assert set(seen) <= set(range(low, high + 1)), (t, seen)
    assert len(seen) >= 1


def test_determinism():
    for t in T:
        a, b = generate_uncached(t, 5), generate_uncached(t, 5)
        assert a.society == b.society
        assert lore_text(a, Language.EN) == lore_text(b, Language.EN)


PARTS = 4  # the seeds of the "nothing else moves" test are dealt in four, to spread the work


def _es(text, language):
    """The lore is kept contracted ("del Club"), so a section built on its own is too."""
    return contract_es(text) if language is Language.ES else text


@pytest.mark.parametrize("part", range(PARTS))
@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_nothing_else_moves(monkeypatch, t, part):
    """The stream of the factions is its own: with no factions every other field is the same."""
    with_ = {(t, sd): generate(t, sd) for sd in SEEDS[part::PARTS]}
    monkeypatch.setattr("fantasy_lore.generators.base.add_factions", lambda s: None)
    for (t, sd), s in with_.items():
        plain = generate_uncached(t, sd)
        assert plain.society.people == s.society.people
        assert plain.society.families == s.society.families
        assert plain.society.factions == [] and plain.society.relations == []
        for f in s.__dataclass_fields__:
            if f == "hooks":
                old = [h for h in s.hooks if h.sources != ["society"]]
                assert old == [h for h in plain.hooks if h.sources != ["society"]]
            elif f not in (
                "society",
                "lore",
                "festivals",
                "customs",
                "legends",
                "prices",
                "trade",
                "food",
                "laws",
                "history",
                "notices",
                "around",
                "weather",
                "faith",
                "encounters",
            ):
                assert getattr(plain, f) == getattr(s, f), (t, sd, f)
        for language, rumours in ((Language.EN, "RUMOURS"), (Language.ES, "RUMORES")):
            section = _es(faction_lore.factions_section(s, language), language)
            text = s.lore.get(language).split(rumours)[0]
            stripped = text.replace(f"{section}\n\n", "", 1) if section else text
            # the festivals name the factions that lead them, so they are told apart
            told = _es(festivals_section(s, language), language)
            stripped = stripped.replace(f"{told}\n\n", "", 1) if told else stripped
            plain_text = plain.lore.get(language).split(rumours)[0]
            told = _es(festivals_section(plain, language), language)
            plain_text = plain_text.replace(f"{told}\n\n", "", 1) if told else plain_text
            assert plain_text == stripped, (t, sd, language)


@pytest.mark.parametrize("n", PROFILES)
def test_nothing_else_moves_with_a_profile(monkeypatch, n):
    s = generate(T.CITY, 3, profile_of(n))
    monkeypatch.setattr("fantasy_lore.generators.base.add_factions", lambda s: None)
    plain = generate_uncached(T.CITY, 3, profile_of(n))
    assert plain.society.people == s.society.people
    assert plain.society.families == s.society.families
    for f in s.__dataclass_fields__:
        if f not in (
            "society",
            "lore",
            "hooks",
            "festivals",
            "customs",
            "legends",
            "prices",
            "trade",
            "food",
            "laws",
            "history",
            "notices",
            "around",
            "weather",
            "faith",
            "encounters",
        ):
            assert getattr(plain, f) == getattr(s, f), (n, f)


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_references_resolve(t):
    for sd in SEEDS:
        so = generate(t, sd).society
        people = {p.id for p in so.people}
        fams = {f.id for f in so.families}
        facs = {f.id for f in so.factions}
        assert len(facs) == len(so.factions)
        for f in so.factions:
            assert f.leader in people
            assert set(f.members) <= people and f.leader not in f.members
            assert len(set(f.members)) == len(f.members) and len(f.members) <= 4
            assert 1 <= f.influence <= 5
        for r in so.relations:
            for end, kind in ((r.source, r.source_type), (r.target, r.target_type)):
                assert end in {"person": people, "faction": facs}[kind], (t, sd, r)
            assert (r.source, r.source_type) != (r.target, r.target_type)
            assert r.kind in PAIRS and r.reason.en and r.reason.es
        assert fams


def test_predicates_use_real_labels():
    known = set()

    def collect(item):
        if isinstance(item, Entry):
            known.add(item.label)
        elif isinstance(item, str):
            known.add(item)
        elif isinstance(item, (list, tuple, set, frozenset)):
            for i in item:
                collect(i)
        elif isinstance(item, dict):
            for i in item.values():
                collect(i)

    for name in dir(tables):
        if name.isupper():
            collect(getattr(tables, name))
    for name in [
        "CRAFT_TRADES",
        "MONEY_TRADES",
        "MONEY_SPECIALTIES",
        "SCHOLAR_TRADES",
        "SCHOLAR_SPECIALTIES",
        "GUARD_SERVICES",
        "NOBLE_RULERS",
        "HOSTILE",
    ]:
        missing = set(getattr(sf, name)) - known
        assert not missing, (name, missing)
    assert sf.UNDERWORLD in known


def test_crime_labels_cover_the_tables():
    for t, order in sf.CRIME_ORDER.items():
        assert len(order) >= 2 and len(set(order)) == len(order)
        levels = []
        for label in order:
            s = generate(t, 1)
            probe = Settlement.__new__(Settlement)
            probe.__dict__.update(s.__dict__)
            probe.crime_rate = Entry(label, "")
            levels.append(sf.crime_level(probe))
        assert levels == sorted(levels) and levels[0] == 0 and levels[-1] == 4


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_every_kind_drawn_is_a_known_one(t):
    for sd in SEEDS:
        assert {f.kind for f in generated(t, sd).society.factions} <= set(ALL_KINDS)


def test_every_kind_is_reachable():
    reached = set()
    for sd in SEEDS:
        for t in T:
            reached |= {f.kind for f in generated(t, sd).society.factions}
        if reached >= set(KINDS):
            break  # every kind has been drawn: the other seeds cannot undo it
    assert reached >= set(KINDS)


def test_criminal_groups_follow_the_crime_rate():
    shown = Counter()
    for t, sd in all_cases():
        s = generate(t, sd)
        level = sf.crime_level(s)
        crim = [f for f in s.society.factions if f.kind == "criminal"]
        if level == 0:
            assert not crim, (t, sd)
        # a criminal group needs someone to lead it: in a few settlements everyone who fits
        # already leads another group
        leaders = {f.leader for f in s.society.factions}
        free = [
            pid
            for pid, info in sf._infos(s).items()
            if pid not in leaders and sf.fit("criminal", info, s) > 0
        ]
        if level == 4 and s.society.factions and free:
            assert crim, (t, sd)
        for f in crim:
            assert f.public == (s.leadership.label == sf.UNDERWORLD), (t, sd)
            shown[f.public] += 1
    assert shown[False] > 0


def test_influence_tells_the_factions_apart():
    for t, sd in all_cases():
        levels = Counter(f.influence for f in generated(t, sd).society.factions)
        share = max(2, -(-sum(levels.values()) // 5))  # one faction in five in a large settlement
        assert levels[5] <= 1, (t, sd)
        assert all(levels[n] <= share for n in (2, 3, 4)), (t, sd)


def test_factions_that_share_people_are_not_at_odds():
    for t, sd in all_cases():
        so = generate(t, sd).society
        groups = {f.id: {f.leader, *f.members} for f in so.factions}
        for r in so.relations:
            if r.source_type == r.target_type == "faction" and r.kind in HOSTILE_KINDS:
                assert not groups[r.source] & groups[r.target], (t, sd, r)


def test_leaders():
    for t, sd in all_cases():
        so = generate(t, sd).society
        leaders = [f.leader for f in so.factions]
        assert len(set(leaders)) == len(leaders), (t, sd)
        for f in so.factions:
            assert sf.fit(f.kind, sf._infos(generate(t, sd))[f.leader], generate(t, sd)) > 0
        people = {p.id: p for p in so.people}
        law = {p.id for p in so.people if p.role == "law"}
        for f in so.factions:
            if f.kind == "criminal" and f.leader in law:
                assert any(
                    r.kind in ("alliance", "blackmail", "shared_secret")
                    and not r.known
                    and "faction" in (r.source_type, r.target_type)
                    for r in so.relations
                ), (t, sd)
        assert people


def test_ruler_faction_is_not_the_weakest():
    for t, sd in all_cases():
        so = generate(t, sd).society
        rulers = {p.id for p in so.people if p.role == "ruler"}
        mine = [f for f in so.factions if f.leader in rulers]
        others = [f for f in so.factions if f not in mine]
        for f in mine:
            assert (
                not others
                or f.influence > min(o.influence for o in others)
                or all(o.influence == 5 for o in others)
            ), (t, sd)


def test_relations_invariants():
    for t, sd in all_cases():
        s = generate(t, sd)
        so = s.society
        people = {p.id: p for p in so.people}
        n = len(so.relations)
        hidden = sum(not r.known for r in so.relations)
        if n >= 2:
            assert math.ceil(n / 4) <= hidden <= n // 2, (t, sd, n, hidden)
        # near two a faction and one a person (a hidden faction may push one over, from version 10)
        assert n <= 2 * len(so.factions) + len(so.people) + 2, (t, sd)
        pairs = set()
        for r in so.relations:
            key = frozenset({(r.source, r.source_type), (r.target, r.target_type)})
            assert key not in pairs, (t, sd, r)
            pairs.add(key)
            if r.kind in ALWAYS_SECRET:
                assert not r.known
            if r.kind == "love":
                a, b = people[r.source], people[r.target]
                assert a.family != b.family and min(a.age, b.age) >= 18
                spouses = {
                    f.id for f in so.families if any(m.kinship == "spouse" for m in f.members)
                }
                assert a.family not in spouses and b.family not in spouses, (t, sd)
            if "person" == r.source_type == r.target_type and r.kind != "loyalty":
                pass
        hidden_ids = {f.id for f in so.factions if not f.public}
        for r in so.relations:
            if hidden_ids & {r.source, r.target}:
                assert not r.known
        ends = {(r.source_type, r.source) for r in so.relations} | {
            (r.target_type, r.target) for r in so.relations
        }
        for f in so.factions:
            assert ("faction", f.id) in ends, (t, sd)
        if len({p.family for p in so.people}) > 1:
            for p in so.people:
                assert ("person", p.id) in ends, (t, sd, p.id)


def test_names_goals_methods_reasons_have_enough():
    for kind in KINDS:
        assert len(NAMES[kind]) >= 20 and len(GOALS[kind]) >= 10 and len(METHODS[kind]) >= 10
        for en, es in NAMES[kind]:
            assert en and es
    for kind, pairs in PAIRS.items():
        for pair in pairs:
            assert len(REASONS[kind, pair]) >= 8, (kind, pair)


def test_names_do_not_repeat_a_place():
    for t, sd in all_cases():
        s = generate(t, sd)
        places = {p.name.en for p in s.notable_places} | {p.name.es for p in s.notable_places}
        for f in s.society.factions:
            assert f.name.en not in places and f.name.es not in places
        assert len({f.name.en for f in s.society.factions}) == len(s.society.factions)


def _person(name, gender):
    return Person(
        id=name, name=name, gender=gender, age=30, family="f", profession=LocalizedText("x", "x"),
        role="keeper", trait=LocalizedText("x", "x"), motivation=LocalizedText("x", "x"),
        secret=LocalizedText("x", "x"),
    )  # fmt: skip


def _faction(name_en, name_es):
    return Faction(
        id="faction-x", kind="guild", name=LocalizedText(name_en, name_es), leader="a",
        members=[], goal=LocalizedText("x", "x"), method=LocalizedText("x", "x"),
    )  # fmt: skip


def test_every_reason_renders_for_all_genders():
    for (kind, pair), reasons in REASONS.items():
        for index in range(len(reasons)):
            for ga in "fm":
                for gb in "fm":
                    ends = []
                    for slot, actor_type, g in ((0, pair[0], ga), (1, pair[1], gb)):
                        name = "Aria" if slot == 0 else "Bram"
                        if actor_type == "f":
                            ends.append(_faction("The Grey Ledger", "El Libro Gris"))
                        else:
                            ends.append(_person(name, g))
                    out = render_reason(kind, pair, index, ends[0], ends[1])
                    for text in (out.en, out.es):
                        for bad in "<>{}[]|":
                            assert bad not in text, (kind, pair, index, text)
                        assert text[0].isupper() and text.endswith(".")
                    if pair[0] == "p":
                        assert "Aria" in out.en and "Aria" in out.es
                    if pair[1] == "p":
                        assert "Bram" in out.en and "Bram" in out.es


def _secret_strings(s: Settlement, language: Language) -> list[str]:
    hidden = {f.id: f for f in s.society.factions if not f.public}
    out = [f.name.get(language) for f in hidden.values()]
    out += [f.method.get(language) for f in s.society.factions]
    out += [r.reason.get(language) for r in s.society.relations if not r.known]
    return out


def test_no_leak_in_the_public_text():
    for t, sd in all_cases()[::7]:
        s = generate(t, sd)
        for language in (Language.EN, Language.ES):
            public = lore_text(s, language, players=True)
            for secret in _secret_strings(s, language):
                assert secret not in public, (t, sd, secret)
            master = lore_text(s, language)
            assert public in master
            for secret in _secret_strings(s, language):
                assert secret in master, (t, sd, secret)


def test_players_json_has_no_hidden_data():
    g = EnclaveGenerator()
    for t, sd in all_cases()[::5]:
        s = generate(t, sd)
        data = json.loads(g.export_to_json(s, players=True))["society"]
        hidden = {f.id for f in s.society.factions if not f.public}
        text = json.dumps(data)
        for f in s.society.factions:
            if not f.public:
                assert f.id not in text and f.name.en not in text
            assert f.method.en not in text
        ids = {f["id"] for f in data["factions"]}
        assert ids == {f.id for f in s.society.factions} - hidden
        people = {p["id"] for p in data["people"]}
        for f in data["factions"]:
            assert f["leader"] in people and set(f["members"]) <= people and f["public"]
        for r in data["relations"]:
            assert r["known"]
            for end, kind in ((r["source"], r["source_type"]), (r["target"], r["target_type"])):
                assert end in (people if kind == "person" else ids)
        assert len(data["relations"]) == sum(
            r.known and not ({r.source, r.target} & hidden) for r in s.society.relations
        )


def test_hidden_factions_exist_somewhere():
    assert any(not f.public for t, sd in all_cases() for f in generate(t, sd).society.factions)


@pytest.mark.parametrize("language", [Language.EN, Language.ES])
def test_section_follows_people_and_precedes_rumours(language):
    for t, sd in all_cases()[::9]:
        s = generate(t, sd)
        text = s.lore.get(language)
        section = _es(faction_lore.factions_section(s, language), language)
        if not section:
            continue
        assert section in text
        assert text.index(section) > text.index("PEOPLE" if language is Language.EN else "GENTE")
        if "RUMOURS" in text or "RUMORES" in text:
            assert text.index(section) < text.index(
                "RUMOURS" if language is Language.EN else "RUMORES"
            )


def test_spanish_agreement_marks_resolved():
    for t, sd in all_cases()[::4]:
        s = generate(t, sd)
        for f in faction_lore.public_factions(s):
            para = faction_lore.faction_paragraph(s, f, 0, Language.ES)
            assert "{" not in para and "|" not in para
    assert agree("{a|b}", "f") == "b"


@pytest.mark.parametrize("t", list(T), ids=lambda t: t.name)
def test_public_factions_state_only_presentable_goals(t):
    from fantasy_lore.factions.goals import PRIVATE

    for sd in SEEDS:
        for f in generate(t, sd).society.factions:
            if f.public:
                private = {GOALS[f.kind][i][1] for i in PRIVATE.get(f.kind, ())}
                assert f.goal.en not in private, (t, sd, f.goal.en)


def test_every_private_goal_is_an_index_of_its_kind_and_enough_are_left():
    from fantasy_lore.factions.goals import PRIVATE

    for kind, indexes in PRIVATE.items():
        assert all(0 <= i < len(GOALS[kind]) for i in indexes)
        assert len(GOALS[kind]) - len(indexes) >= 5
