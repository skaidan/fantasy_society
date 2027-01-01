"""What lies around a settlement: places nearby, their notices and what the game master knows.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        HEADING,
        MASTER_NOTE,
        around_master,
        around_report_section,
        build_around,
        detail_lines,
        tags_of,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "HEADING",
                "MASTER_NOTE",
                "around_master",
                "around_report_section",
                "build_around",
                "detail_lines",
                "tags_of",
            ),
        },
    )

__all__ = [
    "HEADING",
    "MASTER_NOTE",
    "around_master",
    "around_report_section",
    "build_around",
    "detail_lines",
    "tags_of",
]
