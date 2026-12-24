"""Rumours of content version 17 about the thirty-six kinds of faction of version 10.

Before version 17 a faction of a kind that version 10 added had no rumour of its own kind (the
catalogue had texts for the fourteen first kinds only): only the general ones about a faction and
the ruler, or about a member's shop, could name it. The texts are in ``hook_society_new_a`` to
``hook_society_new_e``, in the format of ``hook_society_fac_4``; ``hook_society_catalog`` builds
their templates, all of version 17. A kind that is always hidden (``society_factions_10.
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
