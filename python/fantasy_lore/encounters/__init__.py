"""The encounter tables of a settlement.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import HEADING, build_encounters, encounter_tables, encounters_report_section
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "HEADING",
                "build_encounters",
                "encounter_tables",
                "encounters_report_section",
            ),
        },
    )

__all__ = ["HEADING", "build_encounters", "encounter_tables", "encounters_report_section"]
