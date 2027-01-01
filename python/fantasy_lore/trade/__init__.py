"""Trade, markets, prices and coins.

Other subjects import what they need from here; see ``docs/PYTHON_LAYOUT.md``.
"""

from typing import TYPE_CHECKING

from .._lazy import lazy_exports

if TYPE_CHECKING:
    from .build import SECRET_NOTE, build_trade, partner_ids, trade_master, trade_report_section
    from .coins import nice, show_both
    from .prices import CRIME, WEALTH, build_prices, price_tags, prices_report_section
else:
    __getattr__ = lazy_exports(
        __name__,
        {
            "build": (
                "SECRET_NOTE",
                "build_trade",
                "partner_ids",
                "trade_master",
                "trade_report_section",
            ),
            "coins": (
                "nice",
                "show_both",
            ),
            "prices": (
                "CRIME",
                "WEALTH",
                "build_prices",
                "price_tags",
                "prices_report_section",
            ),
        },
    )

__all__ = [
    "CRIME",
    "SECRET_NOTE",
    "WEALTH",
    "build_prices",
    "build_trade",
    "nice",
    "partner_ids",
    "price_tags",
    "prices_report_section",
    "show_both",
    "trade_master",
    "trade_report_section",
]
