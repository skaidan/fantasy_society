"""Rumours and hooks.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import generate_hooks, generate_society_hooks, lore_text, master_for, with_rumours
    from .notable import place_slots
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "generate_hooks",
                "generate_society_hooks",
                "lore_text",
                "master_for",
                "with_rumours",
            ),
            "notable": ("place_slots",),
        },
    )

__all__ = [
    "generate_hooks",
    "generate_society_hooks",
    "lore_text",
    "master_for",
    "place_slots",
    "with_rumours",
]
