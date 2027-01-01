"""The lore tells every generated field, in English and in Spanish.

Every non-empty field of ``Settlement`` and of its ``details`` is checked, found by iterating
the dataclass fields: a new field fails here until the lore tells it or it is excluded below
with a reason. A value that the prose paraphrases is checked through the phrase dictionary of
``prose.en`` / ``prose.es`` that the generator uses (so it cannot be dropped silently); any
other value must appear as written (``label - description``, or the translated one).
"""

import dataclasses
import enum
import re
from collections import Counter
from typing import Any

import pytest
from support import PROFILES, generate

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.factions import lore as faction_lore
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language, contract_es, district_name, entry_text, translate
from fantasy_lore.maps.lore import map_paragraph
from fantasy_lore.models import Entry, Settlement
from fantasy_lore.pickers import settlement_key
from fantasy_lore.places import build as places_module
from fantasy_lore.places import districts as district_lore
from fantasy_lore.prose import en as prose_en
from fantasy_lore.prose import es as prose_es
from fantasy_lore.prose import variants as prose_more
from fantasy_lore.society import lore as society_lore

T = SettlementType

# Fields the lore does not tell, each with its reason
EXCLUDED = {
    "seed": "the seed is how the settlement was rolled, not something that exists in the world",
    "modifiers": "dice modifiers: scratch state of the generation",
    "lore": "it is the lore itself",
    "place_districts": "the lore tells where each notable place stands (notable_places); the "
    "full report lists the districts of the shops and services",
    "settlement_type": "told by the heading and the first sentence of every lore",
    "legends": "told by their own section of the report (and by the notes of the places): a "
    "whole-world run may give a legend a wandering story after the lore is written",
    "prices": "told by their own section of the report (prices and market days), not by the lore",
    "trade": "told by its own section of the report (trade), not by the lore",
    "food": "told by its own section of the report (eating and drinking), not by the lore",
    "laws": "told by its own section of the report (laws and punishments), not by the lore",
    "history": "told by its own section of the report (a short history), not by the lore",
    "notices": "told by its own section of the report (the notice board), not by the lore",
    "around": "told by its own section of the report (around the town), not by the lore",
    "weather": "told by its own section of the report (weather through the year), not by the lore",
    "faith": "told by its own section of the report (faith), not by the lore",
    "encounters": "tables for the game master in their own section (encounters)",
}

