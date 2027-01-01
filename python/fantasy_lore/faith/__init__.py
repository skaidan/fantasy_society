"""The faith of a settlement.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        HEADING,
        LABELS,
        MASTER_HEADING,
        MASTER_NOTE,
        build_faith,
        faith_blocks,
        faith_master,
        faith_report_section,
        master_lines,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "HEADING",
                "LABELS",
                "MASTER_HEADING",
                "MASTER_NOTE",
                "build_faith",
                "faith_blocks",
                "faith_master",
                "faith_report_section",
                "master_lines",
            ),
        },
    )

__all__ = [
    "HEADING",
    "LABELS",
    "MASTER_HEADING",
    "MASTER_NOTE",
    "build_faith",
    "faith_blocks",
    "faith_master",
    "faith_report_section",
    "master_lines",
]
