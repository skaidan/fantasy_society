"""What the stories of the notable places say about whoever runs them.

The traits and stories of ``places_text`` name people only by role, but a few imply something
about the keeper's household: "the owners still lay the table" needs more than one person in
the house, "the innkeeper's children" needs a child. Each is keyed by a piece of the English
text (so reordering the pools breaks nothing) and the flags are:

``together``  the family has at least two members (nobody lives alone)
``children``  the family lists at least one child

Gender is never constrained: the Spanish texts say "quien lleva la posada" instead of a noun
that would pick a gender (see the rewordings in ``places_text``).
"""

from .models import NotablePlace
from .places import family_of
from .places_text import STORIES, TRAITS

# (family, "story" or "trait", start of the English text) -> flag
CONSTRAINTS: dict[tuple[str, str, str], str] = {
    ("tavern", "story", "The back room is kept for a family"): "together",
    ("tavern", "story", "Under one floorboard lies a purse"): "together",
    ("inn", "story", "A scholar rented one room"): "children",
    ("inn", "story", "The sign was painted by a guest"): "together",
    ("inn", "story", "The innkeeper's family has kept"): "together",
    ("inn", "story", "Somebody once hid a coin"): "together",
    ("smith", "story", "The forge was lit with a coal"): "together",
    ("smith", "story", "The family rule says"): "together",
    ("smith", "story", "A set of iron hinges"): "together",
    ("smith", "story", "The smith's family always keeps"): "together",
    ("grove", "story", "Each newborn in the keeper's family"): "together",
    ("mage", "story", "An experiment gone wrong"): "together",
    ("mage", "story", "The sign above the door"): "together",
    ("stables", "story", "A rider once paid for a month's feed"): "together",
    ("stables", "story", "The ostler's family has a rule"): "together",
    ("food", "story", "A feast was once ordered"): "together",
    ("food", "story", "A thief who broke in one night"): "together",
}

POOLS = {"trait": TRAITS, "story": STORIES}


def place_flags(place: NotablePlace) -> frozenset[str]:
    """The flags that the trait and the story of a place put on its keeper's family."""
    family = family_of(place.kind)
    flags = set()
    for what, text in (("trait", place.trait.en), ("story", place.story.en)):
        for (fam, kind, start), flag in CONSTRAINTS.items():
            if fam == family and kind == what and text.startswith(start):
                flags.add(flag)
    return frozenset(flags)


def constrained_texts() -> list[tuple[str, str, str]]:
    """Every (family, kind, English text) that carries a constraint, for the tests."""
    found: list[tuple[str, str, str]] = []
    for (fam, kind, start), _ in CONSTRAINTS.items():
        pool = POOLS[kind][fam]
        found.extend((fam, kind, en) for en, _es in pool if en.startswith(start))
    return found
