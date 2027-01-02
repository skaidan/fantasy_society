"""Time passes: the same settlement some seasons later (``--after``).

See ``docs/TIME_PASSES.md``. Other subjects import what they need from here.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .section import (
        HEADING,
        MASTER_NOTE,
        later_master,
        later_report_section,
        master_lines,
        now_line,
        public_lines,
    )
    from .timeline import MAX_SEASONS, advance
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "section": (
                "HEADING",
                "MASTER_NOTE",
                "later_master",
                "later_report_section",
                "master_lines",
                "now_line",
                "public_lines",
            ),
            "timeline": ("MAX_SEASONS", "advance"),
        },
    )

__all__ = [
    "HEADING",
    "MASTER_NOTE",
    "MAX_SEASONS",
    "advance",
    "later_master",
    "later_report_section",
    "master_lines",
    "now_line",
    "public_lines",
]
