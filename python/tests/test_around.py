"""The places around a settlement (``docs/AROUND.md``)."""

import json
import re
from functools import cache
from pathlib import Path

import pytest
from support import SYSTEM, generate

from fantasy_lore import SettlementType
from fantasy_lore.around import build as ar
from fantasy_lore.around import pieces as ap
from fantasy_lore.city_profile import ProfileError, parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.foundry import foundry_files
from fantasy_lore.export.obsidian import obsidian_files
from fantasy_lore.formatting import settlement_full
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language

T = SettlementType
EN, ES = Language.EN, Language.ES
WHOLE = Path(__file__).parent / "data" / "whole"
SCHEMA = json.loads(
    (Path(__file__).resolve().parents[2] / "data" / "city_profiles" / "city-profile.schema.json")
    .read_text(encoding="utf-8")
)  # fmt: skip
SWEEP = [(t, seed) for t in T for seed in range(1, 11)]
MARKERS = [
    {"type": "ruins", "name": "Orrun Stones", "note": "Older than the crown.",
     "direction": "N", "distance": 4, "unit": "km", "by": "road"},
    {"type": "sea-monsters", "name": "The Grey Coil", "direction": "W", "distance": 9,
     "unit": "km"},
    {"type": "battle", "name": "Fight at the Ford", "year": 1027, "war": "Alder War",
     "direction": "SE", "distance": 21.5, "unit": "km"},
]  # fmt: skip
EMBLEMS = ("UNSEEN-NOTE", "Older than the crown.")


def raw_world(seed: int, **world) -> dict:
    """A burg of the fixture world (Zassen) with a few things of its own."""
    raw = json.loads((WHOLE / "16-zassen.json").read_text(encoding="utf-8"))
    raw["seed"] = seed
    raw["world"].update(world)
    return raw


@cache
def marked(seed: int):
    profile = parse_city_profile(raw_world(seed, around=MARKERS))
    return SYSTEM.generate_settlement(profile=profile)


def sweep():
    for stype, seed in SWEEP:
        yield generate(stype, seed)


def every_text(place, language: Language) -> list[str]:
    parts = (place.name, place.where, place.what, place.danger, place.tie_text, place.secret)
    return [p.get(language) for p in parts]


def test_there_are_enough_pieces():
    assert len(ar.kinds()) >= 60
    assert len({k.key for k in ar.kinds()}) == len(ar.kinds())
    assert len(ar.lines(ap.NAMES)) >= 50
    assert len({k.what for k in ar.kinds()}) + len(ar.lines(ap.EXTRAS, 1)) >= 80
    assert len(ar.lines(ap.DANGERS, 2)) >= 40
    assert len(ar.lines(ap.SECRETS, 1)) >= 30
    assert len({line.head[0] for line in ar.lines(ap.MARKERS, 3)}) >= 39


def test_every_kind_has_its_dangers_and_secrets():
    heads = {line.head for line in ar.lines(ap.DANGERS, 2)}
    secrets = {line.head[0] for line in ar.lines(ap.SECRETS, 1)}
    for kind in ar.kinds():
        assert (kind.category, kind.level) in heads, kind.key
        assert kind.category in secrets, kind.key
    for line in ar.lines(ap.MARKERS, 3):
        assert line.head[2] in ar.LEVELS
        assert ("marker", line.head[2]) in heads


def test_every_settlement_has_places_within_a_day():
    for s in sweep():
        least, most = ar.COUNT[s.settlement_type]
        assert least <= len(s.around) <= most
        assert len({p.name.en for p in s.around}) == len(s.around)
        assert any(p.category == "lair" for p in s.around)
        assert 1 <= sum(bool(p.secret) for p in s.around) <= 2
        for p in s.around:
            assert p.level in ar.LEVELS
            assert p.direction in ar.DIRECTIONS
            assert 1 <= p.hours <= 8
            for language in (EN, ES):
                assert not any(re.search(r"[{}\[\]]", t) for t in every_text(p, language))
            assert not re.search(r"\b(de|a) el\b", " ".join(every_text(p, ES)))


def test_the_places_follow_the_land():
    by_key = {k.key: k for k in ar.kinds()}
    for s in sweep():
        tags = ar.tags_of(s)
        for p in s.around:
            if p.marker or p.tie == "history":
                continue
            assert ar.fits(by_key[p.key], tags), (p.key, sorted(tags))
        if "coast" not in tags:
            assert not {"crab_cove", "seal_rocks", "drowned_reef"} & {p.key for p in s.around}
        if "desert" in tags:
            assert not any(by_key[p.key].need == (("swamp",),) for p in s.around if not p.marker)


