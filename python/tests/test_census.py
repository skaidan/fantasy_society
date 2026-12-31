"""Society, step 4: the census of a village (everybody, in households)."""

import dataclasses
import json
import time

import pytest
from support import (
    PROFILE_DIR,
    PROFILES,
    SYSTEM,
    generate,
    generate_uncached,
    profile_of,
    tiny_profile,
)

from fantasy_lore import SettlementType
from fantasy_lore.cli import main
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.models import Settlement
from fantasy_lore.society_census import (
    MAX_POPULATION,
    POPULATION_RANGES,
    CensusError,
    build_census,
)
from fantasy_lore.society_family import MAX_MOTHER_AGE, MIN_PARENT_GAP
from fantasy_lore.society_prof_more import KEEPER_ALTS
from fantasy_lore.society_roles import KEEPERS

T = SettlementType
SEEDS = range(1, 61)


def village(seed, profile=None, census=True) -> Settlement:
    return generate(T.VILLAGE, seed, profile, census=census)


def people_of(s):
    return [m for h in s.society.census for m in h.members]


# -- off by default ---------------------------------------------------------------------------


@pytest.mark.parametrize("name", [None, *PROFILES])
@pytest.mark.parametrize("stype", list(T))
def test_without_the_option_there_is_no_census(stype, name):
    profile = profile_of(name) if name else None
    for seed in range(1, 41):
        s = generate(stype, seed, profile)
        assert s.society.census == []
        assert "census" not in settlement_to_dict(s)["society"]
        assert "CENSUS" not in settlement_full(s, Language.EN)
        assert "CENSUS" not in s.lore.en and "CENSO" not in s.lore.es


@pytest.mark.parametrize("stype", [t for t in T if t is not T.VILLAGE])
def test_other_types_refuse_the_census(stype):
    with pytest.raises(ValueError, match="villages"):
        SYSTEM.generate_settlement(stype, seed=3, census=True)
    with pytest.raises(CensusError):
        build_census(SYSTEM.generate_settlement(stype, seed=3))


def test_a_map_above_a_thousand_has_no_census():
    for name in PROFILES:
        with pytest.raises(ValueError, match="1000"):
            SYSTEM.generate_settlement(T.VILLAGE, seed=3, profile=profile_of(name), census=True)
    over = tiny_profile(600, 401)
    with pytest.raises(ValueError, match="1001"):
        village(3, over)
    assert village(3, tiny_profile(600, 400)).society.census


# -- determinism and independence -------------------------------------------------------------


def test_the_census_is_deterministic():
    for seed in (1, 7, 42):
        first = generate_uncached(T.VILLAGE, seed, census=True)
        assert (
            first.society.census == generate_uncached(T.VILLAGE, seed, census=True).society.census
        )
    profile = tiny_profile(30, 0, 80, 120)
    first = generate_uncached(T.VILLAGE, 5, profile, census=True)
    assert (
        first.society.census == generate_uncached(T.VILLAGE, 5, profile, census=True).society.census
    )


@pytest.mark.parametrize("which", range(3))  # no profile, then the two tiny ones
def test_the_census_only_adds(which):
    """Every other field, the key characters, factions, relations and rumours are as they were."""
    profiles = [None, tiny_profile(30, 0, 80, 120), tiny_profile(200, 5, 40)]
    for profile in profiles[which : which + 1]:
        for seed in SEEDS:
            a, b = village(seed, profile), village(seed, profile, census=False)
            assert a.society.census and not b.society.census
            for f in dataclasses.fields(Settlement):
                if f.name == "lore":
                    assert a.lore.en.startswith(
                        b.lore.en.split("\n\nRUMOURS")[0].split("\n\nCENSUS")[0]
                    )
                elif f.name == "society":
                    for g in ("people", "families", "factions", "relations"):
                        assert getattr(a.society, g) == getattr(b.society, g), (seed, g)
                else:
                    assert getattr(a, f.name) == getattr(b, f.name), (seed, f.name)
            da, db = settlement_to_dict(a), settlement_to_dict(b)
            for d in (da, db):
                d["society"].pop("census", None)
                del d["lore"]
            assert da == db


# -- how many people --------------------------------------------------------------------------


def test_the_population_follows_the_size():
    seen = set()
    for seed in range(1, 151):
        s = village(seed)
        pop = len(people_of(s))
        low, high = POPULATION_RANGES[s.size.label]
        seen.add(s.size.label)
        assert low <= pop <= MAX_POPULATION
        in_families = sum(len(f.members) for f in s.society.families)
        assert pop <= max(high, in_families), (seed, s.size.label, pop)
    assert len(seen) >= 4


def test_the_ranges_are_ordered_and_never_above_a_thousand():
    ranges = list(POPULATION_RANGES.values())
    assert max(high for _, high in ranges) == MAX_POPULATION
    assert all(low < high for low, high in ranges)
    assert all(a[1] <= b[0] for a, b in zip(ranges, ranges[1:], strict=False))


