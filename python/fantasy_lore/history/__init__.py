"""The history of a settlement.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        SECRET_NOTE,
        build_history,
        history_master,
        history_report_section,
        kinds,
        tags_of,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "SECRET_NOTE",
                "build_history",
                "history_master",
                "history_report_section",
                "kinds",
                "tags_of",
            ),
        },
    )

__all__ = [
    "SECRET_NOTE",
    "build_history",
    "history_master",
    "history_report_section",
    "kinds",
    "tags_of",
]
