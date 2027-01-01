"""Local legends of the notable places.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        HEADING,
        SAYS,
        TRUTH_NOTE,
        WanderEntry,
        build_legends,
        legend_of,
        legend_story,
        legends_master,
        legends_report_section,
        using_world,
        wander,
        wanderers,
        world_key,
    )
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "HEADING",
                "SAYS",
                "TRUTH_NOTE",
                "WanderEntry",
                "build_legends",
                "legend_of",
                "legend_story",
                "legends_master",
                "legends_report_section",
                "using_world",
                "wander",
                "wanderers",
                "world_key",
            ),
        },
    )

__all__ = [
    "HEADING",
    "SAYS",
    "TRUTH_NOTE",
    "WanderEntry",
    "build_legends",
    "legend_of",
    "legend_story",
    "legends_master",
    "legends_report_section",
    "using_world",
    "wander",
    "wanderers",
    "world_key",
]