# Values that the prose paraphrases: (type, field) -> {label: phrase} in each language
_EN: dict[tuple[SettlementType, str], dict[str, str]] = {
    (T.TRADING_POST, "visitor_flow"): prose_en.TRADING_POST_VISITORS_EN,
    (T.TRADING_POST, "condition"): prose_en.TRADING_POST_CONDITION_EN,
    (T.TRADING_POST, "attitude"): prose_en.TRADING_POST_ATTITUDE_EN,
    (T.VILLAGE, "specialty"): prose_en.VILLAGE_PRODUCTION_EN,
    (T.VILLAGE, "demographics"): prose_en.VILLAGE_DEMOGRAPHICS_EN,
    (T.VILLAGE, "population_density"): prose_en.VILLAGE_DENSITY_EN,
    (T.VILLAGE, "wealth"): prose_en.VILLAGE_WEALTH_EN,
    (T.VILLAGE, "attitude"): prose_en.VILLAGE_ATTITUDE_EN,
    (T.FORTIFICATION, "size"): prose_en.FORTIFICATION_SIZE_EN,
    (T.FORTIFICATION, "age"): prose_en.FORTIFICATION_AGE_EN,
    (T.FORTIFICATION, "leadership"): prose_en.FORTIFICATION_COMMAND_EN,
    (T.FORTIFICATION, "population_density"): prose_en.FORTIFICATION_DENSITY_EN,
    (T.FORTIFICATION, "specialty"): prose_en.FORTIFICATION_SPECIALTY_EN,
    (T.FORTIFICATION, "condition"): prose_en.FORTIFICATION_CONDITION_EN,
    (T.FORTIFICATION, "attitude"): prose_en.FORTIFICATION_RELATIONS_EN,
    (T.FORTIFICATION, "visitor_flow"): prose_en.FORTIFICATION_VISITORS_EN,
    (T.FORTIFICATION, "crime_rate"): prose_en.FORTIFICATION_CRIME_EN,
    (T.FORTIFICATION, "wealth"): prose_en.FORTIFICATION_WEALTH_EN,
    (T.FORTIFICATION, "garrison_size"): prose_en.FORTIFICATION_GARRISON_EN,
    (T.FORTIFICATION, "purpose"): prose_en.FORTIFICATION_PURPOSE_EN,
    (T.FORTIFICATION, "morale"): prose_en.FORTIFICATION_MORALE_EN,
}
_ES: dict[tuple[SettlementType, str], dict[str, str]] = {
    (T.TRADING_POST, "visitor_flow"): prose_es.TRADING_POST_VISITORS_ES,
    (T.TRADING_POST, "condition"): prose_es.TRADING_POST_CONDITION_ES,
    (T.TRADING_POST, "attitude"): prose_es.TRADING_POST_ATTITUDE_ES,
    (T.VILLAGE, "specialty"): prose_es.VILLAGE_PRODUCTION_ES,
    (T.VILLAGE, "demographics"): prose_es.VILLAGE_DEMOGRAPHICS_ES,
    (T.VILLAGE, "population_density"): prose_es.VILLAGE_DENSITY_ES,
    (T.VILLAGE, "wealth"): prose_es.VILLAGE_WEALTH_ES,
    (T.VILLAGE, "attitude"): prose_es.VILLAGE_ATTITUDE_ES,
    (T.FORTIFICATION, "size"): prose_es.FORTIFICATION_SIZE_ES,
    (T.FORTIFICATION, "age"): prose_es.FORTIFICATION_AGE_ES,
    (T.FORTIFICATION, "leadership"): prose_es.FORTIFICATION_COMMAND_ES,
    (T.FORTIFICATION, "population_density"): prose_es.FORTIFICATION_DENSITY_ES,
    (T.FORTIFICATION, "specialty"): prose_es.FORTIFICATION_SPECIALTY_ES,
    (T.FORTIFICATION, "condition"): prose_es.FORTIFICATION_CONDITION_ES,
    (T.FORTIFICATION, "attitude"): prose_es.FORTIFICATION_RELATIONS_ES,
    (T.FORTIFICATION, "visitor_flow"): prose_es.FORTIFICATION_VISITORS_ES,
    (T.FORTIFICATION, "crime_rate"): prose_es.FORTIFICATION_CRIME_ES,
    (T.FORTIFICATION, "wealth"): prose_es.FORTIFICATION_WEALTH_ES,
    (T.FORTIFICATION, "garrison_size"): prose_es.FORTIFICATION_GARRISON_ES,
    (T.FORTIFICATION, "purpose"): prose_es.FORTIFICATION_PURPOSE_ES,
    (T.FORTIFICATION, "morale"): prose_es.FORTIFICATION_MORALE_ES,
    # headers that give the size as a fixed phrase
    (T.CITY, "size"): {"Large": "gran centro urbano"},
    (T.CAPITAL, "size"): {"Huge": "enorme ciudad imperial"},
}
# Lists whose items the prose names with an article or a phrase
_ES_ITEMS: dict[tuple[SettlementType, str], dict[str, str]] = {
    (T.FORTIFICATION, "shops"): prose_es.FORTIFICATION_PROVISIONS_ES,
    (T.FORTIFICATION, "services"): prose_es.FORTIFICATION_PROVISIONS_ES,
    (T.FORTIFICATION, "worship_places"): prose_es.FORTIFICATION_WORSHIP_ES,
    (T.FORTIFICATION, "military_features"): prose_es.FORTIFICATION_FEATURES_ES,
    (T.FORTIFICATION, "support_features"): prose_es.FORTIFICATION_FEATURES_ES,
}
_EN_ITEMS: dict[tuple[SettlementType, str], dict[str, str]] = {
    (T.FORTIFICATION, "worship_places"): prose_en.FORTIFICATION_WORSHIP_EN,
}
LIST_CONTEXT = {
    "shops": "shop",
    "services": "service",
    "worship_places": "worship",
    "landmarks": "landmark",
    "government_buildings": "government_building",
}


