"""The catalogue of the rumours about the society, built from the texts (see ``hook_society``)."""

import dataclasses

from .content import added, counted, since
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
from .hook_society_blocks import pieces
from .hook_society_fac_4 import FACTIONS as FACTIONS_4
from .hook_society_factions import FACTIONS, FRAMES, HIDDEN
from .hook_society_hid_4 import HIDDEN as HIDDEN_4
from .hook_society_people import JOINS, RELATIONS, RELATIONS_B, ROLES
from .hook_society_rel_4 import RELATIONS as RELATIONS_4
from .hook_society_roles_4 import JOINS as JOINS_4
from .hook_society_roles_4 import ROLES as ROLES_4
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


def _more(template: SocietyTemplate, texts, label: str, framed: bool = False):
    """New templates (content version 4) for the texts of version 4 that no old template took:
    ``texts`` in pieces of at most four, each a template like ``template`` with its own key."""
    return [
        added(
            4,
            dataclasses.replace(
                template,
                key=f"{template.key}_{label}{n}",
                variants=_variants(chunk, framed=framed),
            ),
        )
        for n, chunk in enumerate(pieces(list(texts)), 1)
    ]


def _build() -> tuple[SocietyTemplate, ...]:
    out: list[SocietyTemplate] = []
    later: list[SocietyTemplate] = []  # version 4 templates go after every older one
    for (kind, known), texts in RELATIONS.items():
        named = "source" if known else NAMED_SECRET.get(kind, "source")
        key = f"rel_{kind}_{'known' if known else 'secret'}"
        new = RELATIONS_4.get((kind, known), [])
        take = 4 if kind in SECRET_ONLY else 2  # the second template of a secret-only kind takes 2
        out.append(
            SocietyTemplate(
                key,
                ("relation", kind, known),
                _variants(tuple(texts) + tuple(new[:2])),
                relation_finder(kind, known, named),
            )
        )
        base = out[-1]
        later.extend(_more(base, new[take:], "x"))
    for kind, texts in RELATIONS_B.items():
        assert kind in SECRET_ONLY
        named = NAMED_SECRET.get(kind, "source")
        out.append(
            SocietyTemplate(
                f"rel_{kind}_b",
                ("relation", kind, False),
                _variants(tuple(texts) + tuple(RELATIONS_4[(kind, False)][2:4])),
                relation_finder(kind, False, named),
            )
        )
    for kind, texts in FACTIONS.items():
        new = FACTIONS_4.get(kind, [])
        topics = FACTION_TOPICS.get(kind, ())
        for part, chunk in (
            ("a", tuple(texts[:2]) + tuple(new[:2])),
            ("b", tuple(texts[2:]) + tuple(new[2:4])),
        ):
            out.append(
                SocietyTemplate(
                    f"fac_{kind}_{part}",
                    ("faction", kind, True),
                    _variants(chunk, framed=True),
                    faction_finder(kind, True),
                    topics,
                )
            )
        later.extend(_more(out[-1], new[4:], "x", framed=True))
    for kind, texts in HIDDEN.items():
        new = HIDDEN_4.get(kind, [])
        topics = FACTION_TOPICS.get(kind, ())
        for part, chunk in (
            ("a", tuple(texts[:2]) + tuple(new[:2])),
            ("b", tuple(texts[2:]) + tuple(new[2:4])),
        ):
            out.append(
                SocietyTemplate(
                    f"fac_{kind}_hidden_{part}",
                    ("faction", kind, False),
                    _variants(chunk, framed=True),
                    faction_finder(kind, False),
                    topics,
                )
            )
        later.extend(_more(out[-1], new[4:], "x", framed=True))
    for role, texts in ROLES.items():
        out.append(
            SocietyTemplate(
                f"role_{role}",
                ("role", role),
                _variants(tuple(texts) + tuple(ROLES_4.get(role, [])[:2])),
                role_finder(role),
                ROLE_TOPICS.get(role, ()),
            )
        )
        later.extend(_more(out[-1], ROLES_4.get(role, [])[2:], "x"))
    finders = {
        "leader_and_ruler": find_leader_and_ruler,
        "member_place": find_member_place,
        "two_families": find_two_families,
    }
    for name, texts in JOINS.items():
        out.append(
            SocietyTemplate(
                f"join_{name}",
                ("join", name),
                _variants(tuple(texts) + tuple(JOINS_4.get(name, [])[:2])),
                finders[name],
            )
        )
        later.extend(_more(out[-1], JOINS_4.get(name, [])[2:], "x"))
    return tuple(out + later)


TEMPLATES: tuple[SocietyTemplate, ...] = _build()
