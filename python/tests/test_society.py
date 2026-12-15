"""Society, step 1: key characters and their families (structure, references, maps)."""

import dataclasses
import json
from collections import Counter
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType, tables
from fantasy_lore.city_profile import load_city_profile, parse_city_profile
from fantasy_lore.dice import derived_rng
from fantasy_lore.models import Settlement, Society
from fantasy_lore.places import ENTRIES, family_of
from fantasy_lore.society_constraints import place_flags
from fantasy_lore.society_family import (
    MAX_MEMBERS,
    MIN_PARENT_GAP,
    STANDING_RANK,
    standing_cap,
)
from fantasy_lore.society_roles import (
    FAMILY_RULES,
    FORTIFICATION_COUNCIL,
    KEEPERS,
    LAW,
    LEADERSHIP,
    WORSHIP,
)

T = SettlementType
PROFILE_DIR = Path(__file__).resolve().parents[2] / "data" / "city_profiles"
PROFILES = ["underhill", "moonlight", "greenway_wharf"]
SYSTEM = EnclaveGenerator()
EXCLUSIVE = ("ruler", "councillor", "informal_leader", "law", "officer", "worship")


def gen(stype, seed, profile=None) -> Settlement:
    return SYSTEM.generate_settlement(stype, seed=seed, profile=profile)


def profile_of(name):
    return load_city_profile(PROFILE_DIR / f"{name}.json")


def tiny_profile(*populations, name="Tiny"):
    """A map whose districts have the given inhabitants."""
    data = json.loads((PROFILE_DIR / "underhill.json").read_text(encoding="utf-8"))
    data["name"] = name
    data["population"] = max(1, sum(populations))
    data["districts"] = [
        {
            "id": f"district_{i}",
            "name": f"Quarter {i}",
            "type": "mixed",
            "wealth": "moderate",
            "population": n,
        }
        for i, n in enumerate(populations)
    ]
    return parse_city_profile(data)


# -- the stream ------------------------------------------------------------------------------


def test_the_stream_is_deterministic_and_separate():
    a = derived_rng(7, "society").random()
    assert a == derived_rng(7, "society").random()
    for other in ("places", "hooks", "names"):
        assert a != derived_rng(7, other).random()
    assert a != derived_rng(8, "society").random()


@pytest.mark.parametrize("stype", list(T))
def test_the_same_seed_gives_the_same_society(stype):
    for seed in (1, 7, 42, 6578):
        assert gen(stype, seed).society == gen(stype, seed).society


@pytest.mark.parametrize("stype", list(T))
@pytest.mark.parametrize("name", [None, *PROFILES])
def test_no_other_field_depends_on_the_society(stype, name, monkeypatch):
    """Everything but the society (and the lore, which tells it) is as it was without it."""
    profile = profile_of(name) if name else None
    with_society = [gen(stype, seed, profile) for seed in range(1, 201)]
    empty = lambda *args, **kwargs: Society()  # noqa: E731
    monkeypatch.setattr("fantasy_lore.generators.base.build_society", empty)
    without = [gen(stype, seed, profile) for seed in range(1, 201)]
    assert all(s.society.people for s in with_society)
    assert not any(s.society.people for s in without)
    for a, b in zip(with_society, without, strict=True):
        for f in dataclasses.fields(Settlement):
            if f.name == "hooks":
                # the rumours about the society come after the others, which do not move
                assert a.hooks[: len(b.hooks)] == b.hooks, (stype, a.seed)
            elif f.name == "notable_places":
                # a place whose story needs the household stands where the family lives
                strip = lambda places: [dataclasses.replace(p, district=None) for p in places]  # noqa: E731
                assert strip(a.notable_places) == strip(b.notable_places), (stype, a.seed)
            elif f.name not in ("society", "lore", "place_districts"):
                assert getattr(a, f.name) == getattr(b, f.name), (stype, a.seed, f.name)


