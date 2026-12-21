"""The section of the report that lists the ties of a settlement with its neighbours."""

from .i18n import Language
from .models import Settlement
from .report import Item, Items, Section
from .world_ties_text import HEADING, SECRET_LABEL


def ties_report_section(
    settlement: Settlement, language: Language, *, players: bool = False
) -> Section | None:
    """Ties with other towns, one entry each; ``None`` when the settlement has none.

    The game master's copy has what each tie hides under its entry; the players' copy never has
    it, in any format.
    """
    if not settlement.ties:
        return None
    items = []
    for tie in settlement.ties:
        details: tuple[str, ...] = ()
        if tie.secret and not players:
            details = (f"{SECRET_LABEL[language.value]}: {tie.secret.get(language)}",)
        items.append(Item(tie.text.get(language), details))
    return Section(HEADING[language.value], (Items(tuple(items)),))
