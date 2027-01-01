"""Arms of states and burgs, as blazons.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .arms import blazon, plural_en, plural_es
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "arms": (
                "blazon",
                "plural_en",
                "plural_es",
            ),
        },
    )

__all__ = [
    "blazon",
    "plural_en",
    "plural_es",
]
