"""The other professions of the key characters and the other phrases for the labels of the tables:
both come from a stable hash (no random stream), and the texts are whole in both languages.
"""

import json

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.i18n import Language
from fantasy_lore.prose import en as prose_en
from fantasy_lore.prose import es as prose_es
from fantasy_lore.prose import variants as prose_more
from fantasy_lore.society import roles as society_prof_more
from fantasy_lore.society import roles as society_roles
from fantasy_lore.society import work as society_work
from fantasy_lore.society.notables import CALLING
from fantasy_lore.society.roles import Prof

SYSTEM = EnclaveGenerator()


def _all_profs() -> set[Prof]:
    found: set[Prof] = set()

    def walk(value) -> None:
        if isinstance(value, Prof):
            found.add(value)
        elif isinstance(value, dict):
            for v in value.values():
                walk(v)
        elif isinstance(value, society_roles.Rule):
            walk(value.professions)
        elif isinstance(value, (list, tuple)):
            for v in value:
                walk(v)

    for module in (society_roles, society_prof_more, society_work):
        for value in vars(module).values():
            walk(value)
    return found


def _without_version(settlement) -> str:
    data = settlement_to_dict(settlement)
    data.pop("content")
    return json.dumps(data, ensure_ascii=False, sort_keys=True)


def _people(settlement) -> set[str]:
    names = {p.profession.en for p in settlement.society.people}
    names |= {m.occupation.en for h in settlement.society.census for m in h.members}
    return names - {""}


# -- versions -------------------------------------------------------------------------------------


def _alternatives() -> set[Prof]:
    tables = (
        society_prof_more.KEEPER_ALTS,
        society_prof_more.LAW_ALTS,
        society_prof_more.LEADERSHIP_ALTS,
    )
    found = {prof for table in tables for alts in table.values() for prof in alts}
    return found | set(society_prof_more.OFFICER_ALTS)


def _new_professions() -> set[str]:
    return {n for prof in _alternatives() for n in (prof.en_m, prof.en_f)} - set(CALLING)


def test_there_are_many_new_professions():
    assert len(_new_professions()) > 100


def _people_of(kind, seed):
    return _people(
        SYSTEM.generate_settlement(kind, seed=seed, census=kind is SettlementType.VILLAGE)
    )


def test_settlements_show_the_other_professions():
    new = _new_professions()
    seen: set[str] = set()
    for seed in range(1, 40):
        for kind in SettlementType:
            seen |= _people_of(kind, seed) & new
        if len(seen) > 60:
            return  # enough of them: the rest of the seeds cannot show fewer
    assert len(seen) > 60


# -- the professions themselves ---------------------------------------------------------------------


def test_every_profession_has_four_forms_and_the_spanish_feminine_is_not_a_masculine_o():
    for prof in _all_profs():
        assert prof.en_m and prof.en_f and prof.es_m and prof.es_f, prof
        first = prof.es_m.split()[0]
        if first.endswith("o") and first not in ("sargento", "cabo", "oráculo"):
            assert prof.es_f != prof.es_m, prof


def test_the_alternatives_belong_to_a_slot_that_exists():
    for table, slots in (
        (society_prof_more.KEEPER_ALTS, society_roles.KEEPERS),
        (society_prof_more.LAW_ALTS, society_roles.LAW),
        (society_prof_more.LEADERSHIP_ALTS, society_roles.LEADERSHIP),
    ):
        assert set(table) <= set(slots)
        for alts in table.values():
            assert alts
    assert society_prof_more.OFFICER_ALTS
    for kind in society_roles.KEEPERS:
        assert society_prof_more.KEEPER_ALTS.get(kind), kind
    for label in society_roles.LEADERSHIP:
        assert society_prof_more.LEADERSHIP_ALTS.get(label), label


def test_the_pools_say_nothing_false_of_the_map():
    sea = ("shellfish", "beacon", "beachcomber", "harbour", "boatwright", "fish salter", "oarsman")
    river = ("ford keeper", "bargeman", "launderer", "bridge keeper", "fish trapper")
    mine = ("smelter", "ore ", "assayer")
    for place, jobs in society_work.BY_LOCATION.items():
        names = [job[0].en_m for job in jobs]
        for name in names:
            if place != "Coast":
                assert not any(word in name for word in sea), (place, name)
            if place != "River":
                assert not any(word in name for word in river), (place, name)
            if place not in ("Mountains", "Underground"):
                assert not any(word in name for word in mine), (place, name)
    for specialty, jobs in society_work._MORE_SPECIALTY.items():
        for job in jobs:
            name = job[0].en_m
            if specialty != "Fishing":
                assert not any(word in name for word in sea), (specialty, name)
            if specialty != "Mining":
                assert not any(word in name for word in mine), (specialty, name)


# -- the label prose --------------------------------------------------------------------------------

DICTS = sorted(set(prose_more.MORE_EN) | set(prose_more.MORE_ES))


def test_there_are_twenty_six_tables_and_each_label_has_three_phrases():
    assert len(DICTS) == 26
    for name in DICTS:
        spanish = getattr(prose_es, f"{name}_ES")
        english = getattr(prose_en, f"{name}_EN", None)
        assert set(prose_more.MORE_ES[name]) == set(spanish), name
        for label, old in spanish.items():
            more = prose_more.MORE_ES[name][label]
            assert len(more) == 2 and len({old, *more}) == 3, (name, label)
        if english is not None:
            assert set(prose_more.MORE_EN[name]) == set(english), name
            for label, old in english.items():
                more = prose_more.MORE_EN[name][label]
                assert len(more) == 2 and len({old, *more}) == 3, (name, label)
        else:
            assert not prose_more.MORE_EN[name], name


def test_the_phrase_is_one_of_three():
    settlement = SYSTEM.generate_settlement(SettlementType.VILLAGE, seed=3)
    table = prose_en.VILLAGE_WEALTH_EN
    for label, old in table.items():
        assert prose_more.phrase(table, label, settlement) in (
            old,
            *prose_more.MORE_EN["VILLAGE_WEALTH"][label],
        )
    # the same position for every label of a table in one settlement, in both languages
    picks = set()
    for label, old in table.items():
        options = [old, *prose_more.MORE_EN["VILLAGE_WEALTH"][label]]
        picks.add(options.index(prose_more.phrase(table, label, settlement)))
    assert len(picks) == 1
    # and settlements differ
    seen = set()
    for seed in range(1, 40):
        s = SYSTEM.generate_settlement(SettlementType.VILLAGE, seed=seed)
        seen.add(prose_more.phrase(table, "Poor", s))
    assert len(seen) == 3


def test_a_shop_that_is_also_a_service_is_named_once_in_the_spanish_fortification():
    checked = 0
    for seed in range(1, 400):
        s = SYSTEM.generate_settlement(SettlementType.FORTIFICATION, seed=seed)
        both = set(s.shops) & set(s.services)
        if not both:
            continue
        checked += 1
        table = prose_es.FORTIFICATION_PROVISIONS_ES
        texts = {x: prose_more.phrase(table, x, s) for x in both}
        from fantasy_lore.formatting import settlement_full

        lore = settlement_full(s, Language.ES)
        for x, text in texts.items():
            assert lore.count(text.replace("de el ", "del ")) == 1, (seed, x, text)
        if checked >= 6:
            break
    assert checked >= 3
