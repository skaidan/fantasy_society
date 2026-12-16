"""The Python side of the web page (``web/``): the lore of a city profile as text.

The page runs this package in the browser (Pyodide). ``render`` does what
``fantasy-lore generate --profile - --format F --lang L [--players]`` does and returns what
that command prints, so a downloaded file is the file the command line would write. It runs
the command line itself, so it cannot drift from it.
"""

from __future__ import annotations

import contextlib
import io
import sys

from .cli import main


class RenderError(ValueError):
    """The profile or the options were refused; the message is the command line's."""


def render(
    profile_json: str, fmt: str, lang: str, players: bool = False, coherent: bool = False
) -> str:
    """The settlement of a city profile, formatted like ``fantasy-lore generate --profile -``.

    ``fmt`` is one of the CLI formats (``html``, ``markdown``, ``json`` ...) and ``lang`` is
    ``en``, ``es`` or ``both``. The text ends with a newline, as the command's output does.
    ``players`` and ``coherent`` are the command's ``--players`` and ``--coherent``.
    Raises ``RenderError`` with the command's error message when it fails.
    """
    argv = ["generate", "--profile", "-", "--format", fmt, "--lang", lang]
    if players:
        argv.append("--players")
    if coherent:
        argv.append("--coherent")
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
        raise RenderError(message.removeprefix("Error: ") or f"exit status {status}")
    return stdout.getvalue()
