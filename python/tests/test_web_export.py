"""The web bridge's folder exports are the files the command line writes, byte for byte."""

from __future__ import annotations

import io
import json
import sys
from pathlib import Path

import pytest

from fantasy_lore.cli import main
from fantasy_lore.web import RenderError, export_files, export_world_files, load_world
from fantasy_lore.world_run import burg_settlement

ROOT = Path(__file__).resolve().parents[2]
PROFILES = ROOT / "data" / "city_profiles"
WORLD = Path(__file__).parent / "data" / "whole"


def _cli_tree(profile: str, args: list[str], out: Path) -> dict[str, str]:
    argv = ["generate", "--profile", "-", "--output", str(out), *args]
    real = sys.stdin
    sys.stdin = io.TextIOWrapper(io.BytesIO(profile.encode("utf-8")), encoding="utf-8")
    try:
        assert main(argv) == 0
    finally:
        sys.stdin = real
    return {
        path.relative_to(out).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(out.rglob("*"))
        if path.is_file()
    }


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
@pytest.mark.parametrize(
    ("lang", "players", "coherent", "content"),
    [
        ("en", False, False, None),
        ("es", True, False, None),
        ("both", False, True, 3),
        ("both", True, False, 1),
    ],
)
@pytest.mark.parametrize("name", ["underhill", "greenway_wharf"])
def test_export_files_are_the_files_the_command_writes(
    name, fmt, lang, players, coherent, content, tmp_path
):
    profile = (PROFILES / f"{name}.json").read_text(encoding="utf-8")
    args = ["--format", fmt, "--lang", lang]
    if players:
        args.append("--players")
    if coherent:
        args.append("--coherent")
    if content is not None:
        args += ["--content", str(content)]
    want = _cli_tree(profile, args, tmp_path / "out")
    got = json.loads(export_files(profile, fmt, lang, players, coherent, content))
    assert got == want
    assert len(got) > 3


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_players_copy_has_no_secret(fmt):
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    gm = "\n".join(json.loads(export_files(profile, fmt, "both", False)).values())
    players = "\n".join(json.loads(export_files(profile, fmt, "both", True)).values())
    assert "secret" in gm.lower()
    assert 'class="secret"' not in players
    assert "For the game master" not in players


def test_export_refusals():
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    with pytest.raises(RenderError, match="unknown format"):
        export_files(profile, "html", "en")
    with pytest.raises(RenderError, match="unknown language"):
        export_files(profile, "obsidian", "fr")
    with pytest.raises(RenderError, match="invalid city profile"):
        export_files("{}", "obsidian", "en")
    with pytest.raises(RenderError, match="does not exist"):
        export_files(profile, "obsidian", "en", content=999)


def _load() -> None:
    files = [
        {"name": p.name, "profile": json.loads(p.read_text(encoding="utf-8"))}
        for p in sorted(WORLD.glob("*.json"))
    ]
    load_world(json.dumps(files))


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
@pytest.mark.parametrize("lang", ["en", "es", "both"])
def test_world_export_is_the_burg_as_a_settlement(fmt, lang):
    from fantasy_lore import web
    from fantasy_lore.export import settlement_tree

    _load()
    got = json.loads(export_world_files(3, fmt, lang, True))
    settlement, _ = burg_settlement(web._world, 3, coherent=False)
    languages = web._languages(lang)
    assert got == settlement_tree(settlement, fmt, languages, players=True)
    assert any(path.endswith(("journal.json", ".md")) for path in got)


def test_world_export_is_stable_and_refuses_like_the_world():
    _load()
    first = export_world_files(20, "obsidian", "en")
    assert first == export_world_files(20, "obsidian", "en")
    with pytest.raises(RenderError, match="no burg 999 in the world"):
        export_world_files(999, "obsidian", "en")
    with pytest.raises(RenderError, match="no burg of a state named 'Nowhere'"):
        export_world_files(3, "foundry", "en", state="Nowhere")
    with pytest.raises(RenderError, match="unknown format"):
        export_world_files(3, "html", "en")
