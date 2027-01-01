"""Festivals and customs of a settlement.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        HOOKS_NOTE,
        SEASON_NAME,
        SPECIALTY_TAGS,
        Environment,
        build_traditions,
        environment,
        festivals_master,
        festivals_report_section,
        festivals_section,
    )
    from .kinds import ROLES, SEASONS, TAGS
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "Environment",
                "HOOKS_NOTE",
                "SEASON_NAME",
                "SPECIALTY_TAGS",
                "build_traditions",
                "environment",
                "festivals_master",
                "festivals_report_section",
                "festivals_section",
            ),
            "kinds": (
                "ROLES",
                "SEASONS",
                "TAGS",
            ),
        },
    )

__all__ = [
    "Environment",
    "HOOKS_NOTE",
    "ROLES",
    "SEASONS",
    "SEASON_NAME",
    "SPECIALTY_TAGS",
    "TAGS",
    "build_traditions",
    "environment",
    "festivals_master",
    "festivals_report_section",
    "festivals_section",
]