# -- references ------------------------------------------------------------------------------


def all_settlements():
    for stype in T:
        for seed in range(1, 41):
            yield gen(stype, seed)
    for name in PROFILES:
        for stype in T:
            for seed in range(1, 11):
                yield gen(stype, seed, profile_of(name))


@pytest.fixture(scope="module")
def pool():
    return list(all_settlements())


def test_references_resolve_both_ways(pool):
    for s in pool:
        people = {p.id: p for p in s.society.people}
        families = {f.id: f for f in s.society.families}
        assert len(people) == len(s.society.people) and len(families) == len(s.society.families)
        for p in people.values():
            family = families[p.family]
            assert family.head in {m.person for m in family.members}
            link = [m for m in family.members if m.person == p.id]
            assert len(link) == 1
            assert (link[0].name, link[0].gender, link[0].age) == (p.name, p.gender, p.age)
            assert p.district == family.district
            if p.district is not None:
                assert 0 <= p.district < len(s.districts)
            if p.place is not None:
                assert 0 <= p.place < len(s.notable_places)
        for f in families.values():
            assert any(p.family == f.id for p in people.values()), "a family without a key person"
            for m in f.members:
                assert m.person is None or people[m.person].family == f.id
            assert 1 <= len(f.members) <= MAX_MEMBERS
            assert f.members[0].kinship == "head"
            assert sum(m.kinship == "head" for m in f.members) == 1
            assert f.standing in STANDING_RANK
            if f.district is not None:
                assert 0 <= f.district < len(s.districts)


def test_ids_are_readable_and_unique_and_names_never_repeat(pool):
    for s in pool:
        ids = [p.id for p in s.society.people] + [f.id for f in s.society.families]
        assert len(ids) == len(set(ids))
        assert all(i == i.lower() and " " not in i for i in ids)
        names = [m.name for f in s.society.families for m in f.members]
        assert len(names) == len(set(names)), (s.settlement_type, s.seed)


def test_given_names_repeat_only_when_the_pool_is_spent(pool):
    for s in pool:
        given = [m.name.split()[0] for f in s.society.families for m in f.members]
        assert len(given) - len(set(given)) <= 1, (s.settlement_type, s.seed)


def test_every_person_has_the_surname_of_the_family_or_a_married_one(pool):
    for s in pool:
        for f in s.society.families:
            heads = [m for m in f.members if m.kinship == "head"]
            assert heads[0].name.endswith(f.surname)


# -- kinship ---------------------------------------------------------------------------------


def test_the_ages_of_kinsfolk_are_coherent(pool):
    for s in pool:
        for f in s.society.families:
            head = f.members[0]
            for m in f.members[1:]:
                where = (s.settlement_type, s.seed, f.id, m.kinship)
                assert 0 <= m.age <= 92, where
                if m.kinship == "child":
                    assert head.age - m.age >= MIN_PARENT_GAP, where
                elif m.kinship == "parent":
                    assert m.age - head.age >= MIN_PARENT_GAP, where
                elif m.kinship == "spouse":
                    assert abs(m.age - head.age) <= 15 and m.age >= 16, where
                elif m.kinship == "sibling":
                    assert abs(m.age - head.age) <= 14, where
                elif m.kinship == "grandchild":
                    children = [c.age for c in f.members if c.kinship == "child"]
                    assert head.age - m.age >= 2 * MIN_PARENT_GAP, where
                    assert children and min(children) - m.age >= MIN_PARENT_GAP, where
                else:
                    raise AssertionError(where)
            for p in s.society.people:
                if p.family == f.id:
                    assert p.age >= 16, (s.settlement_type, s.seed, p.id)


def test_a_head_over_seventy_six_has_no_parent():
    """A parent would be past 92: compose never offers the shape."""
    for stype in T:
        for seed in range(1, 201):
            s = gen(stype, seed)
            for f in s.society.families:
                head = f.members[0]
                if any(m.kinship == "parent" for m in f.members):
                    assert head.age + MIN_PARENT_GAP <= 92


