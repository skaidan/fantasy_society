"""Laws, courts and penalties.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import SECRET_NOTE, build_laws, law_tags, laws, laws_master, laws_report_section
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "SECRET_NOTE",
                "build_laws",
                "law_tags",
                "laws",
                "laws_master",
                "laws_report_section",
            ),
        },
    )

__all__ = [
    "SECRET_NOTE",
    "build_laws",
    "law_tags",
    "laws",
    "laws_master",
    "laws_report_section",
]