def _more_phrases(table, label: str, lang: Language) -> tuple[str, ...]:
    """The phrases that ``prose.variants`` adds to a label of one of the tables of the prose."""
    found = prose_more._TABLES.get(id(table))
    if found is None:  # a table that only has its old phrases (city, capital, villa)
        return ()
    more = prose_more.MORE_EN if lang is Language.EN else prose_more.MORE_ES
    return more[found[0]].get(label, ())


def _has(text: str, needle: str) -> bool:
    return needle.lower() in text.lower()


def _entry_missing(stype: SettlementType, field: str, entry: Entry, lore: str, lang: Language):
    phrases = (_EN if lang is Language.EN else _ES).get((stype, field))
    if phrases is not None:
        phrase = phrases.get(entry.label)
        # the phrase of a value the dictionary lacks is a failure too; from content 11 a label
        # has two more phrases and the lore uses one of the three
        options = [phrase, *_more_phrases(phrases, entry.label, lang)] if phrase else []
        return None if any(_has(lore, o) for o in options) else f"phrase {phrase!r} for {entry}"
    if lang is Language.EN:
        return None if _has(lore, str(entry)) else f"{str(entry)!r}"
    forms = {
        entry_text(entry, lang, context, style=style)
        for context in (field, None)
        for style in ("dash", "paren")
    }
    return None if any(_has(lore, form) for form in forms) else f"one of {sorted(forms)}"


def _item_missing(stype: SettlementType, field: str, item: str, lore: str, lang: Language):
    if lang is Language.EN:
        phrases = _EN_ITEMS.get((stype, field))
        needle = phrases[item] if phrases else item
        options = [needle, *(_more_phrases(phrases, item, lang) if phrases else ())]
        if field == "support_features" and item == "Chapel":
            # told once, with the worship places, in whichever of its phrases
            table = prose_en.FORTIFICATION_WORSHIP_EN
            options += ["a chapel", *_more_phrases(table, "Chapel", lang)]
        return None if any(_has(lore, o) for o in options) else needle
    phrases = _ES_ITEMS.get((stype, field))
    if phrases is not None:
        options = [phrases[item], *_more_phrases(phrases, item, lang)]
        if field == "support_features" and item == "Chapel":
            # a chapel that is also a place of worship is told once, with the worship places
            table = prose_es.FORTIFICATION_WORSHIP_ES
            options += [table["Chapel"], *_more_phrases(table, "Chapel", lang)]
        return None if any(_has(lore, o) for o in options) else phrases[item]
    return None if _has(lore, translate(item, lang, LIST_CONTEXT.get(field))) else item


def missing_facts(s: Settlement) -> list[str]:
    """Every field of ``s`` that its lore does not tell, as ``language: field (value)``."""
    problems = []
    # the narrative with the rumours, then the section of the truths for the game master
    lore = {lang: lore_text(s, lang) for lang in (Language.EN, Language.ES)}
    holders: list[tuple[Any, list[dataclasses.Field]]] = [(s, list(dataclasses.fields(s)))]
    if s.details is not None:
        holders.append((s.details, list(dataclasses.fields(s.details))))

    for holder, fields in holders:
        for f in fields:
            if holder is s and f.name == "details" or f.name in EXCLUDED:
                continue
            value = getattr(holder, f.name)
            if not value:
                continue
            for lang, text in lore.items():
                for what in _check(s, f.name, value, text, lang):
                    problems.append(f"{lang.value}: {f.name} {what}")
    return problems


def _told(paragraph: str, lang: Language) -> str:
    """A paragraph as the lore keeps it: the Spanish one contracted ("del Club")."""
    return contract_es(paragraph) if lang is Language.ES else paragraph