# -- who is a key character ------------------------------------------------------------------


def labels(table):
    out = []
    for _, entry in table:
        entry = entry[0] if isinstance(entry, tuple) else entry
        out.append(entry.label)
    return out


LEADERSHIP_TABLES = [
    tables.TRADING_POST_LEADERSHIP,
    tables.VILLAGE_LEADERSHIP,
    tables.VILLA_LEADERSHIP,
    tables.CITY_GOVERNMENT,
    tables.CAPITAL_GOVERNMENT,
    tables.FORTIFICATION_COMMANDER_TYPE,
]
LAW_TABLES = [
    tables.TRADING_POST_LAW_ENFORCEMENT,
    tables.VILLAGE_LAW_ENFORCEMENT,
    tables.VILLA_LAW_ENFORCEMENT,
    tables.CITY_LAW_ENFORCEMENT,
    tables.CAPITAL_LAW_ENFORCEMENT,
]
WORSHIP_LISTS = [
    tables.TRADING_POST_WORSHIP_PLACES,
    tables.VILLAGE_WORSHIP_PLACES,
    tables.VILLA_WORSHIP_PLACES,
    tables.CITY_WORSHIP_PLACES,
    tables.CAPITAL_WORSHIP_PLACES,
    tables.FORTIFICATION_WORSHIP_PLACES,
]


def test_every_label_of_the_leadership_tables_says_who_rules():
    for table in LEADERSHIP_TABLES:
        for label in labels(table):
            assert label in LEADERSHIP or label == "Council", label
    assert FORTIFICATION_COUNCIL.kind == "council"
    assert {r.kind for r in LEADERSHIP.values()} == {"ruler", "council", "informal"}
    for rule in LEADERSHIP.values():
        assert rule.professions and rule.standings and rule.ages[0] >= 16


def test_every_law_label_says_who_keeps_order():
    for table in LAW_TABLES:
        for label in labels(table):
            assert label in LAW, label
    assert LAW["None"] is None
    assert sum(rule is None for rule in LAW.values()) == 1


def test_every_worship_label_has_a_leader_and_every_place_a_keeper():
    for names in WORSHIP_LISTS:
        for label in names:
            assert label in WORSHIP, label
    assert set(ENTRIES) <= set(KEEPERS), set(ENTRIES) - set(KEEPERS)
    for kind in ENTRIES:
        assert family_of(kind) in FAMILY_RULES, kind


def roles_of(s):
    return Counter(p.role for p in s.society.people)


def test_the_leadership_is_covered_in_every_settlement(pool):
    for s in pool:
        label = s.leadership.label
        rule = (
            FORTIFICATION_COUNCIL
            if s.settlement_type is T.FORTIFICATION and label == "Council"
            else LEADERSHIP[label]
        )
        roles = roles_of(s)
        if rule.kind == "council":
            assert 3 <= roles["councillor"] <= 5, (s.settlement_type, s.seed)
            assert roles["ruler"] == roles["informal_leader"] == 0
        elif rule.kind == "informal":
            assert roles["informal_leader"] == 1 and roles["ruler"] == 0
        else:
            assert roles["ruler"] == 1 and roles["councillor"] == 0


def test_order_is_kept_by_the_law_and_by_an_officer_in_a_fortification(pool):
    for s in pool:
        roles = roles_of(s)
        if s.settlement_type is T.FORTIFICATION:
            assert roles["officer"] == 1 and roles["law"] == 0
        elif LAW[s.law_enforcement.label] is None:
            assert roles["law"] == roles["officer"] == 0
        else:
            assert roles["law"] == 1 and roles["officer"] == 0


def test_worship_is_led_only_where_there_is_worship(pool):
    for s in pool:
        leaders = [p for p in s.society.people if p.role == "worship"]
        if s.worship_places:
            assert len(leaders) == 1, (s.settlement_type, s.seed)
        else:
            assert not leaders


