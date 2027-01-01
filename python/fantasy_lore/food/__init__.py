"""What a settlement eats and drinks.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import build_food, food_report_section, speciality_line
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "build_food",
                "food_report_section",
                "speciality_line",
            ),
        },
    )

__all__ = [
    "build_food",
    "food_report_section",
    "speciality_line",
]
