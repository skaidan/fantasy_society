"""What a map of the settlement says: rules, places in districts, buildings and prose.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .lore import NOUNS, Noun, map_paragraph, map_report_section
    from .places import GROUP_KEYS, keep_households_at_home, place_in_districts
    from .plans import place_buildings
    from .rules import (
        LAW_TABLES,
        LEADERSHIP_TABLES,
        NO_LAW,
        NOBLE_FACTIONS,
        NOBLE_GOVERNMENTS,
        NOBLE_ROLES,
        STRONGEST_LAW,
        allowed,
        apply_map,
        constrained_entry,
        lacks,
        noble_chance,
        noble_denied,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "lore": (
                "NOUNS",
                "Noun",
                "map_paragraph",
                "map_report_section",
            ),
            "places": (
                "GROUP_KEYS",
                "keep_households_at_home",
                "place_in_districts",
            ),
            "plans": ("place_buildings",),
            "rules": (
                "LAW_TABLES",
                "LEADERSHIP_TABLES",
                "NOBLE_FACTIONS",
                "NOBLE_GOVERNMENTS",
                "NOBLE_ROLES",
                "NO_LAW",
                "STRONGEST_LAW",
                "allowed",
                "apply_map",
                "constrained_entry",
                "lacks",
                "noble_chance",
                "noble_denied",
            ),
        },
    )

__all__ = [
    "GROUP_KEYS",
    "LAW_TABLES",
    "LEADERSHIP_TABLES",
    "NOBLE_FACTIONS",
    "NOBLE_GOVERNMENTS",
    "NOBLE_ROLES",
    "NOUNS",
    "NO_LAW",
    "Noun",
    "STRONGEST_LAW",
    "allowed",
    "apply_map",
    "constrained_entry",
    "keep_households_at_home",
    "lacks",
    "map_paragraph",
    "map_report_section",
    "noble_chance",
    "noble_denied",
    "place_buildings",
    "place_in_districts",
]