def _districts_missing(districts, places, text: str, lang: Language) -> list[str]:
    """Name, type flavour, wealth and inhabitants (or size) of every district, in order."""
    en = lang is Language.EN
    sizes = district_lore.SIZE_WORD_EN if en else district_lore.SIZE_WORD_ES
    empty_words = district_lore.EMPTY_WORDS_EN if en else district_lore.EMPTY_WORDS_ES
    empty_templates = district_lore.EMPTY_EN if en else district_lore.EMPTY_ES
    kinds = district_lore.KIND_EN if en else district_lore.KIND_ES
    missing = []
    position = 0
    for i, (d, plan) in enumerate(
        zip(districts, district_lore.plan_districts(districts), strict=True)
    ):
        paragraph = _told(district_lore.district_paragraph(d, plan, lang), lang)
        where = text.find(paragraph, position)
        if where < 0:
            missing.append(f"{d.name}: its paragraph, in order")
            continue
        position = where + len(paragraph)
        # the notable places that stand here are told in the same paragraph
        whole = text[where:].split("\n\n")[0]
        for place in places:
            if place.district == i and place.name.get(lang) not in whole:
                missing.append(f"{d.name}: {place.kind} stands here")
        if not _has(paragraph, district_name(d, lang)):
            missing.append(f"{d.name}: name")
        flavour = district_lore.flavour_of(d)
        wealth = d.character
        if d.inhabitants == 0:
            if not any(district_lore.matches(t, paragraph) for t in empty_templates):
                missing.append(f"{d.name}: that nobody lives there")
            if district_lore.tells_wealth(wealth) and not _has(paragraph, empty_words[wealth]):
                missing.append(f"{d.name}: wealth")
            if not _has(paragraph, kinds[flavour][1]):
                missing.append(f"{d.name}: type")
            continue
        # the paragraph is one of the sentences written for its type and wealth
        pairs = district_lore.BODIES[(flavour, wealth)]
        if not any(district_lore.matches(p[0 if en else 1], paragraph) for p in pairs):
            missing.append(f"{d.name}: type and wealth")
        if d.inhabitants is not None:
            if d.inhabitants != 1 and str(d.inhabitants) not in paragraph:
                missing.append(f"{d.name}: inhabitants")
        elif sizes[d.population] not in paragraph:
            missing.append(f"{d.name}: size")
    return missing


def _hooks_missing(hooks, text: str, lang: Language) -> list[str]:
    """Every rumour and every truth, numbered, in its own section and in order."""
    missing = []
    marker = "PARA EL MÁSTER" if lang is Language.ES else "FOR THE GAME MASTER"
    rumours, _, truths = text.partition(marker)
    for number, hook in enumerate(hooks, 1):
        if f"{number}. {hook.rumour.get(lang)}" not in rumours:
            missing.append(f"{hook.key}: rumour {number}")
        if f"{number}. {hook.truth.get(lang)}" not in truths:
            missing.append(f"{hook.key}: truth {number}")
    return missing


def _places_missing(places, districts, text: str, lang: Language, key: str) -> list[str]:
    """Name, kind, trait and story of every notable place, as one paragraph each, in order."""
    missing = []
    position = 0
    for place, paragraph in zip(
        places,
        (_told(p, lang) for p in places_module.place_paragraphs(places, lang, districts, key)),
        strict=True,
    ):
        where = text.find(paragraph, position)
        if where < 0:
            missing.append(f"{place.kind}: its paragraph, in order")
            continue
        position = where + len(paragraph)
        for part in ("name", "trait", "story"):
            if _told(getattr(place, part).get(lang), lang) not in paragraph and not (
                part == "name" and getattr(place, part).get(lang).partition(" ")[2] in paragraph
            ):
                missing.append(f"{place.kind}: {part}")
        if place.kind not in places_module.PREFIXES:
            kind = places_module.ENTRIES[place.kind][1 if lang is Language.EN else 2]
            if kind.lower() not in paragraph.lower():
                missing.append(f"{place.kind}: kind")
    return missing


def _society_missing(s: Settlement, text: str, lang: Language) -> list[str]:
    """One paragraph per key character, in order, with the name."""
    missing = []
    position = 0
    for i, person in enumerate(s.society.people):
        paragraph = _told(society_lore.person_paragraph(s, i, lang), lang)
        where = text.find(paragraph, position)
        if where < 0:
            missing.append(f"{person.id}: its paragraph, in order")
            continue
        position = where + len(paragraph)
        if person.name not in paragraph:
            missing.append(f"{person.id}: name")
    missing += _factions_missing(s, text, lang)
    return missing


