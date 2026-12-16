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
