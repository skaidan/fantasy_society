"""The catalogue of the rumours about the society, built from the texts (see ``hook_society``)."""

import dataclasses

from .content import counted, since
from .hook_society import (
    SECRET_ONLY,
    SocietyTemplate,
    faction_finder,
    find_leader_and_ruler,
    find_member_place,
    find_two_families,
    relation_finder,
    role_finder,
)
from .hook_society_factions import FACTIONS, FRAMES, HIDDEN
from .hook_society_people import JOINS, RELATIONS, RELATIONS_B, ROLES
from .hook_types import Variant, say

# Fields of the settlement that a template speaks of, to keep clear of an existing rumour
FACTION_TOPICS = {
    "criminal": ("crime_rate",),
    "temple": ("worship_places",),
    "guard": ("law_enforcement",),
    "noble": ("leadership",),
    "popular": ("wealth",),
}
ROLE_TOPICS = {
    "ruler": ("leadership",),
    "councillor": ("leadership",),
    "law": ("law_enforcement",),
    "worship": ("worship_places",),
}
# The end that a secret relation's rumour speaks of (the symptom belongs to this person)
NAMED_SECRET = {"blackmail": "target"}


def _variants(texts, framed: bool = False) -> tuple[Variant, ...]:
    """The variants of a list of texts; each keeps the content version of its text. A framed
    text takes the frame that counting gives it among the frames of the version that added it."""
    out = []
    for i, text in enumerate(texts):
        r_en, r_es, t_en, t_es = text
        version = since(text)
        if framed:
            frame_en, frame_es = counted(FRAMES, i, version)
            t_en, t_es = f"{frame_en} {t_en}", f"{frame_es} {t_es}"
        variant = say(r_en, r_es, t_en, t_es)
        out.append(dataclasses.replace(variant, since=version) if version > 1 else variant)
    return tuple(out)


def _build() -> tuple[SocietyTemplate, ...]:
    out: list[SocietyTemplate] = []
    for (kind, known), texts in RELATIONS.items():
        named = "source" if known else NAMED_SECRET.get(kind, "source")
        key = f"rel_{kind}_{'known' if known else 'secret'}"
        out.append(
            SocietyTemplate(
                key,
                ("relation", kind, known),
                _variants(texts),
                relation_finder(kind, known, named),
            )
        )
    for kind, texts in RELATIONS_B.items():
        assert kind in SECRET_ONLY
        named = NAMED_SECRET.get(kind, "source")
        out.append(
            SocietyTemplate(
                f"rel_{kind}_b",
                ("relation", kind, False),
                _variants(texts),
                relation_finder(kind, False, named),
            )
        )
    for kind, texts in FACTIONS.items():
        for part, chunk in (("a", texts[:2]), ("b", texts[2:])):
            out.append(
                SocietyTemplate(
                    f"fac_{kind}_{part}",
                    ("faction", kind, True),
                    _variants(chunk, framed=True),
                    faction_finder(kind, True),
                    FACTION_TOPICS.get(kind, ()),
                )
            )
    for kind, texts in HIDDEN.items():
        for part, chunk in (("a", texts[:2]), ("b", texts[2:])):
            out.append(
                SocietyTemplate(
                    f"fac_{kind}_hidden_{part}",
                    ("faction", kind, False),
                    _variants(chunk, framed=True),
                    faction_finder(kind, False),
                    FACTION_TOPICS.get(kind, ()),
                )
            )
    for role, texts in ROLES.items():
        out.append(
            SocietyTemplate(
                f"role_{role}",
                ("role", role),
                _variants(texts),
                role_finder(role),
                ROLE_TOPICS.get(role, ()),
            )
        )
    finders = {
        "leader_and_ruler": find_leader_and_ruler,
        "member_place": find_member_place,
        "two_families": find_two_families,
    }
    for name, texts in JOINS.items():
        out.append(SocietyTemplate(f"join_{name}", ("join", name), _variants(texts), finders[name]))
    return tuple(out)


TEMPLATES: tuple[SocietyTemplate, ...] = _build()
