"""Pure text formatting for settlements: functions return strings and never print."""

from typing import Any

from .census_lore import census_lines
from .faction_lore import faction_lines
from .hooks import lore_text
from .i18n import Language, district_name, entry_text, translate, translate_adversity
from .map_lore import map_lines
from .map_places import GROUP_KEYS
from .models import (
    CapitalDetails,
    CityDetails,
    FortificationDetails,
    Settlement,
    VillageDetails,
)
from .society_lore import people_lines

WIDTH = 90

# Spanish labels are longer ("Afluencia de visitantes:"), so the value column starts further right
_PAD = {Language.EN: 21, Language.ES: 27}


def _field(label: str, value: Any, indent: int = 2, pad: int = 21) -> str:
    return f"{' ' * indent}{label + ':':<{pad}}{value}"


def _section(title: str) -> list[str]:
    return ["", title, "-" * WIDTH]


def _bullets(title: str, items: list[Any]) -> list[str]:
    lines = [f"  {title} ({len(items)}):"]
    lines.extend(f"    - {item}" for item in items)
    return lines


def _type_name(settlement: Settlement, language: Language) -> str:
    return translate(settlement.settlement_type.name, language)


def _place_name(item: str, language: Language, context: str) -> str:
    return translate(item, language, context)


def settlement_line(settlement: Settlement, language: Language = Language.EN) -> str:
    """One line: name, location and size (used for batch listings)."""
    name = settlement.name
    location = entry_text(settlement.location, language, "location")
    size = entry_text(settlement.size, language, "size")
    return f"{name:30s} | {location:30s} | {translate('Size', language)}: {size}"


def settlement_summary(settlement: Settlement, language: Language = Language.EN) -> str:
    """A short block with the identifying fields and counts of places."""
    t = {key: translate(key, language) for key in ("Location", "Size", "Age", "Specialty", "Seed")}
    pad = _PAD[language]
    if language is Language.EN:
        places = (
            f"{len(settlement.shops)} shops, {len(settlement.services)} services, "
            f"{len(settlement.worship_places)} worship"
        )
        places_label = "Places"
    else:
        places = (
            f"{len(settlement.shops)} tiendas, {len(settlement.services)} servicios, "
            f"{len(settlement.worship_places)} lugares de culto"
        )
        places_label = "Lugares"
    lines = [
        f"{settlement.name} "
        f"({_type_name(settlement, language)}, {t['Seed'].lower()} {settlement.seed})",
        _field(t["Location"], entry_text(settlement.location, language, "location"), pad=pad),
        _field(t["Size"], entry_text(settlement.size, language, "size"), pad=pad),
        _field(t["Age"], entry_text(settlement.age, language, "age"), pad=pad),
        _field(t["Specialty"], entry_text(settlement.specialty, language, "specialty"), pad=pad),
        _field(places_label, places, pad=pad),
    ]
    return "\n".join(lines)


