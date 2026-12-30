"""Long lists of options written as blocks of text, one option a line."""

from __future__ import annotations


def pairs(block: str) -> list[tuple[str, str]]:
    """The English and Spanish options of a block of text.

    One option a line, the English text and the Spanish text apart by `` || ``; blank lines and
    lines that start with ``#`` are skipped. The long lists of the people (``society_traits_2``,
    ``society_wants_2``) are written this way, so that each option is one line to read and to check.
    """
    found = []
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(" || ")
        if len(parts) != 2 or not all(part.strip() for part in parts):
            raise ValueError(f"line {number} is not 'English || Spanish': {line!r}")
        found.append((parts[0].strip(), parts[1].strip()))
    return found
