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

from .cli import main
from .content import latest
from .content_labels import LABELS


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