MAPS = [(30, 0, 80, 120), (500,), (2, 3, 4), (150, 150, 0, 150, 1), (300, 700)]


@pytest.mark.parametrize("populations", MAPS)
def test_each_district_holds_exactly_its_inhabitants(populations):
    profile = tiny_profile(*populations)
    for seed in range(1, 31):
        s = village(seed, profile)
        assert len(people_of(s)) == sum(populations)
        for i, n in enumerate(populations):
            held = sum(len(h.members) for h in s.society.census if h.district == i)
            assert held == n, (seed, i)
        assert all(h.district is not None for h in s.society.census)


# -- households -------------------------------------------------------------------------------


def census_sweep():
    for seed in SEEDS:
        yield village(seed)
    for seed in range(1, 21):
        yield village(seed, tiny_profile(40, 90, 0, 160))


def test_ages_and_kinship_are_plausible():
    for s in census_sweep():
        for h in s.society.census:
            head, *rest = h.members
            where = (s.seed, h.id)
            assert head.kinship == "head" and head.age >= 18, where
            assert all(m.kinship != "head" for m in rest), where
            children = [m.age for m in rest if m.kinship == "child"]
            mothers = [
                m.age for m in h.members if m.gender == "f" and m.kinship in ("head", "spouse")
            ]
            for m in rest:
                assert 0 <= m.age <= 92, where
                if m.kinship == "child":
                    assert (
                        min(x.age for x in h.members if x.kinship in ("head", "spouse")) - m.age
                        >= MIN_PARENT_GAP
                    ), where
                    if len(mothers) == 1:
                        assert mothers[0] - m.age <= MAX_MOTHER_AGE, where
                elif m.kinship == "parent":
                    assert m.age - head.age >= MIN_PARENT_GAP, where
                elif m.kinship == "spouse":
                    assert abs(m.age - head.age) <= 15 and m.age >= 16, where
                elif m.kinship == "sibling":
                    assert abs(m.age - head.age) <= 14, where
                elif m.kinship == "grandchild":
                    assert children and min(children) - m.age >= MIN_PARENT_GAP, where
            assert len(h.members) >= 1, where


def test_the_age_pyramid_is_that_of_a_village_of_old():
    ages = [m.age for s in census_sweep() for m in people_of(s)]
    children = sum(a < 12 for a in ages) / len(ages)
    elders = sum(a >= 65 for a in ages) / len(ages)
    assert 0.15 <= children <= 0.35
    assert 0.03 <= elders <= 0.15
    sizes = [len(h.members) for s in census_sweep() for h in s.society.census]
    assert 3 <= sum(sizes) / len(sizes) <= 5


def test_the_families_of_the_key_characters_are_households_as_they_are():
    for s in census_sweep():
        houses = {h.id: h for h in s.society.census}
        for f in s.society.families:
            h = houses[f.id]
            assert (h.surname, h.standing, h.district) == (f.surname, f.standing, f.district)
            mine = [(m.name, m.gender, m.age, m.kinship, m.person) for m in h.members]
            assert mine == [(m.name, m.gender, m.age, m.kinship, m.person) for m in f.members]
        for p in s.society.people:
            resident = next(m for m in people_of(s) if m.person == p.id)
            assert resident.occupation == p.profession


def test_standing_follows_the_wealth():
    poor = [village(seed) for seed in SEEDS]
    poor = [s for s in poor if s.wealth.label in ("No resources", "Impoverished")]
    for s in poor:
        new = [h for h in s.society.census if h.id not in {f.id for f in s.society.families}]
        assert all(h.standing in ("poor", "common", "craft") for h in new)


def test_names_do_not_repeat_and_surnames_are_shared_by_the_household():
    related = 0
    for s in census_sweep():
        names = [m.name for m in people_of(s)]
        assert len(names) == len(set(names)), s.seed
        ids = [h.id for h in s.society.census]
        assert len(ids) == len(set(ids)), s.seed
        for h in s.society.census:
            assert all(m.name.endswith(" " + h.surname) for m in h.members), (s.seed, h.id)
        surnames = [h.surname for h in s.society.census]
        related += len(surnames) - len(set(surnames))
    assert related > 0


# -- work -------------------------------------------------------------------------------------


def test_children_have_no_trade_and_every_adult_has_one():
    for s in census_sweep():
        for m in people_of(s):
            if m.age < 12:
                assert not m.occupation.en, (s.seed, m.name)
            else:
                assert m.occupation.en and m.occupation.es, (s.seed, m.name, m.age)
            if m.occupation.en in ("retired",):
                assert m.age >= 65


def _names_of(kind):
    """The professions that may staff a place: the old one and, from content 11, the others."""
    profs = [KEEPERS[kind], *KEEPER_ALTS.get(kind, ())]
    return {name for prof in profs for name in (prof.en_m, prof.en_f)}


