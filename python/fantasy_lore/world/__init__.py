"""The Azgaar world: profile data, whole-world runs, ties between towns and their export.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .around import WorldPlace
    from .economy import WorldFlow
    from .export import Step, export_world, world_steps
    from .history import WorldChronicle, WorldEvent
    from .info import (
        ProfileWorld,
        WorldError,
        WorldNearby,
        WorldNeighbour,
        parse_world,
        using_towns_of,
        world_towns,
    )
    from .lore import add_faith, faction_kind, neighbours_of, world_paragraph, world_report_section
    from .rules import apply_world, world_settlement_type
    from .run import (
        Entry,
        Result,
        RunError,
        burg_id_of,
        burg_page,
        burg_settlement,
        make_entries,
        run_world,
    )
    from .sheet import Arms, ArmsCharge, ArmsPart, Meaning
    from .sheet_lore import NOTES_NOTE, world_notes_block
    from .ties_report import ties_report_section
    from .travel import TravelLeg, WorldTravel
    from .wordings import say
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "around": ("WorldPlace",),
            "travel": ("TravelLeg", "WorldTravel"),
            "economy": ("WorldFlow",),
            "export": (
                "Step",
                "export_world",
                "world_steps",
            ),
            "history": ("WorldChronicle", "WorldEvent"),
            "info": (
                "ProfileWorld",
                "WorldError",
                "WorldNearby",
                "WorldNeighbour",
                "parse_world",
                "using_towns_of",
                "world_towns",
            ),
            "lore": (
                "add_faith",
                "faction_kind",
                "neighbours_of",
                "world_paragraph",
                "world_report_section",
            ),
            "rules": (
                "apply_world",
                "world_settlement_type",
            ),
            "run": (
                "Entry",
                "Result",
                "RunError",
                "burg_id_of",
                "burg_page",
                "burg_settlement",
                "make_entries",
                "run_world",
            ),
            "sheet": (
                "Arms",
                "ArmsCharge",
                "ArmsPart",
                "Meaning",
            ),
            "sheet_lore": (
                "NOTES_NOTE",
                "world_notes_block",
            ),
            "ties_report": ("ties_report_section",),
            "wordings": ("say",),
        },
    )

__all__ = [
    "Arms",
    "ArmsCharge",
    "ArmsPart",
    "Entry",
    "Meaning",
    "NOTES_NOTE",
    "ProfileWorld",
    "Result",
    "RunError",
    "Step",
    "WorldChronicle",
    "WorldError",
    "WorldEvent",
    "WorldFlow",
    "WorldNearby",
    "WorldNeighbour",
    "WorldPlace",
    "TravelLeg",
    "WorldTravel",
    "add_faith",
    "apply_world",
    "burg_id_of",
    "burg_page",
    "burg_settlement",
    "export_world",
    "faction_kind",
    "make_entries",
    "neighbours_of",
    "parse_world",
    "run_world",
    "say",
    "ties_report_section",
    "using_towns_of",
    "world_notes_block",
    "world_paragraph",
    "world_report_section",
    "world_settlement_type",
    "world_steps",
    "world_towns",
]
