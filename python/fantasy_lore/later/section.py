"""The section "Since then", the secrets of the seasons and their place in the report."""

from ..i18n import Language
from ..models import LaterEvent, Settlement
from ..report import Fields, Item, Items, Section

HEADING = {Language.EN: "SINCE THEN", Language.ES: "DESDE ENTONCES"}

MASTER_HEADING = {Language.EN: "SINCE THEN, BEHIND IT", Language.ES: "DESDE ENTONCES, POR DETRÁS"}

MASTER_NOTE = {
    Language.EN: "and what really happened in the seasons that passed",
    Language.ES: "y lo que pasó de verdad en las estaciones transcurridas",
}

SEASON_NAMES = {
    Language.EN: {"spring": "spring", "summer": "summer", "autumn": "autumn", "winter": "winter"},
    Language.ES: {"spring": "primavera", "summer": "verano", "autumn": "otoño",
                  "winter": "invierno"},
}  # fmt: skip

LABELS = {
    Language.EN: {"now": "Now", "quiet": "Nothing worth telling has happened."},
    Language.ES: {"now": "Ahora", "quiet": "No ha pasado nada digno de contar."},
}

SPANS = {
    Language.EN: ("one season", "half a year", "three seasons", "a year", "five seasons",
                  "a year and a half", "seven seasons", "two years"),
    Language.ES: ("una estación", "medio año", "tres estaciones", "un año", "cinco estaciones",
                  "año y medio", "siete estaciones", "dos años"),
}  # fmt: skip


def now_line(s: Settlement, language: Language) -> str:
    later = s.later
    assert later is not None
    season = SEASON_NAMES[language][later.season]
    span = SPANS[language][later.seasons - 1]
    if language is Language.EN:
        year = "" if later.year is None else f" of the year {later.year} {later.era}".rstrip()
        return f"{season}{year}, {span} later"
    year = "" if later.year is None else f" del año {later.year} {later.era}".rstrip()
    return f"{season}{year}, {span} después"


def _dated(event: LaterEvent, text: str, language: Language) -> str:
    season = SEASON_NAMES[language][event.season_of_year].capitalize()
    return f"{season}: {text}"


def public_lines(s: Settlement, language: Language) -> list[str]:
    """One line for each thing everybody knows, season by season."""
    if s.later is None:
        return []
    found = [_dated(e, e.text.get(language), language) for e in s.later.events if e.text.en]
    return found or [LABELS[language]["quiet"]]


def master_lines(s: Settlement, language: Language) -> list[str]:
    if s.later is None:
        return []
    return [_dated(e, e.secret.get(language), language) for e in s.later.events if e.secret.en]


def later_report_section(s: Settlement, language: Language) -> Section | None:
    if s.later is None:
        return None
    rows = Fields(((LABELS[language]["now"], now_line(s, language)),))
    items = Items(tuple(Item(line) for line in public_lines(s, language)))
    return Section(HEADING[language], (rows, items))


def later_master(s: Settlement, language: Language) -> str:
    found = [f"- {line}" for line in master_lines(s, language)]
    return f"{MASTER_HEADING[language]}:\n" + "\n".join(found) if found else ""