def test_every_shop_service_and_place_of_worship_has_a_worker():
    for s in census_sweep():
        trades = [m.occupation.en for m in people_of(s)]
        wanted = [*s.shops, *s.services, *s.worship_places]
        for kind in set(wanted):
            if kind not in KEEPERS:
                continue
            names = _names_of(kind)
            have = sum(t in names for t in trades)
            assert have >= 1, (s.seed, kind)
        for p in s.notable_places:
            names = _names_of(p.kind)
            assert any(t in names for t in trades), (s.seed, p.kind)


# -- output -----------------------------------------------------------------------------------


def test_the_json_round_trips_and_is_absent_without_the_census():
    for profile in (None, tiny_profile(60, 120)):
        s = village(9, profile)
        data = settlement_to_dict(s)
        assert json.loads(json.dumps(data, ensure_ascii=False)) == data
        census = data["society"]["census"]
        assert len(census) == len(s.society.census)
        first = census[0]
        assert set(first) == {"id", "surname", "standing", "members", "district"}
        assert set(first["members"][0]) == {
            "name", "gender", "age", "kinship", "occupation", "person", "glance"
        }  # fmt: skip
        assert set(first["members"][0]["occupation"]) == {"en", "es"}
    assert "census" not in settlement_to_dict(village(9, census=False))["society"]


def test_the_lore_tells_the_totals_in_both_languages():
    s = village(42)
    pop, homes = len(people_of(s)), len(s.society.census)
    assert f"The census counts {pop} people in {homes} households" in s.lore.en
    assert f"El censo cuenta {pop} personas repartidas en {homes} hogares" in s.lore.es
    assert "CENSUS:" in s.lore.en and "CENSO:" in s.lore.es
    for name in (m.name for m in people_of(s) if not m.person):
        assert name not in s.lore.en


def test_the_full_report_lists_the_census_in_both_languages():
    s = village(42)
    en, es = settlement_full(s, Language.EN), settlement_full(s, Language.ES)
    assert "\nCENSUS\n" in en and "\nCENSO\n" in es
    assert "By occupation:" in en and "Por oficio:" in es
    assert "By district" not in en
    for m in people_of(s):
        assert m.name in en and m.name in es
    mapped = settlement_full(village(42, tiny_profile(60, 120)), Language.EN)
    assert "By district:" in mapped


def test_the_players_copy_keeps_the_census_and_leaks_nothing():
    for seed in SEEDS:
        s = village(seed)
        data = settlement_to_dict(s, players=True)
        assert len(data["society"]["census"]) == len(s.society.census)
        text = json.dumps(data["society"]["census"], ensure_ascii=False)
        report = settlement_full(s, Language.EN, players=True) + settlement_full(
            s, Language.ES, players=True
        )
        for p in s.society.people:
            assert p.secret.en not in text and p.secret.es not in text
            assert p.secret.en not in report and p.secret.es not in report
        for f in s.society.factions:
            assert f.method.en not in text
            if not f.public:
                assert f.name.en not in text and f.name.en not in report


# -- speed ------------------------------------------------------------------------------------


def test_a_thousand_people_take_under_two_seconds():
    s = village(11, tiny_profile(*[100] * 10), census=False)
    started = time.perf_counter()
    houses = build_census(s)
    assert time.perf_counter() - started < 2
    assert sum(len(h.members) for h in houses) == 1000


# -- the command line -------------------------------------------------------------------------


def run(capsys, *argv):
    code = main(list(argv))
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def test_cli_census_for_a_village(capsys):
    code, out, _ = run(capsys, "generate", "-t", "VILLAGE", "-s", "42", "--census", "--lang", "es")
    assert code == 0 and "\nCENSO\n" in out
    code, out, _ = run(capsys, "generate", "-t", "VILLAGE", "-s", "42", "-f", "json", "--census")
    assert code == 0 and json.loads(out)["society"]["census"]
    code, out, _ = run(capsys, "generate", "-t", "VILLAGE", "-s", "42", "-f", "json")
    assert code == 0 and "census" not in json.loads(out)["society"]


@pytest.mark.parametrize("stype", ["CITY", "VILLA", "CAPITAL", "TRADING_POST", "FORTIFICATION"])
def test_cli_census_is_not_available_for_other_types(capsys, stype):
    code, out, err = run(capsys, "generate", "-t", stype, "-s", "3", "--census")
    assert code == 2 and not out
    assert "census" in err and "villages" in err


def test_cli_census_above_a_thousand_fails(capsys):
    path = PROFILE_DIR / "moonlight.json"
    code, out, err = run(capsys, "generate", "-t", "VILLAGE", "--profile", str(path), "--census")
    assert code == 2 and not out
    assert "1000" in err


def test_cli_census_without_a_type_makes_a_village(capsys):
    code, out, _ = run(capsys, "generate", "-s", "5", "-f", "json", "--census")
    data = json.loads(out)
    assert code == 0 and data["settlement_type"] == "village" and data["society"]["census"]
