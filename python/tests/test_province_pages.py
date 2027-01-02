"""The pages of the provinces of a world: governor, towns, mood and hooks."""

import json
import re
from dataclasses import replace
from pathlib import Path

import pytest

from fantasy_lore.city_profile import load_city_profile
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.world.history import WorldCalendar, parse_chronicle
from fantasy_lore.world.info import WorldNearby, WorldNeighbour, WorldProvince, WorldState
from fantasy_lore.world.pages import Record, group_records
from fantasy_lore.world.province_pages import province_page, province_views
from fantasy_lore.world.provinces import Civic, ProvinceTeller, Ruler
from fantasy_lore.world.run import Entry, burg_settlement, load_entries, run_world
from fantasy_lore.world.state_pages import state_views

DATA = Path(__file__).parent / "data" / "whole"
EXTENSION = {"html": "html", "markdown": "md", "json": "json"}
BASE = load_city_profile(DATA / "1-lal-raz.json")


def quiet(_line: str) -> None:
    return None


def burg(ident: int, civic: Civic | None = None, **world) -> Record:
    """A burg of a synthetic world, with nothing that moves the mood unless asked for."""
    assert BASE.world is not None
    fields = {
        "id": ident, "nearby": (), "travel": (), "hubs": (), "neighbours": (),
        "capital_of_state": False, "calendar": WorldCalendar(1200), **world,
    }  # fmt: skip
    return Record(
        ident, f"{ident}-town", f"Town{ident}", "city", "City", 900,
        replace(BASE.world, **fields), civic=civic or Civic("Average", "Moderate", None),
    )  # fmt: skip


def world_of(provinces: int, language: Language) -> dict[str, dict]:
    """The JSON pages of a state of ``provinces`` provinces of three burgs each."""
    records, entries = [], []
    ruler = Ruler("Mara Holt", "f", LocalizedText("Mayor", "Alcaldesa"))
    for i in range(provinces):
        forms = ("County", "Duchy", "Parish", "Council", "Territory")
        province = WorldProvince(f"Shire{i}", f"Shire{i} land", forms[i % 5], i * 3 + 1)
        for n in range(3):
            ident = i * 3 + n + 1
            civic = Civic("Poor" if i % 2 else "Wealthy", "High", ruler if i == 0 else None)
            record = burg(ident, civic, state=WorldState("Blesia"), province=province)
            records.append(record)
            entries.append(
                Entry(ident, record.stem, DATA, replace(BASE, name=record.name, world=record.world))
            )
    groups = group_records(records)
    states = state_views(groups, entries, language)
    views = province_views(groups, entries, language, states)
    return {
        name: json.loads(province_page(view, "json", language, False))
        for (_, name), view in views.items()
    }


def sentences(page: dict) -> list[str]:
    texts = page["introduction"] + page["mood"]["lines"] + page["hooks"]
    texts += [page["governor"]["text"]] + [t["text"] for t in page["towns"]]
    return [s for text in texts for s in re.split(r"(?<=\.) ", text) if s]


def test_sixty_provinces_repeat_nothing_and_have_the_same_shape_in_both_languages():
    pages = {lang: world_of(60, lang) for lang in Language}
    for found in pages.values():
        said = [s for page in found.values() for s in sentences(page)]
        assert len(found) == 60 and len(said) > 600
        assert sorted({s for s in said if said.count(s) > 1}) == []
        assert not [s for s in said if "{" in s or "}" in s or "\x00" in s]
        first = found["Shire0"]["governor"]
        assert first["name"] == "Mara Holt" and not first["invented"]
        assert found["Shire1"]["governor"]["invented"]

    def shape(page: dict) -> tuple:
        return (
            len(page["introduction"]),
            [t["id"] for t in page["towns"]],
            (page["mood"]["key"], len(page["mood"]["lines"])),
            len(page["hooks"]),
        )

    english, spanish = pages[Language.EN], pages[Language.ES]
    assert [shape(p) for p in english.values()] == [shape(spanish[n]) for n in english]
    assert {len(p["hooks"]) for p in english.values()} == {2}


def war(name: str, year: int, **more) -> dict:
    return {"type": "war", "name": name, "year": year, "end": year + 1, "near": [1],
            "states": ["Brack"], "role": "attacker", **more}  # fmt: skip


