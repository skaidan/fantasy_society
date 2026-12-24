"""The checks that the readers of the JSON files share (city profile, world block, sheet).

Each takes the error class of its reader, so a failure reads the same as ever: the path of the
field and what is wrong with it.
"""

from typing import Any


def object_of(
    error: type[ValueError],
    value: Any,
    path: str,
    required: tuple[str, ...],
    allowed: tuple[str, ...] | None = None,
    *,
    root: str = "",
) -> dict[str, Any]:
    """``value`` as an object with the ``required`` keys and, when ``allowed`` is given, no
    other. An empty ``path`` is the root of the file, which ``root`` words when it is not one."""
    if not isinstance(value, dict):
        raise error(f"{path}: must be an object" if path else root)
    for key in required:
        if key not in value:
            raise error(f"{path}.{key}: missing" if path else f"{key}: missing")
    for key in value:
        if allowed is not None and key not in allowed:
            raise error(f"{path}.{key}: unknown field" if path else f"{key}: unknown field")
    return value


def text_of(
    error: type[ValueError],
    value: Any,
    path: str,
    *,
    limit: int | None = None,
    controls: bool = False,
    multiline: bool = False,
) -> str:
    """``value`` as a text that is not empty, at most ``limit`` characters long, and (when
    ``controls``) free of control characters (a line break is allowed when ``multiline``)."""
    if not isinstance(value, str):
        raise error(f"{path}: must be a string")
    if not value:
        raise error(f"{path}: must not be empty")
    if limit is not None and len(value) > limit:
        raise error(f"{path}: must be at most {limit} characters")
    if controls:
        for c in value:
            if (ord(c) < 32 and not (multiline and c == "\n")) or ord(c) == 127:
                raise error(f"{path}: must not contain control characters")
    return value


def integer_of(error: type[ValueError], value: Any, path: str) -> int:
    """``value`` as an integer (JSON Schema accepts 5.0; a boolean is not an integer in JSON)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise error(f"{path}: must be an integer")
    if isinstance(value, float):
        if not value.is_integer():
            raise error(f"{path}: must be an integer")
        value = int(value)
    return value


def boolean_of(error: type[ValueError], value: Any, path: str) -> bool:
    if not isinstance(value, bool):
        raise error(f"{path}: must be true or false")
    return value
