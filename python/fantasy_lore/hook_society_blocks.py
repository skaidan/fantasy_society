"""Rumours of content version 4 about the society, written as blocks of text lines.

A block is one variant a line: the rumour in English, the rumour in Spanish, the truth in English
and the truth in Spanish, apart by `` || `` (for a faction, the truth is the stake that follows the
frame of ``hook_society_factions.FRAMES``). Blank lines and lines that start with ``#`` are skipped.
The marks are those of ``hook_society``. ``hook_society_catalog`` builds the templates from the
blocks of ``hook_society_rel_4``, ``hook_society_roles_4``, ``hook_society_fac_4`` and
``hook_society_hid_4``; ``tests/test_society_rumours_4.py`` holds every line to the rules.
"""

from .content import added

Text = tuple[str, str, str, str]


def block(version: int, text: str) -> list[Text]:
    """The variants of a block, each marked as added in ``version``."""
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split(" || ")]
        if len(parts) != 4 or not all(parts):
            raise ValueError(f"line {number} is not four texts apart by ' || ': {line[:60]!r}")
        found.append(added(version, (parts[0], parts[1], parts[2], parts[3])))
    return found


def pieces(texts: list[Text], size: int = 4) -> list[list[Text]]:
    """``texts`` split in the fewest pieces of at most ``size``, as even as possible."""
    if not texts:
        return []
    count = -(-len(texts) // size)
    each = -(-len(texts) // count)
    return [texts[i : i + each] for i in range(0, len(texts), each)]