def test_the_mood_follows_what_happened_to_the_towns():
    teller = ProvinceTeller([(1, 1)], Language.EN, None)
    calm = burg(1, culture="Own")
    capital = burg(9, culture="Own")

    def mood(record: Record, *events: dict) -> str:
        chronicle = parse_chronicle({"events": list(events) or [war("Far War", 1, near=[99])]})
        return teller.causes([record], chronicle, capital)[0][0][0]

    assert mood(calm) == "loyal"
    assert mood(burg(1, Civic("Poor", "Low", None), culture="Own")) == "neglected"
    assert mood(burg(1, Civic("Wealthy", "Low", None), culture="Own")) == "prosperous"
    assert mood(burg(1, Civic("Average", "Very High", None), culture="Own")) == "fearful"
    assert mood(burg(1, culture="Other")) == "proud"
    assert mood(calm, war("Ford War", 1180)) == "scarred"
    assert mood(calm, war("Old War", 900)) == "loyal"
    assert mood(calm, war("Salt Rebellion", 1150, result="won")) == "oppressed"
    assert mood(calm, war("Salt Rebellion", 1150, result="lost")) == "restless"
    nearby = (WorldNearby(5, "Over", "north", state="Brack"),)
    rival = burg(1, culture="Own", nearby=nearby, neighbours=(WorldNeighbour("Brack", "Rival"),))
    assert mood(rival) == "wary"


@pytest.mark.parametrize("fmt", ["html", "markdown", "json"])
def test_a_run_writes_a_linked_page_for_each_province(tmp_path, fmt):
    ext = EXTENSION[fmt]
    run_world(DATA, tmp_path, fmt=fmt, players=True, say=quiet)
    written = sorted(p.name for p in tmp_path.glob(f"province-*.{ext}"))
    assert len(written) == 8
    index = (tmp_path / f"index.{ext}").read_text(encoding="utf-8")
    states = "".join(p.read_text(encoding="utf-8") for p in tmp_path.glob(f"state-*.{ext}"))
    for name in written:
        assert name in index and name in states
        text = (tmp_path / name).read_text(encoding="utf-8")
        assert "Hooks for the game master" not in text and '"hooks"' not in text
        for link in re.findall(r'(?:href="|\]\(|"file": ")([^"#)]+)', text):
            assert (tmp_path / link).is_file(), (name, link)


def test_the_governor_is_the_ruler_of_the_seats_sheet_and_the_towns_are_its_own(tmp_path):
    run_world(DATA, tmp_path, fmt="json", say=quiet)
    entries, _ = load_entries(DATA, quiet)
    index = json.loads((tmp_path / "index.json").read_text(encoding="utf-8"))
    for state in index["states"]:
        for province in state["provinces"]:
            page = json.loads((tmp_path / province["file"]).read_text(encoding="utf-8"))
            ids = {s["id"] for s in province["settlements"]}
            assert {t["id"] for t in page["towns"]} == ids and page["seat"] in ids
            declared = next(
                e.profile.world.province.seat for e in entries if e.id == next(iter(ids))
            )
            # the fixtures have some seats that are not in the world of the test
            assert page["governor"]["invented"] == (declared not in ids)
            if declared in ids:
                assert page["seat"] == declared
                seat, _ = burg_settlement(entries, declared)
                assert page["governor"]["name"] in {p.name for p in seat.society.people}


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_the_vault_and_the_journal_have_a_note_for_each_province(tmp_path, fmt):
    from fantasy_lore.world.export import export_world

    export_world(DATA, tmp_path, fmt=fmt, say=quiet)
    if fmt == "obsidian":
        notes = list(tmp_path.glob("*/Provinces/*.md"))
        assert len(notes) == 8
        for note in notes:
            for link in re.findall(r"\[\[([^\]|#]+)", note.read_text(encoding="utf-8")):
                assert (tmp_path / f"{link.rstrip(chr(92))}.md").is_file(), (note.name, link)
    else:
        index = json.loads((tmp_path / "index.json").read_text(encoding="utf-8"))
        names = {e["name"] for e in index["entries"]}
        assert {"Condica County", "Houndshire County"} <= names
        ids = [e["_id"] for e in index["entries"]]
        assert len(set(ids)) == len(ids)