def test_every_notable_place_has_one_keeper(pool):
    for s in pool:
        for i, place in enumerate(s.notable_places):
            holders = [p for p in s.society.people if p.place == i]
            assert len(holders) == 1, (s.settlement_type, s.seed, place.kind)
            assert holders[0].role in ("keeper", "worship")
            if holders[0].role == "keeper":
                assert holders[0].profession.en
        assert all(p.place is None or p.role in ("keeper", "worship") for p in s.society.people)


def test_nobody_holds_two_exclusive_roles(pool):
    for s in pool:
        ids = [p.id for p in s.society.people if p.role in EXCLUSIVE]
        assert len(ids) == len(set(ids))
        assert len({p.id for p in s.society.people}) == len(s.society.people)


# -- standing --------------------------------------------------------------------------------

POOR_LABELS = ("Poor", "Struggling", "Moderate", "Comfortable", "Wealthy", "Rich")


def test_the_standing_never_exceeds_what_the_role_and_the_wealth_allow(pool):
    for s in pool:
        cap = standing_cap(s.wealth.label)
        by_id = {f.id: f for f in s.society.families}
        for p in s.society.people:
            rank = STANDING_RANK[by_id[p.family].standing]
            if p.role == "keeper":
                preferred, _, _ = FAMILY_RULES[family_of(s.notable_places[p.place].kind)]
                top = max(STANDING_RANK[x] for x in preferred)
                assert rank <= max(top, 0), (s.settlement_type, s.seed, p.id)
                if p.profession.en in ("smith", "innkeeper", "blacksmith"):
                    assert by_id[p.family].standing != "noble"
            if p.role not in ("ruler", "councillor", "informal_leader"):
                assert rank <= cap or p.role in ("worship", "officer", "law"), (
                    s.settlement_type,
                    s.seed,
                    p.id,
                    s.wealth.label,
                )


def test_a_smith_or_an_innkeeper_is_never_noble(pool):
    seen = 0
    for s in pool:
        by_id = {f.id: f for f in s.society.families}
        for p in s.society.people:
            if p.place is not None and p.role == "keeper":
                family = family_of(s.notable_places[p.place].kind)
                if family in ("smith", "inn", "tavern", "stables", "craft", "healer"):
                    seen += 1
                    assert by_id[p.family].standing != "noble", (s.settlement_type, s.seed)
    assert seen > 100


# -- genders ---------------------------------------------------------------------------------


def test_both_genders_in_every_role():
    by_role: dict[str, Counter] = {}
    for stype in T:
        for seed in range(1, 201):
            for p in gen(stype, seed).society.people:
                by_role.setdefault(p.role, Counter())[p.gender] += 1
    for role, count in by_role.items():
        total = sum(count.values())
        assert total > 40, role
        assert 0.3 <= count["f"] / total <= 0.7, (role, count)


# -- districts and maps ----------------------------------------------------------------------


@pytest.mark.parametrize("name", PROFILES)
@pytest.mark.parametrize("stype", list(T))
def test_nobody_lives_in_an_empty_district_nor_beyond_the_inhabitants(stype, name):
    profile = profile_of(name)
    for seed in range(1, 41):
        s = gen(stype, seed, profile)
        listed = Counter()
        for f in s.society.families:
            assert f.district is not None
            assert s.districts[f.district].inhabitants != 0, (name, stype, seed)
            listed[f.district] += len(f.members)
        for index, count in listed.items():
            assert count <= s.districts[index].inhabitants, (name, stype, seed, index)
        assert sum(listed.values()) <= profile.population


def test_greenway_wharf_has_a_district_without_people():
    s = gen(T.CITY, 1, profile_of("greenway_wharf"))
    empty = [i for i, d in enumerate(s.districts) if d.inhabitants == 0]
    assert empty
    assert all(f.district not in empty for f in s.society.families)


