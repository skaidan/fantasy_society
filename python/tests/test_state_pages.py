"""The pages of the states of a world: their history from the Chronicle, today and hooks."""

import json
import re
import shutil
from dataclasses import replace
from pathlib import Path

import pytest

from fantasy_lore.city_profile import load_city_profile
from fantasy_lore.i18n import Language
from fantasy_lore.world.export import export_world
from fantasy_lore.world.history import parse_chronicle
from fantasy_lore.world.info import WorldCalendar, WorldNeighbour, WorldState
from fantasy_lore.world.pages import Record, group_records
from fantasy_lore.world.run import Entry, run_world
from fantasy_lore.world.state_pages import state_page, state_views

DATA = Path(__file__).parent / "data" / "whole"
EXTENSION = {"html": "html", "markdown": "md", "json": "json"}


def quiet(_line: str) -> None:
    return None


def event(kind: str, year: int, name: str, role: str, foe: str, **more) -> dict:
    return {"type": kind, "name": name, "year": year, "role": role, "states": [foe], **more}


def chronicle(burg: int, foe: str) -> dict:
    """One event of every sort the page tells, the first ones before any town."""
    return {
        "founded": 10,
        "events": [
            event("custom", 10, "Independence", "first", foe, tags=["independence"]),
            event("war", 20, "First War", "defender", foe, end=24, result="won", near=[burg]),
            event("battle", 21, "Fight at the Ford", "defender", foe, result="lost", near=[burg]),
            event("war", 300, "Old Rebellion", "attacker", foe, end=301, result="lost"),
            event("war", 400, "Long Campaign", "attacker", foe, end=402),
            event("vassalage", 600, "Homage", "suzerain", foe, end=700),
            event("alliance", 800, "Pact", "ally", foe, end=850),
            event("custom", 900, "Cession", "first", foe, tags=["cession"]),
            event("custom", 950, "New House", "first", foe, tags=["dynasty"]),
            event("war", 1190, "Last War", "attacker", foe),
        ],
    }


def synthetic(states: int) -> tuple[list, list[Entry]]:
    """A world of ``states`` states of two towns each, as the run would give it to the pages."""
    base = load_city_profile(DATA / "1-lal-raz.json")
    assert base.world is not None
    records, entries = [], []
    for i in range(states):
        name, foe = f"Realm{i}", f"Realm{(i + 1) % states}"
        for town in range(2):
            burg = i * 2 + town + 1
            world = replace(
                base.world,
                id=burg,
                state=WorldState(name, form="Monarchy"),
                neighbours=(WorldNeighbour(foe, "Enemy"), WorldNeighbour("Far", "Rival")),
                capital_of_state=town == 0,
                calendar=WorldCalendar(1200, "Test Era"),
                chronicle=parse_chronicle(chronicle(burg, foe)) if town == 0 else None,
            )
            profile = replace(base, name=f"Town{burg}", world=world)
            entries.append(Entry(burg, f"{burg}-town", DATA, profile))
            records.append(
                Record(burg, f"{burg}-town", profile.name, "city", "City", 900, world, 500 + town)
            )
    return group_records(records), entries


def pages(language: Language, states: int = 20, fmt: str = "json") -> dict[str, str]:
    groups, entries = synthetic(states)
    views = state_views(groups, entries, language)
    return {name: state_page(v, fmt, language, False) for name, v in views.items()}


def sentences(page: dict) -> list[str]:
    texts = page["introduction"] + page["today"] + page["hooks"] + [page.get("before", "")]
    texts += [e["text"] for era in page["history"] for e in era["events"]]
    return [s for text in texts for s in re.split(r"(?<=\.) ", text) if s]


@pytest.mark.parametrize("language", [Language.EN, Language.ES])
def test_the_history_is_the_states_own_in_order_and_starts_before_its_towns(language):
    for name, text in pages(language, 3).items():
        page = json.loads(text)
        events = [e for era in page["history"] for e in era["events"]]
        years = [e["year"] for e in events]
        assert years == sorted(years) and years[0] == 10 and years[-1] == 1190
        assert {850, 700} <= set(years)  # the end of an alliance and of a vassalage
        assert all(name in e["text"] for e in events)
        oldest = page["towns"][0]["name"]
        assert oldest in page["before"]
        assert any(oldest in e["text"] for e in events if e["year"] < 500)


def test_no_sentence_is_repeated_in_a_world_of_twenty_states():
    for language in (Language.EN, Language.ES):
        said: list[str] = []
        for text in pages(language).values():
            said += sentences(json.loads(text))
        assert len(said) > 500
        assert sorted({s for s in said if said.count(s) > 1}) == []
        assert not [s for s in said if "{" in s or "}" in s or "\x00" in s]


def test_english_and_spanish_have_the_same_structure():
    def shape(page: dict) -> tuple:
        return (
            len(page["introduction"]),
            [[(e["year"], e["towns"]) for e in era["events"]] for era in page["history"]],
            len(page["today"]),
            len(page["hooks"]),
        )

    english, spanish = pages(Language.EN, 5), pages(Language.ES, 5)
    for name in english:
        assert shape(json.loads(english[name])) == shape(json.loads(spanish[name]))


@pytest.mark.parametrize("fmt", ["html", "markdown", "json"])
def test_a_run_writes_a_linked_page_for_each_state_even_one_with_no_events(tmp_path, fmt):
    folder = tmp_path / "profiles"
    shutil.copytree(DATA, folder)
    target = folder / "2-ad-ostia.json"
    data = json.loads(target.read_text(encoding="utf-8"))
    data["world"]["chronicle"] = chronicle(2, "Brack")
    data["world"]["calendar"] = {"year": 1200}
    target.write_text(json.dumps(data), encoding="utf-8")
    out, ext = tmp_path / "out", EXTENSION[fmt]
    run_world(folder, out, fmt=fmt, players=True, say=quiet)
    index = (out / f"index.{ext}").read_text(encoding="utf-8")
    written = sorted(p.name for p in out.glob(f"state-*.{ext}"))
    assert len(written) > 1
    for name in written:
        assert name in index
        text = (out / name).read_text(encoding="utf-8")
        assert "Hooks for the game master" not in text and '"hooks"' not in text
        for link in re.findall(r'(?:href="|\]\(|"file": ")([^"#)]+)', text):
            assert (out / link).is_file(), (name, link)
    # a state with no events still has its introduction, its towns and today
    short = (out / f"state-vicia.{ext}").read_text(encoding="utf-8")
    assert "Vicia" in short and "Brack" not in short
    if fmt == "json":
        page = json.loads(short)
        assert page["history"] == [] and page["introduction"] and page["today"] and page["towns"]


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_the_note_of_a_state_tells_its_history(tmp_path, fmt):
    folder = tmp_path / "profiles"
    shutil.copytree(DATA, folder)
    target = folder / "2-ad-ostia.json"
    data = json.loads(target.read_text(encoding="utf-8"))
    data["world"]["chronicle"] = chronicle(2, "Brack")
    target.write_text(json.dumps(data), encoding="utf-8")
    export_world(folder, tmp_path / "out", fmt=fmt, say=quiet)
    name = "Blesia/Blesia.md" if fmt == "obsidian" else "index.json"
    text = (tmp_path / "out" / name).read_text(encoding="utf-8")
    assert "Fight at the Ford" in text and "Today" in text
