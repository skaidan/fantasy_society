"""People at a glance: look, voice and habit.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import add_glances, glance_line, glance_lines
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "add_glances",
                "glance_line",
                "glance_lines",
            ),
        },
    )

__all__ = [
    "add_glances",
    "glance_line",
    "glance_lines",
]
