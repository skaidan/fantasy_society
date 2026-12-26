"""How a relation reason is told: the forms of a faction's name in a sentence, the words that
rule a person out of a bond, and the rendering of a reason for two actors.

Shared by ``society_factions`` (which builds the factions) and ``society_relations`` (which
builds the bonds between people and factions); neither imports the other for these.
"""

import re

from .faction_agreement import grammar, said
from .i18n import LocalizedText, euphony_es, with_article_es
from .models import Faction, Person
from .relation_reasons import REASONS
from .society import agree


def _forms(name: LocalizedText) -> dict[str, dict[str, str]]:
    """The forms of a faction's name inside a sentence, in each language.

    In Spanish the article of the name contracts and is lowered after "de" and "a": "del
    Libro Gris", "al Libro Gris", "de las Máscaras". English keeps the name: "of The Grey Ledger".
    """
    return {
        "en": {"": name.en, "_l": name.en, "_de": f"of {name.en}", "_a": f"to {name.en}"},
        "es": {
            "": name.es,
            "_l": name.es,
            "_de": with_article_es("de", name.es),
            "_a": with_article_es("a", name.es),
        },
    }


# Words of the traits, motivations and secrets that rule a person out of a kind of bond
FORBIDDEN: dict[str, tuple[str, ...]] = {
    "love": ("tells nobody", "told anyone", "has died", "dead friend", "dying stranger", "illness"),
    "shared_secret": ("tells nobody", "told anyone", "told nobody", "trusts nobody"),
    "debt": ("bought up the debts", "without owing a favour"),
}


def _texts(p: Person) -> str:
    return " | ".join((p.trait.en, p.motivation.en, p.secret.en))


def allows(kind: str, person: Person, *, as_source: bool = True) -> bool:
    """Whether the texts of a person are compatible with a bond of this kind."""
    if kind == "debt" and not as_source:
        return True
    text = _texts(person)
    return not any(word in text for word in FORBIDDEN.get(kind, ()))


def render_reason(
    kind: str,
    pair: str,
    index: int,
    source: Person | Faction,
    target: Person | Faction,
) -> LocalizedText:
    """The reason ``index`` of (``kind``, ``pair``) told of two actors, gender and all."""
    en, es = REASONS[kind, pair][index]
    # From content version 15 the words that depend on a faction agree with its name
    grammars = {
        slot: grammar(actor.name.es)
        for slot, actor in (("a", source), ("b", target))
        if isinstance(actor, Faction)
    }
    texts = {"en": en, "es": said(es, grammars)}
    for slot, actor in (("a", source), ("b", target)):
        if isinstance(actor, Faction):
            for language, forms in _forms(actor.name).items():
                text = texts[language]
                for suffix in ("_l", "_de", "_a"):
                    text = text.replace(f"<{slot}{suffix}>", forms[suffix])
                text = text.replace(f"<{slot}>", forms[""])
                texts[language] = text
        else:
            for language in texts:
                texts[language] = texts[language].replace(f"<{slot}>", actor.name)
    gs = source.gender if isinstance(source, Person) else "m"
    gt = target.gender if isinstance(target, Person) else "m"
    for language, text in texts.items():
        text = agree(text, gs)
        text = re.sub(
            r"\[([^|\[\]]*)\|([^|\[\]]*)\]", lambda m: m.group(2) if gt == "f" else m.group(1), text
        )
        texts[language] = text
    return LocalizedText(texts["en"], euphony_es(texts["es"]))
