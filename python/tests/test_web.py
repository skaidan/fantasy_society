"""The web bridge prints what the command line prints, byte for byte."""

from __future__ import annotations

import io
import itertools
import sys
from pathlib import Path

import pytest

from fantasy_lore.cli import FORMATS, main
from fantasy_lore.web import RenderError, render

PROFILES = Path(__file__).resolve().parents[2] / "data" / "city_profiles"
NAMES = ("underhill", "moonlight", "greenway_wharf")


def _cli(
    profile: str,
    fmt: str,
    lang: str,
    players: bool,
    capsys: pytest.CaptureFixture,
    coherent: bool = False,
) -> str:
    argv = ["generate", "--profile", "-", "--format", fmt, "--lang", lang]
    if players:
        argv.append("--players")
    if coherent:
        argv.append("--coherent")
    real = sys.stdin
    sys.stdin = io.TextIOWrapper(io.BytesIO(profile.encode("utf-8")), encoding="utf-8")
    try:
        assert main(argv) == 0
    finally:
        sys.stdin = real
    return capsys.readouterr().out


@pytest.mark.parametrize(
    ("name", "fmt", "lang", "players", "coherent"),
    [
        (n, f, lang, p, c)
        for n, f, lang, p, c in itertools.product(
            NAMES, ("markdown", "html", "json"), ("en", "es"), (False, True), (False, True)
        )
    ],
)
def test_render_is_the_command_line_output(name, fmt, lang, players, coherent, capsys):
    profile = (PROFILES / f"{name}.json").read_text(encoding="utf-8")
    assert render(profile, fmt, lang, players, coherent) == _cli(
        profile, fmt, lang, players, capsys, coherent
    )


def test_coherent_is_passed_through_to_the_settlement():
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    assert '"coherent": true' in render(profile, "json", "en", False, True)
    assert '"coherent"' not in render(profile, "json", "en", False, False)
    assert '"coherent"' not in render(profile, "json", "en")


def test_every_format_is_accepted():
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    for fmt in FORMATS:
        assert render(profile, fmt, "both").endswith("\n")


def test_an_invalid_profile_gives_the_command_line_message():
    with pytest.raises(RenderError, match="invalid city profile"):
        render("{not json", "html", "en")
    with pytest.raises(RenderError, match="invalid city profile"):
        render("{}", "html", "en")


def test_stdin_is_restored():
    before = sys.stdin
    with pytest.raises(RenderError):
        render("", "html", "en")
    assert sys.stdin is before


def test_render_equals_the_real_command(tmp_path):
    import subprocess

    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    run = subprocess.run(
        [
            sys.executable,
            "-m",
            "fantasy_lore",
            "generate",
            "--profile",
            "-",
            "--format",
            "html",
            "--lang",
            "es",
            "--players",
        ],
        input=profile.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    assert render(profile, "html", "es", True).encode("utf-8") == run.stdout.replace(b"\r\n", b"\n")


def test_the_page_lists_every_content_version_with_a_label_in_both_languages():
    import json

    from fantasy_lore import CONTENT_VERSION
    from fantasy_lore.content_labels import LABELS
    from fantasy_lore.web import content_versions

    listed = json.loads(content_versions())
    assert listed["latest"] == CONTENT_VERSION
    assert [v["version"] for v in listed["versions"]] == list(range(1, CONTENT_VERSION + 1))
    assert sorted(LABELS) == list(range(1, CONTENT_VERSION + 1))
    for entry in listed["versions"]:
        assert entry["en"].strip() and entry["es"].strip()
        assert entry["en"] != entry["es"]


@pytest.mark.parametrize("content", [None, 1, 8, 20, 21, 22])
@pytest.mark.parametrize(("fmt", "players"), [("html", False), ("markdown", True), ("json", False)])
def test_render_with_a_content_version_is_the_command_line_output(content, fmt, players, capsys):
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    argv = ["generate", "--profile", "-", "--format", fmt, "--lang", "en"]
    if players:
        argv.append("--players")
    if content is not None:
        argv += ["--content", str(content)]
    real = sys.stdin
    sys.stdin = io.TextIOWrapper(io.BytesIO(profile.encode("utf-8")), encoding="utf-8")
    try:
        assert main(argv) == 0
    finally:
        sys.stdin = real
    want = capsys.readouterr().out
    assert render(profile, fmt, "en", players, False, content) == want


def test_render_shows_the_content_version_it_was_asked_for():
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    assert '"content": 3' in render(profile, "json", "en", False, False, 3)
    assert '"content": 22' in render(profile, "json", "en", False, False)


@pytest.mark.parametrize("bad", [0, 23, 99, "x"])
def test_render_refuses_a_content_version_that_does_not_exist_like_the_command(bad, capsys):
    profile = (PROFILES / "underhill.json").read_text(encoding="utf-8")
    with pytest.raises(RenderError) as raised:
        render(profile, "json", "en", False, False, bad)
    assert main(["generate", "--type", "city", "--seed", "1", "--content", str(bad)]) == 2
    last = capsys.readouterr().err.strip().splitlines()[-1]
    assert str(raised.value) == last.split("error: ", 1)[1]
    assert "content version" in str(raised.value)