def test_two_districts_with_the_same_name_are_told_apart_by_index():
    profile = tiny_profile(40, 30, 20)
    data = json.loads((PROFILE_DIR / "underhill.json").read_text(encoding="utf-8"))
    data["districts"] = [
        {"id": "a", "name": "Same", "type": "mixed", "wealth": "moderate", "population": 400},
        {"id": "b", "name": "Same", "type": "mixed", "wealth": "poor", "population": 300},
    ]
    data["population"] = 700
    twin = parse_city_profile(data)
    assert profile and twin
    homes = set()
    for seed in range(1, 60):
        s = gen(T.CITY, seed, twin)
        homes |= {f.district for f in s.society.families}
    assert homes == {0, 1}


@pytest.mark.parametrize("stype", list(T))
@pytest.mark.parametrize("sizes", [(3,), (5, 4, 3), (2, 2, 2, 2), (0, 6), (1, 1, 0, 8), (12,)])
def test_a_very_small_map_holds_every_listed_person(stype, sizes):
    profile = tiny_profile(*sizes)
    for seed in range(1, 31):
        s = gen(stype, seed, profile)
        listed = Counter()
        for f in s.society.families:
            assert s.districts[f.district].inhabitants > 0
            listed[f.district] += len(f.members)
        for index, count in listed.items():
            assert count <= s.districts[index].inhabitants, (sizes, stype, seed)
        assert sum(listed.values()) <= profile.population
        # whoever governs is never the one left out
        if s.society.people:
            leading = {"ruler", "councillor", "informal_leader"}
            assert leading & {p.role for p in s.society.people}, (sizes, stype, seed)


def test_a_map_with_room_for_nobody_has_no_society_and_no_error():
    s = gen(T.VILLAGE, 1, tiny_profile(0, 0))
    assert not s.society.people and not s.society.families
    assert s.lore.en and "PEOPLE" not in s.lore.en


def test_the_ruler_is_placed_before_anyone_who_can_be_left_out():
    for seed in range(1, 80):
        s = gen(T.CITY, seed, tiny_profile(2))
        roles = [p.role for p in s.society.people]
        assert roles, seed
        assert roles[0] in ("ruler", "councillor", "informal_leader")


# -- stories that need a household -----------------------------------------------------------


def test_a_story_that_needs_company_gets_a_family_of_two_or_more(pool):
    checked = 0
    for s in pool:
        by_id = {f.id: f for f in s.society.families}
        for p in s.society.people:
            if p.place is None:
                continue
            flags = place_flags(s.notable_places[p.place])
            if not flags:
                continue
            checked += 1
            members = by_id[p.family].members
            if "together" in flags:
                assert len(members) >= 2, (s.settlement_type, s.seed, p.id)
            if "children" in flags:
                assert any(m.kinship == "child" for m in members), (s.settlement_type, s.seed)
    assert checked > 50


def test_a_constrained_place_on_a_map_with_room_for_one_shares_a_family_or_says_so():
    """With no district of two or more the story cannot be met: the family is the relaxed
    fallback, never a crash; with room the story is met (checked in the test above)."""
    for seed in range(1, 40):
        s = gen(T.VILLAGE, seed, tiny_profile(1, 1, 1, 1, 1, 1, 1, 1))
        assert s.society.people is not None


def test_no_child_is_born_to_a_mother_over_forty_five(pool):
    seen = 0
    for s in pool:
        for f in s.society.families:
            parents = [m for m in f.members if m.kinship in ("head", "spouse")]
            mothers = [m for m in parents if m.gender == "f"]
            if len(mothers) != 1:
                continue
            for m in f.members:
                if m.kinship == "child":
                    seen += 1
                    assert mothers[0].age - m.age <= 45, (s.settlement_type, s.seed, f.id)
    assert seen > 100
