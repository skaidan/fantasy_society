"""The Python side of the web page (``web/``): the lore of a city profile as text.

The page runs this package in the browser (Pyodide). ``render`` does what
``fantasy-lore generate --profile - --format F --lang L [--players]`` does and returns what
that command prints, so a downloaded file is the file the command line would write. It runs
the command line itself, so it cannot drift from it.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

from .city_profile import CityProfile, ProfileError, parse_city_profile, read_city_profile
from .cli import main
from .content import ContentVersionError, check_content, latest
from .content_labels import LABELS
from .enclave import EnclaveGenerator
from .export import settlement_tree
from .i18n import Language
from .world_run import Entry, RunError, burg_page, burg_settlement, make_entries


class RenderError(ValueError):
    """The profile or the options were refused; the message is the command line's."""


def content_versions() -> str:
    """The content versions the page offers, as JSON: the latest number and, for each version
    from 1 to the latest, what it added in English and in Spanish (``content_labels``)."""
    return json.dumps(
        {
            "latest": latest(),
            "versions": [
                {"version": number, "en": LABELS[number][0], "es": LABELS[number][1]}
                for number in range(1, latest() + 1)
            ],
        },
        ensure_ascii=False,
    )


def render(
    profile_json: str,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    content: int | str | None = None,
) -> str:
    """The settlement of a city profile, formatted like ``fantasy-lore generate --profile -``.

    ``fmt`` is one of the CLI formats (``html``, ``markdown``, ``json`` ...) and ``lang`` is
    ``en``, ``es`` or ``both``. The text ends with a newline, as the command's output does.
    ``players``, ``coherent`` and ``content`` are the command's ``--players``, ``--coherent`` and
    ``--content`` (``None``: the latest version); a version that does not exist is refused with
    the command's message.
    Raises ``RenderError`` with the command's error message when it fails.
    """
    argv = ["generate", "--profile", "-", "--format", fmt, "--lang", lang]
    if players:
        argv.append("--players")
    if coherent:
        argv.append("--coherent")
    if content is not None:
        argv += ["--content", str(content)]
    stdin = io.TextIOWrapper(io.BytesIO(profile_json.encode("utf-8")), encoding="utf-8")
    stdout = io.StringIO()
    stderr = io.StringIO()
    real_stdin = sys.stdin
    sys.stdin = stdin
    try:
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            status = main(argv)
    finally:
        sys.stdin = real_stdin
    if status != 0:
        message = stderr.getvalue().strip()
        if status == 2 and "error: " in message:  # argparse: its last line is the message
            message = message.splitlines()[-1].split("error: ", 1)[1]
        raise RenderError(message.removeprefix("Error: ") or f"exit status {status}")
    return stdout.getvalue()


def _languages(lang: str) -> list[Language]:
    if lang == "both":
        return list(Language)
    try:
        return [Language(lang)]
    except ValueError:
        raise RenderError(f"unknown language '{lang}'") from None


def _files_json(files: dict[str, str]) -> str:
    return json.dumps(files, ensure_ascii=False)


def export_files(
    profile_json: str,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    content: int | str | None = None,
) -> str:
    """The files of ``fantasy-lore generate --profile - --format obsidian|foundry --output DIR``,
    as JSON ``{relative path: text}`` (what ``export.settlement_tree`` gives, which the command
    writes; the page makes the zip). ``lang`` is ``en``, ``es`` or ``both``.
    Raises ``RenderError`` with the command's message when it fails.
    """
    if fmt not in ("obsidian", "foundry"):
        raise RenderError(f"unknown format '{fmt}'")
    languages = _languages(lang)
    try:
        profile = read_city_profile(profile_json, "the profile")
        number = check_content(None if content is None else int(content))
        settlement = EnclaveGenerator().generate_settlement(
            profile=profile, coherent=coherent, content=number
        )
    except (ProfileError, ContentVersionError) as exc:
        raise RenderError(
            f"invalid city profile: {exc}" if isinstance(exc, ProfileError) else str(exc)
        ) from exc
    return _files_json(settlement_tree(settlement, fmt, languages, players=players))


# -- an Azgaar world: the profiles ``fantasy-city world --profiles`` writes, read in the page ----

_world: list[Entry] = []


def load_world(files_json: str) -> int:
    """Keep the profiles of a world for ``render_world`` and return how many were read.

    ``files_json`` is a JSON list of ``{"name": "12-some-town.json", "profile": {...}}``: the file
    name that ``fantasy-city world --profiles`` writes for each burg (the page names are made from
    it, as ``fantasy-lore world`` makes them) and the profile it holds. A profile that is not valid
    or repeats a burg is left out, as the command leaves it out; if none is valid the call is
    refused with the first reason.
    """
    global _world
    problems: list[str] = []
    loaded: list[tuple[Path, CityProfile | ProfileError]] = []
    for item in json.loads(files_json):
        try:
            loaded.append((Path(item["name"]), parse_city_profile(item["profile"])))
        except ProfileError as exc:
            loaded.append((Path(item["name"]), exc))
    entries, _ = make_entries(loaded, problems.append)
    if not entries:
        raise RenderError(problems[0].removeprefix("Error: ") if problems else "no profile")
    _world = entries
    return len(entries)


def render_world(
    burg_id: int,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    content: int | str | None = None,
    state: str | None = None,
) -> str:
    """The page of one burg of the loaded world, as ``fantasy-lore world`` writes it.

    The same text as the file the command writes for that burg, with its ties and its nearby
    burgs, and ``state`` is the command's ``--state``. Only the burg and the towns it has ties
    with are generated (``world_run.burg_page``), so it takes about as long as one settlement.
    Raises ``RenderError`` with the command's message when it fails.
    """
    if not _world:
        raise RenderError("no world is loaded")
    if fmt not in ("html", "markdown", "json"):
        raise RenderError(f"unknown format '{fmt}'")
    try:
        language = Language(lang)
    except ValueError:
        raise RenderError(f"unknown language '{lang}'") from None
    try:
        return burg_page(
            _world,
            burg_id,
            fmt=fmt,
            language=language,
            state=state,
            players=players,
            coherent=coherent,
            content=None if content is None else int(content),
        )
    except (RunError, ContentVersionError) as exc:
        raise RenderError(str(exc)) from exc


def export_world_files(
    burg_id: int,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    content: int | str | None = None,
    state: str | None = None,
) -> str:
    """The notes of one burg of the loaded world, as JSON ``{relative path: text}``.

    The burg alone, as ``generate --format obsidian|foundry`` writes a settlement: its notes link
    to one another, and its ties with other towns (made as in the world run, so the same ones) are
    lines of text, not links, because the other towns are not in the folder. ``state`` is the
    command's ``--state``. Raises ``RenderError`` with the command's message when it fails.
    """
    if not _world:
        raise RenderError("no world is loaded")
    if fmt not in ("obsidian", "foundry"):
        raise RenderError(f"unknown format '{fmt}'")
    languages = _languages(lang)
    try:
        settlement, _ = burg_settlement(
            _world,
            burg_id,
            language=languages[0],
            state=state,
            coherent=coherent,
            content=None if content is None else int(content),
        )
    except (RunError, ContentVersionError) as exc:
        raise RenderError(str(exc)) from exc
    return _files_json(settlement_tree(settlement, fmt, languages, players=players))