def test_most_settlements_tie_a_place_to_the_rest_of_the_lore():
    tied = total = 0
    seen = set()
    for s in sweep():
        total += 1
        ties = [p for p in s.around if p.tie]
        tied += bool(ties)
        seen |= {p.tie for p in ties}
        assert len(ties) <= 2
    assert tied >= total * 0.95
    assert seen >= {"notice", "legend", "history", "faith", "trade"}


def test_a_beast_of_the_board_has_its_lair():
    found = 0
    for s in sweep():
        assert s.notices is not None
        names = {p.name.en: p for p in s.around}
        for notice in s.notices.items:
            if not notice.place:
                continue
            found += 1
            place = names[notice.place.en]
            assert place.tie == "notice"
            assert notice.title.en in place.tie_text.en
            assert f"Leads to: {notice.place.en}" in settlement_full(s)
    assert found > 8


def test_the_markers_of_the_map_come_first_and_keep_their_names():
    for seed in range(1, 6):
        places = marked(seed).around
        assert [p.name.en for p in places[:3]] == [m["name"] for m in MARKERS]
        assert [p.key for p in places[:3]] == [m["type"] for m in MARKERS]
        assert places[0].where.en == "Under an hour north (4 km), by the road"
        assert places[0].where.es == "A menos de una hora al norte (4 km), por el camino"
        assert places[2].tie == "history"
        assert "in the year 1027, during Alder War" in places[2].what.en
        assert all(not p.marker for p in places[3:])


def test_the_players_copy_has_no_secret_and_no_note():
    s = marked(1)
    secret = next(p.secret.en for p in s.around if p.secret)
    full, players = settlement_full(s), settlement_full(s, players=True)
    assert secret in full and secret not in players
    assert "Older than the crown." in full and "Older than the crown." not in players
    assert secret not in lore_text(s, EN, players=True)
    assert "WHAT IS REALLY OUT THERE" in lore_text(s, EN)
    data = settlement_to_dict(s, players=True)
    assert "around" not in data["world"]
    assert all("secret" not in p and "note" not in p for p in data["around"])
    assert any("secret" in p for p in settlement_to_dict(s)["around"])
    for tree in (obsidian_files, foundry_files):
        text = "".join(tree(s, (EN,), players=True).values())
        assert secret not in text and "Older than the crown." not in text
        assert secret in "".join(tree(s, (EN,)).values())


def test_each_place_has_its_note_in_obsidian():
    s = marked(2)
    files = obsidian_files(s, (EN,))
    for place in s.around:
        assert any(place.name.en in path for path in files), place.name.en


def test_the_spanish_section_is_spanish():
    s = marked(3)
    text = settlement_full(s, ES)
    assert "ALREDEDORES" in text and "Peligro: " in text
    assert "LO QUE HAY ALLÍ DE VERDAD" in lore_text(s, ES)


@pytest.mark.parametrize(
    "change",
    [{"direction": "up"}, {"distance": 0}, {"type": "Bad Type"}, {"by": "air"}, {"extra": 1},
     {"note": "x" * 201}],
)  # fmt: skip
def test_a_bad_around_block_is_refused(change):
    with pytest.raises(ProfileError):
        parse_city_profile(raw_world(1, around=[{**MARKERS[0], **change}]))
    jsonschema = pytest.importorskip("jsonschema")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(raw_world(1, around=[{**MARKERS[0], **change}]), SCHEMA)


def test_the_around_block_passes_the_schema():
    jsonschema = pytest.importorskip("jsonschema")
    jsonschema.validate(raw_world(1, around=MARKERS), SCHEMA)


def test_the_places_are_varied():
    names, whats, kinds = set(), set(), set()
    for s in sweep():
        for p in s.around:
            names.add(p.name.en)
            whats.add(p.what.en)
            kinds.add(p.key)
    assert len(names) > 250
    assert len(whats) > 100
    assert len(kinds) >= 45


def test_the_same_seed_gives_the_same_places():
    first = SYSTEM.generate_settlement(T.VILLA, seed=9).around
    assert first == SYSTEM.generate_settlement(T.VILLA, seed=9).around