def _factions_missing(s: Settlement, text: str, lang: Language) -> list[str]:
    """One paragraph per public faction, in order; nothing of a hidden one."""
    missing = []
    position = 0
    used: Counter[str] = Counter()
    for i, faction in enumerate(faction_lore.public_factions(s)):
        paragraph = _told(faction_lore.faction_paragraph(s, faction, i, lang, used), lang)
        where = text.find(paragraph, position)
        if where < 0:
            missing.append(f"{faction.id}: its paragraph, in order")
            continue
        position = where + len(paragraph)
    for faction in s.society.factions:
        if not faction.public and faction.name.get(lang) in lore_text(s, lang, players=True):
            missing.append(f"{faction.id}: hidden, yet named")
    return missing


def _check(s: Settlement, field: str, value: Any, text: str, lang: Language) -> list[str]:
    stype = s.settlement_type
    if field == "name":
        return [] if _has(text, s.name) else [repr(s.name)]
    if field == "adversities":
        found = prose_en.adversity_phrase_en if lang is Language.EN else prose_es.adversity_phrase
        return [a for a in value if not _has(text, found(a, s))]
    if field == "districts":
        return _districts_missing(value, s.notable_places, text, lang)
    if field == "notable_places":
        return _places_missing(value, s.districts, text, lang, settlement_key(s))
    if field == "hooks":
        return _hooks_missing(value, text, lang)
    if field == "map":
        paragraph = _told(map_paragraph(s, lang), lang)
        return [] if value is None or paragraph in text else [paragraph]
    if field == "festivals":
        lost = [f.name.get(lang) for f in value if not _has(text, f.name.get(lang))]
        lost += [f.text.get(lang) for f in value if not _has(text, f.text.get(lang))]
        return lost + [
            f.hook.get(lang) for f in value if f.hook and not _has(text, f.hook.get(lang))
        ]
    if field == "customs":
        return [c.text.get(lang) for c in value if not _has(text, c.text.get(lang))]
    if field == "society":
        return _society_missing(s, text, lang)
    if isinstance(value, Entry):
        miss = _entry_missing(stype, field, value, text, lang)
        return [miss] if miss else []
    if isinstance(value, (bool, enum.Enum)):
        raise AssertionError(f"no way to check {field}: add it to the coverage test")
    if isinstance(value, int):
        return [] if re.search(rf"\b{value}\b", text) else [str(value)]
    if isinstance(value, list) and all(isinstance(i, str) for i in value):
        return [i for i in value if _item_missing(stype, field, i, text, lang)]
    raise AssertionError(f"no way to check {field}={value!r}: add it to the coverage test")


def test_every_field_is_told_or_excluded_with_a_reason():
    assert all(EXCLUDED.values())
    s = EnclaveGenerator().generate_settlement(T.CITY, seed=1)
    names = {f.name for f in dataclasses.fields(s)}
    assert set(EXCLUDED) <= names


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_lore_tells_every_field(stype):
    for seed in range(1, 61):
        s = generate(stype, seed)
        assert missing_facts(s) == [], (stype, seed)


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_lore_tells_every_field_with_a_profile(stype):
    for name in PROFILES:
        for seed in range(1, 21):
            s = generate(stype, seed, name)
            assert missing_facts(s) == [], (stype, name, seed)


def test_the_coverage_check_notices_a_dropped_fact():
    s = EnclaveGenerator().generate_settlement(T.FORTIFICATION, seed=42)
    assert missing_facts(s) == []
    s.lore = dataclasses.replace(s.lore, es=s.lore.es.replace(str(s.details.garrison_soldiers), ""))
    assert any("garrison_soldiers" in p for p in missing_facts(s))
    v = EnclaveGenerator().generate_settlement(T.VILLAGE, seed=7)
    v.lore = dataclasses.replace(v.lore, en=v.lore.en.replace(v.visitor_flow.description, ""))
    assert any("visitor_flow" in p for p in missing_facts(v))


def test_the_coverage_check_notices_a_dropped_hook():
    s = EnclaveGenerator().generate_settlement(T.CITY, seed=42)
    assert missing_facts(s) == [] and len(s.hooks) >= 3
    s.lore = dataclasses.replace(s.lore, en=s.lore.en.replace(s.hooks[1].rumour.en, ""))
    assert any("hooks" in p and "rumour 2" in p for p in missing_facts(s))
