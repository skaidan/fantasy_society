"""The place itself as the seasons pass: prices, festivals, what lies around, laws, buildings."""

from __future__ import annotations

from dataclasses import replace

from ..dice import derived_rng
from ..food import build_food
from ..i18n import Language, LocalizedText
from ..laws import build_laws
from ..models import NotablePlace
from ..places import place_ref
from ..trade import nice, show_both
from . import texts_place as texts
from .lines import join
from .state import State

# how much food moves, by what the year brings
PRICE_FACTOR = {"DROUGHT": 1.35, "FLOOD": 1.3, "HARVEST": 0.8, "LEAN": 1.2}


def prices(state: State) -> bool:
    """Once a year the food is dearer or cheaper, as the weather of the year has it."""
    year = f"prices:{(state.season - 1) // 4}"
    sheet = state.s.prices
    if sheet is None or year in state.done:
        return False
    state.done.add(year)
    key = state.s.weather.year_key if state.s.weather is not None else "ordinary"
    block = {"dry": "DROUGHT", "wet": "FLOOD"}.get(key) or state.rng.choice(("HARVEST", "LEAN"))
    line = state.picker.line(getattr(texts, block))
    factor = PRICE_FACTOR[block]
    mood = "cheap" if factor < 1 else "dear"
    why = LocalizedText(
        f"{mood.title()}: this year's harvest",
        f"{'Barato' if factor < 1 else 'Caro'}: la cosecha de este año",
    )
    for price in sheet.items:
        if price.group == "food":
            price.copper = max(1, nice(price.copper * factor))
            price.shown = show_both(price.copper, sheet.currency)
            price.why, price.mood = why, mood
    if state.s.food is not None:
        state.s.food = build_food(state.s)
    state.say("prices", line)
    return True


def festival(state: State) -> bool:
    found = [
        f
        for f in state.s.festivals
        if f.season == state.season_of_year and f"festival:{f.key}" not in state.done
    ]
    if not found:
        return False
    chosen = state.rng.choice(found)
    state.done.add(f"festival:{chosen.key}")
    state.say("festival", state.picker.line(texts.FESTIVAL, {"festival": chosen.name}))
    return True


def around(state: State) -> bool:
    """A place around the settlement stops being a danger (never one of the map's markers)."""
    found = [p for p in state.s.around if p.level != "safe" and not p.marker]
    if not found:
        return False
    place = state.rng.choice(found)
    line = state.picker.line(texts.CLEARED, {"place": place.name})
    season = LocalizedText(*SEASON_WORDS[state.season_of_year])
    quiet = state.picker.line(texts.CLEARED_NOTE, {"season": season})
    place.level = "safe"
    place.danger = quiet
    place.secret = LocalizedText()
    state.say("around", line)
    return True


def law(state: State) -> bool:
    laws = state.s.laws
    if laws is None:
        return False
    kept = state.s.faith.law if state.s.faith is not None else ""
    old = [r for r in laws.rules if r.key != kept and r.key not in state.done]
    if len(laws.rules) > 2 and old and state.rng.random() < 0.5:
        rule = state.rng.choice(old)
        laws.rules.remove(rule)
        block = texts.LAW_REPEALED
    else:
        stream = derived_rng(state.s.seed or 0, f"later-laws:{state.season}")
        fresh = build_laws(replace(state.s, seed=stream.randrange(1 << 30)))
        up = {r.key for r in laws.rules} | state.done
        new = [r for r in fresh.rules if r.key not in up]
        if not new:
            return False
        rule = state.rng.choice(new)
        laws.rules.append(rule)
        block = texts.LAW_PASSED
    state.done.add(rule.key)
    state.say("law", state.picker.line(block, {"law": rule.law}))
    return True


def building(state: State) -> bool:
    found = [p for p in state.s.notable_places if f"building:{p.name.en}" not in state.done]
    if not found:
        return False
    place = state.rng.choice(found)
    state.done.add(f"building:{place.name.en}")
    burned = state.rng.random() < 0.5
    line = state.picker.line(texts.BURNED if burned else texts.REPAIRED, {"place": _ref(place)})
    mark = state.picker.line(texts.BURNED_MARK if burned else texts.REPAIRED_MARK)
    place.trait = join(place.trait, mark)
    state.say("building", line)
    return True


def _ref(place: NotablePlace) -> LocalizedText:
    """The place with its article, as it is named inside a sentence."""
    return LocalizedText(place_ref(place, Language.EN), place_ref(place, Language.ES))


SEASON_WORDS = {
    "spring": ("spring", "primavera"),
    "summer": ("summer", "verano"),
    "autumn": ("autumn", "otoño"),
    "winter": ("winter", "invierno"),
}