def settlement_full(
    settlement: Settlement, language: Language = Language.EN, *, players: bool = False
) -> str:
    """The complete report: every field, every list and the narrative lore.

    With ``players`` the truths of the hooks are left out of the lore.
    """
    s = settlement
    pad = _PAD[language]

    def t(text: str) -> str:
        return translate(text, language)

    def e(entry: Any, context: str) -> str:
        return entry_text(entry, language, context)

    def field(label: str, value: Any) -> str:
        return _field(t(label), value, pad=pad)

    lines = [
        "=" * WIDTH,
        f"{t('SETTLEMENT')}: {s.name}".center(WIDTH).rstrip(),
        "=" * WIDTH,
    ]

    lines += _section(t("BASIC INFORMATION"))
    lines += [
        field("Type", _type_name(s, language)),
        field("Seed", s.seed),
        field("Location", e(s.location, "location")),
        field("Size", e(s.size, "size")),
        field("Age", e(s.age, "age")),
    ]

    lines += _section(t("STEP 1: BASIC DETAILS"))
    lines += [
        field("Specialty", e(s.specialty, "specialty")),
        field("Visitor Flow", e(s.visitor_flow, "visitor_flow")),
    ]
    if s.condition:
        lines.append(field("Condition", e(s.condition, "condition")))
    details = s.details
    if isinstance(details, FortificationDetails) and details.fortification_type:
        lines.append(
            field("Fortification Type", e(details.fortification_type, "fortification_type"))
        )

    lines += _section(t("STEP 2: COMMUNITY CHARACTERISTICS"))
    for label, value, context in (
        ("Demographics", s.demographics, "demographics"),
        ("Population", s.population_density, "population_density"),
        ("Leadership", s.leadership, "leadership"),
        ("Law Enforcement", s.law_enforcement, "law_enforcement"),
    ):
        if value:
            lines.append(field(label, e(value, context)))
    lines += [
        field("Attitude", e(s.attitude, "attitude")),
        field("Crime Rate", e(s.crime_rate, "crime_rate")),
        field("Wealth", e(s.wealth, "wealth")),
    ]

    if isinstance(details, FortificationDetails) and details.garrison_size:
        lines += _section(t("MILITARY INFORMATION"))
        lines.append(field("Garrison Size", e(details.garrison_size, "garrison_size")))
        military: tuple[tuple[str, Any, str], ...] = (
            ("Soldiers", details.garrison_soldiers, ""),
            ("Purpose", details.purpose, "purpose"),
            ("Morale", details.morale, "morale"),
        )
        for label, value, context in military:
            if value:
                lines.append(field(label, value if label == "Soldiers" else e(value, context)))

    if isinstance(details, CapitalDetails) and details.regions_influenced:
        lines += _section(t("REGIONAL INFLUENCE"))
        lines.append(field("Regions Governed", details.regions_influenced))

    if isinstance(details, VillageDetails) and details.adversities:
        lines += _section(t("ADVERSITIES"))
        lines.extend(f"    - {translate_adversity(a, language)}" for a in details.adversities)

    if settlement.districts:
        lines += _section(t("DISTRICTS"))
        for district in settlement.districts:
            name = district_name(district, language)
            population = translate(district.population, language, "district_population")
            character = translate(district.character, language, "district_character")
            if language is Language.EN:
                lines.append(f"    - {name}: {population}, {character}")
            else:
                lines.append(f"    - {name}: población {population.lower()}, carácter {character}")

    lines += map_lines(s, language)

    landmarks: list[str] = []
    government_buildings: list[str] = []
    military_features: list[str] = []
    support_features: list[str] = []
    if isinstance(details, CityDetails):
        landmarks = details.landmarks
    elif isinstance(details, CapitalDetails):
        landmarks = details.landmarks
        government_buildings = details.government_buildings
    elif isinstance(details, FortificationDetails):
        military_features = details.military_features
        support_features = details.support_features

    lines += _section(t("STEP 3: ESTABLISHMENTS"))
    in_word = "in" if language is Language.EN else "en"

    def where(context: str, item: str) -> str:
        """The district in brackets when the map says where a shop, service or temple stands."""
        index = s.place_districts.get(GROUP_KEYS.get(context, ""), {}).get(item)
        if index is None:
            return ""
        return f" ({in_word} {district_name(s.districts[index], language)})"

    for title, items, context in (
        ("Shops", s.shops, "shop"),
        ("Services", s.services, "service"),
        ("Worship Places", s.worship_places, "worship"),
        ("Landmarks", landmarks, "landmark"),
        ("Government Buildings", government_buildings, "government_building"),
        ("Military Features", military_features, "military_feature"),
        ("Support Features", support_features, "support_feature"),
    ):
        if items:
            lines += _bullets(
                t(title), [_place_name(i, language, context) + where(context, i) for i in items]
            )
            lines.append("")
        elif title in ("Shops", "Services", "Worship Places"):
            lines += [f"  {t(title)}: {t('None')}", ""]
    if lines[-1] == "":
        lines.pop()

    if s.notable_places:
        lines += _section(t("NOTABLE PLACES"))
        for place in s.notable_places:
            kind = _place_name(place.kind, language, place.group)
            site = ""
            if place.district is not None:
                site = f", {in_word} {district_name(s.districts[place.district], language)}"
            lines.append(f"    - {place.name.get(language)} ({kind}{site})")
            lines.append(f"      {place.trait.get(language)}")
            lines.append(f"      {place.story.get(language)}")

    lines += people_lines(s, language)
    lines += faction_lines(s, language)
    lines += census_lines(s, language)

    if s.modifiers:
        lines += _section(t("MODIFIERS"))
        lines.extend(f"  {t(key)}: {value:+d}" for key, value in s.modifiers.items())

    if s.lore:
        lines += _section(t("NARRATIVE (LORE)"))
        lines.append(lore_text(s, language, players=players))

    lines += ["", "=" * WIDTH]
    return "\n".join(lines)
