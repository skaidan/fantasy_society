"""Rumours about the thirty-six other kinds of faction.

The fourteen first kinds have their texts in ``hook_society_factions``; the texts of the others are
in ``hook_society_new_a`` to ``hook_society_new_e``, in the format of ``hook_society_fac_4``, and
``hook_society_catalog`` builds their templates. A kind that is always hidden (``society.faction_kinds.
ALWAYS_HIDDEN``) has only hidden rumours; a kind that may be either has both.
"""

from . import (
    hook_society_new_a,
    hook_society_new_b,
    hook_society_new_c,
    hook_society_new_d,
    hook_society_new_e,
)
from .hook_society_blocks import Text

_PARTS = (
    hook_society_new_a,
    hook_society_new_b,
    hook_society_new_c,
    hook_society_new_d,
    hook_society_new_e,
)

FACTIONS: dict[str, list[Text]] = {}
HIDDEN: dict[str, list[Text]] = {}
for _part in _PARTS:
    for _kind, _texts in _part.FACTIONS.items():
        assert _kind not in FACTIONS
        FACTIONS[_kind] = _texts
    for _kind, _texts in _part.HIDDEN.items():
        assert _kind not in HIDDEN
        HIDDEN[_kind] = _texts
