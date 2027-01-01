"""The ties between neighbouring towns and the nearby places of a single settlement."""

import json
import re
from types import SimpleNamespace

import pytest
from test_world_run import DATA, run

from fantasy_lore import EnclaveGenerator
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.export.tree import settlement_markdown
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.world import ties as world_ties
from fantasy_lore.world.info import WorldNearby
from fantasy_lore.world.lore import nearby_where
from fantasy_lore.world.ties import PlanEntry, make_plan, pair_stream
from fantasy_lore.world.ties_text import COLOURS, SECRETS, WORDINGS, one_way

NEAR = WorldNearby(
    id=16, name="Zassen", direction="NW", group="town", state="Blesia", distance=110.2, unit="km"
)


def profile(name: str) -> dict:
    (path,) = DATA.glob(f"{name}-*.json")
    return json.loads(path.read_text(encoding="utf-8"))


# -- the wordings ---------------------------------------------------------------------------------


def test_there_are_at_least_twelve_kinds_with_three_wordings_each():
    assert len(WORDINGS) >= 12
    assert all(len(options) >= 3 for options in WORDINGS.values())


def marks(text: str) -> set[str]:
    """The placeholders of a text; ``<you_a>`` and ``<me_de>`` are the Spanish forms of the name."""
    return {re.sub(r"_(a|de)>", ">", m) for m in re.findall(r"<\w+>", text)}


def test_every_wording_has_both_sides_in_both_languages_and_balanced_marks():
    every = [w for table in (WORDINGS, SECRETS, COLOURS) for ws in table.values() for w in ws]
    for wording in every:
        for text in (*wording.en, *wording.es):
            assert text.strip()
            assert text.count("{") == text.count("}")
            assert text.count("[") == text.count("]")
            assert text.count("(") == text.count(")")
            assert text.count("<") == text.count(">")
            assert "  " not in text
        # the two languages tell the same thing with the same marks
        for en, es in zip(wording.en, wording.es, strict=True):
            assert marks(en) == marks(es)


def test_the_secret_kinds_are_kinds_with_public_wordings():
    assert set(SECRETS) <= set(WORDINGS)


# -- the plan -------------------------------------------------------------------------------------


