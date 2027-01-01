"""Notable places and districts.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import (
        ENTRIES,
        HEADING,
        PREFIXES,
        choose_places,
        districts_with_places,
        family_of,
        place_paragraphs,
        place_ref,
    )
    from .districts import KIND_EN, KIND_ES, ROLLED, flavour_of
    from .names import Adj, Noun, adjective_names
    from .stories import STORIES
    from .traits import TRAITS
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "ENTRIES",
                "HEADING",
                "PREFIXES",
                "choose_places",
                "districts_with_places",
                "family_of",
                "place_paragraphs",
                "place_ref",
            ),
            "districts": (
                "KIND_EN",
                "KIND_ES",
                "ROLLED",
                "flavour_of",
            ),
            "names": (
                "Adj",
                "Noun",
                "adjective_names",
            ),
            "stories": ("STORIES",),
            "traits": ("TRAITS",),
        },
    )

__all__ = [
    "Adj",
    "ENTRIES",
    "HEADING",
    "KIND_EN",
    "KIND_ES",
    "Noun",
    "PREFIXES",
    "ROLLED",
    "STORIES",
    "TRAITS",
    "adjective_names",
    "choose_places",
    "districts_with_places",
    "family_of",
    "flavour_of",
    "place_paragraphs",
    "place_ref",
]
