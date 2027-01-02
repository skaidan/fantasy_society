"""Travel between the burgs of a world.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        FOOT,
        HEADING,
        HORSE,
        KM,
        SHIP,
        build_travel,
        days_text,
        distance_text,
        half_days,
        journey_lines,
        land_days,
        travel_report_section,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "FOOT",
                "HEADING",
                "HORSE",
                "KM",
                "SHIP",
                "build_travel",
                "days_text",
                "distance_text",
                "half_days",
                "journey_lines",
                "land_days",
                "travel_report_section",
            ),
        },
    )

__all__ = [
    "FOOT",
    "HEADING",
    "HORSE",
    "KM",
    "SHIP",
    "build_travel",
    "days_text",
    "distance_text",
    "half_days",
    "journey_lines",
    "land_days",
    "travel_report_section",
]
