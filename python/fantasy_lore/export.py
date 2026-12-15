"""Markdown and HTML documents of settlements: the report built once, written by two renderers."""

from collections.abc import Sequence

from .export_html import render_html
from .export_markdown import render_markdown
from .formatting import settlement_report
from .i18n import Language
from .models import Settlement

ALL_LANGUAGES = (Language.EN, Language.ES)


def settlement_markdown(
    settlement: Settlement,
    languages: Sequence[Language] = ALL_LANGUAGES,
    *,
    players: bool = False,
    front_matter: bool = True,
) -> str:
    """One settlement as Markdown with Obsidian front matter; with both languages the Spanish
    part follows the English one under ``# Name (español)``."""
    reports = [settlement_report(settlement, lang, players=players) for lang in languages]
    return render_markdown(reports, with_front_matter=front_matter)


def settlements_html(
    settlements: Sequence[Settlement],
    languages: Sequence[Language] = ALL_LANGUAGES,
    *,
    players: bool = False,
) -> str:
    """One HTML page with every settlement (and each language) as its own article."""
    return render_html(
        [[settlement_report(s, lang, players=players) for lang in languages] for s in settlements]
    )
