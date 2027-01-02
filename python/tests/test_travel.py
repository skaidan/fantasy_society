"""Travel between burgs: the days, the section and the tables of a world run (docs/TRAVEL.md)."""

import json
from pathlib import Path

import pytest

from fantasy_lore.city_profile import load_city_profile
from fantasy_lore.enclave import EnclaveGenerator, settlement_to_dict
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.travel import FOOT, HORSE, SHIP, land_days, pieces, travel_report_section
from fantasy_lore.travel.build import half_days, journey_lines, main_way
from fantasy_lore.world import TravelLeg, WorldError, parse_world
from fantasy_lore.world.run import run_world

WHOLE = Path(__file__).parent / "data" / "whole"


def generate(burg: str, coherent: bool = False):
    profile = load_city_profile(WHOLE / f"{burg}.json")
    return EnclaveGenerator().generate_settlement(profile=profile, coherent=coherent)


def test_days_follow_the_speeds_and_the_land():
    road = (TravelLeg("road", 60.0),)
    assert land_days(road, FOOT, 1.0) == 2.0
    assert land_days(road, HORSE, 1.0) == 1.0
    trail = (TravelLeg("trail", 60.0),)
    assert land_days(trail, FOOT, 1.0) == 60 / 24
    for ground, slower in (("mountain", 0.6), ("swamp", 0.6), ("desert", 0.75)):
        assert land_days((TravelLeg("road", 60.0, ground),), FOOT, 1.0) == 2.0 / slower
    assert land_days((TravelLeg("road", 60.0, "forest"),), FOOT, 1.0) == 2.0
    assert land_days((TravelLeg("sea", 300.0),), FOOT, 1.0) == 0
    assert (half_days(0), half_days(0.1), half_days(1.3), half_days(1.2)) == (0, 0.5, 1.5, 1.0)
    assert main_way((TravelLeg("road", 70.0), TravelLeg("trail", 30.0, "swamp"))) == (
        "road",
        "swamp",
    )
    assert main_way((TravelLeg("road", 10.0), TravelLeg("sea", 30.0))) == ("sea", "")


def test_the_journeys_of_a_burg_in_both_languages():
    settlement = generate("30-deepdean")
    world = settlement.world
    assert [j.id for j in settlement.travel] == [w.id for w in world.travel]
    first = settlement.travel[0]
    sea = sum(x.distance for x in world.travel[0].legs if x.by == "sea")
    assert first.ship_days == half_days(sea / SHIP) and first.foot_days == 0
    assert first.passage.en and first.passage.es
    for j in settlement.travel:
        en, es = journey_lines(j, Language.EN), journey_lines(j, Language.ES)
        assert len(en) == len(es) >= 3
        assert not any("{" in line for line in (*en, *es))
    for language, heading in ((Language.EN, "TRAVEL"), (Language.ES, "VIAJES")):
        text = settlement_full(settlement, language)
        assert text.index(heading) > 0
    assert settlement_to_dict(settlement)["travel"][0]["name"] == first.name


def test_without_a_world_there_is_no_travel():
    settlement = EnclaveGenerator().generate_settlement(seed=5)
    assert settlement.travel == []
    assert travel_report_section(settlement, Language.EN) is None
    assert "travel" not in settlement_to_dict(settlement)


def test_the_index_has_the_table_and_a_state_page_its_neighbours(tmp_path):
    run_world(WHOLE, tmp_path, fmt="json", say=lambda _line: None)
    rows = json.loads((tmp_path / "index.json").read_text(encoding="utf-8"))["travel"]
    assert {(r["from"], r["to"]) for r in rows} >= {(2, 1), (1, 16)}
    assert len({frozenset((r["from"], r["to"])) for r in rows}) == len(rows)
    state = json.loads((tmp_path / "state-blesia.json").read_text(encoding="utf-8"))
    assert [r["name"] for r in state["travel"]] == ["Lal'raz"]


def test_a_broken_journey_is_refused():
    block = json.loads((WHOLE / "1-lal-raz.json").read_text(encoding="utf-8"))["world"]
    assert parse_world(block).travel
    for change in ({"legs": []}, {"distance": 0}, {"legs": [{"by": "air", "distance": 1}]}):
        broken = json.loads(json.dumps(block))
        broken["travel"][0].update(change)
        with pytest.raises(WorldError, match="world.travel"):
            parse_world(broken)


@pytest.mark.parametrize(
    ("block", "least"),
    [(pieces.ROADS, 40), (pieces.SEA, 20), (pieces.BORDERS, 20), (pieces.SEASONS, 15)],
)
def test_there_is_variety_and_both_languages(block, least):
    rows = pieces.rows(block)
    assert len(rows) >= least
    for column in (1, 2):
        assert len({r[column] for r in rows}) == len(rows)
    for _, en, es in rows:
        assert ("{" in en) == ("{" in es)