def entries() -> list[PlanEntry]:
    out = []
    for path in sorted(DATA.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        out.append(
            PlanEntry(
                data["world"]["id"],
                data["seed"],
                tuple(n["id"] for n in data["world"]["nearby"]),
            )
        )
    return out


def test_the_plan_is_symmetric_and_respects_the_caps():
    plan = make_plan(entries())
    for (lo, hi), count in plan.counts.items():
        assert lo < hi
        assert count in (0, 1, 2)
        assert hi in plan.partners[lo] and lo in plan.partners[hi]
    for town, partners in plan.partners.items():
        total = sum(plan.counts[tuple(sorted((town, other)))] for other in partners)
        assert total <= 4


def test_the_plan_does_not_depend_on_the_order_of_the_profiles():
    forward = make_plan(entries())
    backward = make_plan(list(reversed(entries())))
    assert dict(forward.counts) == dict(backward.counts)
    assert dict(forward.partners) == dict(backward.partners)


def test_the_stream_of_a_pair_is_the_same_whichever_town_asks():
    a, b = entries()[:2]
    lo, hi = sorted((a, b), key=lambda e: e.id)
    one, count = pair_stream(lo, hi)
    two, again = pair_stream(lo, hi)
    assert count == again and count in (1, 2)
    assert [one.random() for _ in range(5)] == [two.random() for _ in range(5)]


# -- tying people: the right names and gender ---------------------------------------------------


def test_the_people_of_a_tie_exist_in_their_town_and_no_mark_is_left(tmp_path):
    run(tmp_path, fmt="json")
    pages = {
        p.stem: json.loads(p.read_text(encoding="utf-8")) for p in tmp_path.glob("[0-9]*.json")
    }
    by_id = {int(stem.split("-")[0]): page for stem, page in pages.items()}
    seen = 0
    for page in pages.values():
        known = {p["id"] for p in page["society"]["people"]}
        for tie in page["ties"]:
            seen += 1
            assert set(tie["people"]) <= known
            assert tie["town"] == by_id[tie["town_id"]]["name"]
            for language in ("en", "es"):
                text = tie["text"][language]
                assert not re.search(r"[<>{}\[\]|]", text), text
                if "secret" in tie:
                    assert not re.search(r"[<>{}\[\]|]", tie["secret"][language])
    assert seen > 10


def test_the_two_sides_of_a_tie_name_each_other(tmp_path):
    run(tmp_path, fmt="json")
    pages = {
        p.stem: json.loads(p.read_text(encoding="utf-8")) for p in tmp_path.glob("[0-9]*.json")
    }
    by_id = {int(stem.split("-")[0]): page for stem, page in pages.items()}
    for page in pages.values():
        for tie in page["ties"]:
            other = by_id[tie["town_id"]]
            back = [
                t for t in other["ties"] if t["kind"] == tie["kind"] and t["town"] == page["name"]
            ]
            assert back
            names_here = {p["id"]: p["name"] for p in page["society"]["people"]}
            names_there = {p["id"]: p["name"] for p in other["society"]["people"]}
            mine = [names_here[i] for i in tie["people"]]
            theirs = [names_there[i] for i in back[0]["people"]]
            text = tie["text"]["en"]
            # a person of this town is named in this town's text; one of the other town in the
            # other's, and each side reads the other's person by name
            for name in mine:
                assert name in text
            assert any(name in text for name in theirs) or not theirs


def test_ties_do_not_change_what_a_settlement_is_alone(tmp_path):
    run(tmp_path, fmt="json")
    page = json.loads((tmp_path / "1-lal-raz.json").read_text(encoding="utf-8"))
    alone = EnclaveGenerator().generate_settlement(profile=parse_city_profile(profile(1)))
    from fantasy_lore.enclave import settlement_to_dict

    reference = settlement_to_dict(alone)
    for key in ("society", "name", "seed", "population_density", "leadership", "lore", "hooks"):
        assert page[key] == reference[key], key


# -- the nearby places of one settlement ----------------------------------------------------------


def test_where_a_place_is_in_each_language():
    assert nearby_where(NEAR, Language.EN) == "110 km to the north-west"
    assert nearby_where(NEAR, Language.ES) == "a 110 km al noroeste"
    by_road = WorldNearby(**{**NEAR.__dict__, "by": "road"})
    assert nearby_where(by_road, Language.EN) == "110 km to the north-west, by road"
    assert nearby_where(by_road, Language.ES) == "a 110 km al noroeste, por camino"
    far = WorldNearby(id=2, name="X", direction="S")
    assert nearby_where(far, Language.EN) == "to the south"
    assert nearby_where(far, Language.ES) == "al sur"


@pytest.mark.usefixtures("first_wording")
def test_a_single_settlement_names_its_nearest_places_in_lore_and_in_the_world_row():
    settlement = EnclaveGenerator().generate_settlement(profile=parse_city_profile(profile(1)))
    en = settlement_full(settlement)
    es = settlement_full(settlement, language=Language.ES)
    assert "The nearest places are Zassen" in en
    assert "Los lugares más cercanos son Zassen" in es
    assert "Nearby places" in en and "Poblaciones cercanas" in es
    assert "TIES WITH OTHER TOWNS" not in en
    assert "Nearby places" in settlement_markdown(settlement)


def test_a_settlement_without_nearby_places_has_no_trace_of_them():
    data = profile(1)
    del data["world"]["nearby"]
    settlement = EnclaveGenerator().generate_settlement(profile=parse_city_profile(data))
    assert "nearest places" not in settlement_full(settlement)
    assert "Nearby places" not in settlement_full(settlement)


@pytest.mark.parametrize("language", [Language.EN, Language.ES])
def test_a_single_settlement_never_has_ties(language):
    settlement = EnclaveGenerator().generate_settlement(profile=parse_city_profile(profile(1)))
    assert settlement.ties == []
    text = settlement_full(settlement, language=language)
    assert "TIES WITH" not in text and "LAZOS CON" not in text


def test_a_sentence_about_one_of_the_two_names_the_same_person_on_both_sides():
    turned = {"me": "you", "you": "me", "myleader": "yourleader", "yourleader": "myleader"}
    for text in ("<yourleader> knows which.", "<me> has not told the family of <you>."):
        first, second = one_way(text, text).en
        assert second == re.sub(r"<(\w+)>", lambda m: f"<{turned[m.group(1)]}>", first)
    # a favour is lent by one town only, so the two texts must differ
    lent = next(w for w in WORDINGS["watch"] if "patrols" in w.en[0])
    assert lent.en[0].startswith("<me>") and lent.en[1].startswith("<you>")


@pytest.mark.parametrize(
    ("mine", "theirs", "expected"), [("f", "f", "Las"), ("f", "m", "Los"), ("m", "f", "Los")]
)
def test_words_about_both_are_feminine_only_for_two_women(monkeypatch, mine, theirs, expected):
    genders = {"A": mine, "B": theirs}
    monkeypatch.setattr(world_ties, "_gender", lambda actor: genders[actor.name])
    monkeypatch.setattr(world_ties, "_name", lambda actor, language: actor.name)
    town = SimpleNamespace(name="T", world=None, leaders={})
    a, b = SimpleNamespace(name="A"), SimpleNamespace(name="B")
    text = world_ties._fill("(Los|Las) dos", Language.ES, a, b, town, town)
    assert text == f"{expected} dos"
