"""Weather through the year.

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
        build_weather,
        master_lines,
        season_lines,
        weather_master,
        weather_report_section,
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
                "build_weather",
                "master_lines",
                "season_lines",
                "weather_master",
                "weather_report_section",
            ),
        },
    )

__all__ = [
    "HEADING",
    "LABELS",
    "MASTER_HEADING",
    "MASTER_NOTE",
    "build_weather",
    "master_lines",
    "season_lines",
    "weather_master",
    "weather_report_section",
]
