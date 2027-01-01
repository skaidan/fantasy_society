"""The notice board.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        HEADING,
        MASTER_NOTE,
        build_notices,
        notices_master,
        notices_report_section,
        signed_line,
        tags_of,
        text_of,
        where_line,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "HEADING",
                "MASTER_NOTE",
                "build_notices",
                "notices_master",
                "notices_report_section",
                "signed_line",
                "tags_of",
                "text_of",
                "where_line",
            ),
        },
    )

__all__ = [
    "HEADING",
    "MASTER_NOTE",
    "build_notices",
    "notices_master",
    "notices_report_section",
    "signed_line",
    "tags_of",
    "text_of",
    "where_line",
]
