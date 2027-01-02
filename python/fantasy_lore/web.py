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
from collections.abc import Iterator
from pathlib import Path

from .city_profile import CityProfile, ProfileError, parse_city_profile, read_city_profile
from .cli import main
from .enclave import EnclaveGenerator
from .export import settlement_tree
from .i18n import Language
from .world import (
    Entry,
    Result,
    RunError,
    Step,
    burg_id_of,
    burg_page,
    burg_settlement,
    make_entries,
    world_steps,
)


class RenderError(ValueError):
    """The profile or the options were refused; the message is the command line's."""


def render(
    profile_json: str,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    after: int = 0,
) -> str:
    """The settlement of a city profile, formatted like ``fantasy-lore generate --profile -``.

    ``fmt`` is one of the CLI formats (``html``, ``markdown``, ``json`` ...) and ``lang`` is
    ``en``, ``es`` or ``both``. The text ends with a newline, as the command's output does.
    ``players``, ``coherent`` and ``after`` are the command's ``--players``, ``--coherent`` and
    ``--after``.
    Raises ``RenderError`` with the command's error message when it fails.
    """
    argv = ["generate", "--profile", "-", "--format", fmt, "--lang", lang]
    if players:
        argv.append("--players")
    if coherent:
        argv.append("--coherent")
    if after:
        argv += ["--after", str(after)]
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
    after: int = 0,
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
        settlement = EnclaveGenerator().generate_settlement(
            profile=profile, coherent=coherent, after=after
        )
    except ProfileError as exc:
        raise RenderError(f"invalid city profile: {exc}") from exc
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


def set_world_profile(name: str, profile_json: str) -> None:
    """Replace the profile of one burg of the loaded world (the page read the burg's city map).

    ``name`` is the file name the burg's profile was loaded with and ``profile_json`` the new
    profile, read as ``load_world`` reads one. The entry of the same burg id takes the new profile
    and keeps its page name; the other burgs stay as they are, and the ties are planned from all
    of them on the next page. Raises ``RenderError``, and changes nothing, when no world is
    loaded, the profile is not valid or the world has no such burg.
    """
    global _world
    if not _world:
        raise RenderError("no world is loaded")
    try:
        profile = read_city_profile(profile_json, name)
    except ProfileError as exc:
        raise RenderError(f"{name}: {exc}") from exc
    burg_id = burg_id_of(profile, Path(name), -1)
    if all(entry.id != burg_id for entry in _world):
        raise RenderError(f"the world has no burg with id {burg_id}")
    # a new list: an export that is running keeps the profiles it started with
    _world = [
        Entry(entry.id, entry.stem, entry.source, profile) if entry.id == burg_id else entry
        for entry in _world
    ]


def render_world(
    burg_id: int,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    state: str | None = None,
) -> str:
    """The page of one burg of the loaded world, as ``fantasy-lore world`` writes it.

    The same text as the file the command writes for that burg, with its ties and its nearby
    burgs, and ``state`` is the command's ``--state``. Only the burg and the towns it has ties
    with are generated (``world.run.burg_page``), so it takes about as long as one settlement.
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
        )
    except RunError as exc:
        raise RenderError(str(exc)) from exc


def export_world_files(
    burg_id: int,
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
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
        )
    except RunError as exc:
        raise RenderError(str(exc)) from exc
    return _files_json(settlement_tree(settlement, fmt, languages, players=players))


# -- a whole world, or one state, as one vault or one journal, in steps ----------------------------


class _Job:
    """A whole-world export that is taken a few steps at a time, so the page stays alive."""

    def __init__(self, steps: Iterator[Step], result: Result, files: dict[str, str]) -> None:
        self.steps = steps
        self.result = result
        self.files = files
        self.messages: list[str] = []
        self.last = Step("generating", 0, 0)


_job: _Job | None = None


def start_world_export(
    fmt: str,
    lang: str,
    players: bool = False,
    coherent: bool = False,
    state: str | None = None,
) -> None:
    """Begin the export of the loaded world, as ``fantasy-lore world DIR --format F`` does.

    ``fmt`` is ``obsidian`` or ``foundry``, ``lang`` is ``en``, ``es`` or ``both`` and ``state`` is
    the command's ``--state``. Take it with ``step_world_export`` until it says it is finished;
    ``cancel_world_export`` drops it. Raises ``RenderError`` with the command's message.
    """
    global _job
    _job = None
    if not _world:
        raise RenderError("no world is loaded")
    if fmt not in ("obsidian", "foundry"):
        raise RenderError(f"unknown format '{fmt}'")
    languages = _languages(lang)
    job = _Job(iter(()), Result(), {})
    try:
        job.steps = world_steps(
            _world,
            job.result,
            job.files.update,
            fmt=fmt,
            languages=languages,
            state=state,
            players=players,
            coherent=coherent,
            say=lambda line: job.messages.append(line) if line.startswith("Error:") else None,
        )
    except RunError as exc:
        raise RenderError(str(exc)) from exc
    _job = job


def step_world_export(count: int = 1) -> str:
    """Take up to ``count`` steps of the export; JSON ``{"files", "phase", "number", "total",
    "finished", "written", "skipped", "messages"}``. The ``files`` are only those the steps made,
    ``{relative path: text}``, so the page need not hold the whole world twice."""
    job = _job
    if job is None:
        raise RenderError("no export is running")
    finished = False
    try:
        for _ in range(max(1, count)):
            step = next(job.steps, None)
            if step is None:
                finished = True
                break
            job.last = step
    except RunError as exc:
        cancel_world_export()
        raise RenderError(str(exc)) from exc
    files = dict(job.files)
    job.files.clear()
    messages = list(job.messages)
    job.messages.clear()
    if finished:
        cancel_world_export()
    return json.dumps(
        {
            "files": files,
            "phase": job.last.phase,
            "number": job.last.number,
            "total": job.last.total,
            "finished": finished,
            "written": job.result.written,
            "skipped": job.result.skipped,
            "messages": messages,
        },
        ensure_ascii=False,
    )


def cancel_world_export() -> None:
    """Drop the export that is running, if any."""
    global _job
    _job = None
