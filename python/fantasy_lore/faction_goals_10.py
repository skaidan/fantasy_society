"""The texts of the thirty-six kinds of faction of content version 10, read from ``faction_texts_10``.

The text is in blocks that start with a header: ``[kind]`` for the goals (``theme | English ||
Spanish``, a ``!`` before the theme marks a goal that only a hidden faction has), ``[kind
methods]`` for the methods, ``[kind names]`` for the names and ``[kind phrase]`` for the phrase
that tells what the faction is. English and Spanish are apart by `` || ``; ``#`` lines are
comments.
"""

from .faction_texts_10 import TEXT

# (private, theme, English, Spanish)
NewGoal = tuple[bool, str, str, str]
Pair = tuple[str, str]


def _split(text: str) -> dict[tuple[str, str], list[str]]:
    """The lines of ``text`` by (kind, part) of the block they are in."""
    blocks: dict[tuple[str, str], list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("["):
            head = line.strip("[] ")
            kind, _, part = head.partition(" ")
            current = blocks.setdefault((kind, part or "goals"), [])
        elif line and not line.startswith("#") and current is not None:
            current.append(line)
    return blocks


def _pair(line: str) -> Pair:
    english, spanish = line.split(" || ")
    return english.strip(), spanish.strip()


def _goal(line: str) -> NewGoal:
    head, rest = line.split(" | ", 1)
    english, spanish = _pair(rest)
    return head.startswith("!"), head.lstrip("!").strip(), english, spanish


_BLOCKS = _split(TEXT)
# The kinds in the order of ``docs`` (the order decides the order of the draws)
ORDER = (
    "smugglers", "mercenaries", "cult", "rival_house", "artists", "beggars", "heretics",
    "healers", "gamblers", "moneylenders", "charity", "reformers", "foreigners", "hunters",
    "spies", "forbidden", "monster_hunters", "wardens", "carters", "brewers", "widows",
    "duellists", "troupe", "pilgrims", "ratcatchers", "gravediggers", "alchemists",
    "youth_gang", "debtors", "loyalists", "followers", "relic_dealers", "knights", "midwives",
    "watchmen", "letterwriters",
)  # fmt: skip
GOALS_10: dict[str, list[NewGoal]] = {
    k: [_goal(x) for x in _BLOCKS[k, "goals"]] for k in ORDER if (k, "goals") in _BLOCKS
}
METHODS_10: dict[str, list[Pair]] = {k: [_pair(x) for x in _BLOCKS[k, "methods"]] for k in GOALS_10}
NAMES_10: dict[str, list[Pair]] = {k: [_pair(x) for x in _BLOCKS[k, "names"]] for k in GOALS_10}
PHRASES_10: dict[str, Pair] = {k: _pair(_BLOCKS[k, "phrase"][0]) for k in GOALS_10}
