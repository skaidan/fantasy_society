"""People: key characters, families, census, professions, traits, wants and factions.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import ILLITERATE, agree, build_society
    from .census import CensusError, build_census, check_request
    from .census_lore import census_report_section, census_section
    from .constraints import place_flags
    from .factions import add_factions
    from .family import STANDING_RANK
    from .lore import (
        FULL_HEADING,
        KINSHIP_WORD,
        ROLE_NAME,
        STANDING_NAME,
        people_report_sections,
        people_section,
        person_paragraph,
        secrets_section,
    )
    from .names import FEMININE, MASCULINE, SURNAMES
    from .relations import ADULT, theme_of
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "ILLITERATE",
                "agree",
                "build_society",
            ),
            "census": (
                "CensusError",
                "build_census",
                "check_request",
            ),
            "census_lore": (
                "census_report_section",
                "census_section",
            ),
            "constraints": ("place_flags",),
            "factions": ("add_factions",),
            "family": ("STANDING_RANK",),
            "lore": (
                "FULL_HEADING",
                "KINSHIP_WORD",
                "ROLE_NAME",
                "STANDING_NAME",
                "people_report_sections",
                "people_section",
                "person_paragraph",
                "secrets_section",
            ),
            "names": (
                "FEMININE",
                "MASCULINE",
                "SURNAMES",
            ),
            "relations": (
                "ADULT",
                "theme_of",
            ),
        },
    )

__all__ = [
    "ADULT",
    "CensusError",
    "FEMININE",
    "FULL_HEADING",
    "ILLITERATE",
    "KINSHIP_WORD",
    "MASCULINE",
    "ROLE_NAME",
    "STANDING_NAME",
    "STANDING_RANK",
    "SURNAMES",
    "add_factions",
    "agree",
    "build_census",
    "build_society",
    "census_report_section",
    "census_section",
    "check_request",
    "people_report_sections",
    "people_section",
    "person_paragraph",
    "place_flags",
    "secrets_section",
    "theme_of",
]
