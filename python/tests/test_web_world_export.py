"""The whole world, or one state, as a vault or a journal for the page: in steps, the files of
``fantasy-lore world --format obsidian|foundry``."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from fantasy_lore.cli import main
from fantasy_lore.web import (
    RenderError,
    cancel_world_export,
    load_world,
    start_world_export,
    step_world_export,
)

WORLD = Path(__file__).parent / "data" / "whole"


def _load() -> None:
    files = [
        {"name": p.name, "profile": json.loads(p.read_text(encoding="utf-8"))}
        for p in sorted(WORLD.glob("*.json"))
    ]
    load_world(json.dumps(files))


def _cli(out: Path, args: list[str]) -> dict[str, str]:
    assert main(["world", str(WORLD), "--output", str(out), *args]) == 0
    return {
        p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
        for p in sorted(out.rglob("*"))
        if p.is_file()
    }


def _page(batch: int, *args, **kwargs) -> tuple[dict[str, str], list[dict]]:
    """Take the export a ``batch`` of steps at a time; the files, and what each call said."""
    start_world_export(*args, **kwargs)
    files: dict[str, str] = {}
    calls: list[dict] = []
    while True:
        said = json.loads(step_world_export(batch))
        calls.append(said)
        assert not (files.keys() & said["files"].keys())  # a file is sent once
        files.update(said["files"])
        if said["finished"]:
            return files, calls


CASES = [
    ("obsidian", "both", True, None, ["--lang", "both", "--players"], 1),
    ("foundry", "en", False, None, ["--lang", "en"], 4),
    ("obsidian", "es", False, "Blesia", ["--lang", "es", "--state", "Blesia"], 3),
    ("foundry", "both", True, "Blesia", ["--lang", "both", "--players", "--state", "Blesia"], 50),
]


@pytest.mark.parametrize(("fmt", "lang", "players", "state", "args", "batch"), CASES)
def test_the_steps_make_the_files_the_command_writes(
    tmp_path, fmt, lang, players, state, args, batch
):
    _load()
    files, calls = _page(batch, fmt, lang, players, False, None, state)
    assert files == _cli(tmp_path / "out", ["--format", fmt, *args])
    assert calls[-1]["written"] > 0 and calls[-1]["skipped"] == 0
    assert calls[-1]["phase"] == "index"


def test_a_state_is_a_part_of_the_world():
    _load()
    whole, _ = _page(5, "obsidian", "en")
    part, _ = _page(5, "obsidian", "en", state="Blesia")
    assert 0 < len(part) < len(whole)


def test_progress_counts_the_towns_and_the_files_come_with_the_steps():
    _load()
    start_world_export("obsidian", "en")
    first = json.loads(step_world_export(1))
    assert (first["phase"], first["number"], first["total"]) == ("generating", 1, 8)
    assert first["files"] == {} and not first["finished"]
    seen = [first]
    while not seen[-1]["finished"]:
        seen.append(json.loads(step_world_export(1)))
    assert [s["phase"] for s in seen].count("writing") == 8
    assert any(s["files"] for s in seen[:-1])  # files before the end, not all at the end


def test_cancel_and_refusals():
    _load()
    start_world_export("obsidian", "en")
    step_world_export(1)
    cancel_world_export()
    with pytest.raises(RenderError, match="no export is running"):
        step_world_export(1)
    with pytest.raises(RenderError, match="no burg of a state named 'Nowhere'"):
        start_world_export("foundry", "en", state="Nowhere")
    with pytest.raises(RenderError, match="does not exist"):
        start_world_export("foundry", "en", content=999)
    with pytest.raises(RenderError, match="unknown format"):
        start_world_export("html", "en")
    with pytest.raises(RenderError, match="unknown language"):
        start_world_export("obsidian", "fr")
