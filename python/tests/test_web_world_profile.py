"""``set_world_profile``: the page read the city map of one burg of the loaded world."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from fantasy_lore.web import RenderError, load_world, render_world, set_world_profile

WORLD = Path(__file__).parent / "data" / "whole"


def _files() -> list[dict]:
    return [
        {"name": p.name, "profile": json.loads(p.read_text(encoding="utf-8"))}
        for p in sorted(WORLD.glob("*.json"))
    ]


def _burg_id(file: dict) -> int:
    return file["profile"]["world"]["id"]


def test_the_burg_takes_the_new_profile_as_if_the_world_had_loaded_with_it():
    files = _files()
    first, other = files[0], files[1]
    changed = {**first["profile"], "name": "Newname"}
    load_world(json.dumps([{**first, "profile": changed}, *files[1:]]))
    wanted = [render_world(_burg_id(f), "json", "en") for f in (first, other)]

    load_world(json.dumps(files))
    before = render_world(_burg_id(first), "json", "en")
    set_world_profile(first["name"], json.dumps(changed))
    assert [render_world(_burg_id(f), "json", "en") for f in (first, other)] == wanted
    assert wanted[0] != before


def test_a_refused_profile_changes_nothing():
    files = _files()
    load_world(json.dumps(files))
    burg = _burg_id(files[0])
    before = render_world(burg, "json", "en")
    with pytest.raises(RenderError):
        set_world_profile(files[0]["name"], "{}")
    stranger = json.loads(json.dumps(files[0]["profile"]))
    stranger["world"]["id"] = 999_999
    with pytest.raises(RenderError, match="no burg with id 999999"):
        set_world_profile("999999-x.json", json.dumps(stranger))
    assert render_world(burg, "json", "en") == before
