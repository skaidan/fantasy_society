"""Factions: goals, names, reasons of their relations, agreement of the Spanish and the sections.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .agreement import agreed, grammar, said
    from .goals import ALL_KINDS, GOALS, METHODS, NEW_KINDS, public_goals
    from .lore import (
        FULL_HEADING,
        KIND_LABEL,
        KIND_PHRASE,
        TIES_HEADING,
        faction_paragraph,
        faction_report_sections,
        factions_section,
        known_relations,
        master_blocks,
        public_factions,
    )
    from .names import NAMES
    from .relation_reasons import ALWAYS_SECRET, DIRECTED, PAIRS, REASONS
    from .relation_render import allows, render_reason
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "agreement": (
                "agreed",
                "grammar",
                "said",
            ),
            "goals": (
                "ALL_KINDS",
                "GOALS",
                "METHODS",
                "NEW_KINDS",
                "public_goals",
            ),
            "lore": (
                "FULL_HEADING",
                "KIND_LABEL",
                "KIND_PHRASE",
                "TIES_HEADING",
                "faction_paragraph",
                "faction_report_sections",
                "factions_section",
                "known_relations",
                "master_blocks",
                "public_factions",
            ),
            "names": ("NAMES",),
            "relation_reasons": (
                "ALWAYS_SECRET",
                "DIRECTED",
                "PAIRS",
                "REASONS",
            ),
            "relation_render": (
                "allows",
                "render_reason",
            ),
        },
    )

__all__ = [
    "ALL_KINDS",
    "ALWAYS_SECRET",
    "DIRECTED",
    "FULL_HEADING",
    "GOALS",
    "KIND_LABEL",
    "KIND_PHRASE",
    "METHODS",
    "NAMES",
    "NEW_KINDS",
    "PAIRS",
    "REASONS",
    "TIES_HEADING",
    "agreed",
    "allows",
    "faction_paragraph",
    "faction_report_sections",
    "factions_section",
    "grammar",
    "known_relations",
    "master_blocks",
    "public_factions",
    "public_goals",
    "render_reason",
    "said",
]
