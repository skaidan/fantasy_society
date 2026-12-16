"""Pure text formatting for settlements: functions return strings and never print."""

from typing import Any

from .census_lore import census_report_section
from .faction_lore import faction_report_sections
from .hooks import master_for
from .i18n import Language, district_name, entry_text, translate, translate_adversity
from .map_lore import map_report_section
from .map_places import GROUP_KEYS
from .models import (
    CapitalDetails,
    CityDetails,
    FortificationDetails,
    Settlement,
    VillageDetails,
)
from .report import (
    PAD,
    Block,
    Fields,
    Item,
    Items,
    Lore,
    Report,
    Section,
    render_text,
)
from .society_lore import people_report_sections
from .world_lore import world_report_section

_PAD = PAD


def _field(label: str, value: Any, indent: int = 2, pad: int = 21) -> str:
    return f"{' ' * indent}{label + ':':<{pad}}{value}"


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


def settlement_report(
    settlement: Settlement, language: Language = Language.EN, *, players: bool = False
) -> Report:
    """The content of the complete report: every field, every list and the narrative lore.

    It is built once and written by ``render_text`` (``settlement_full``), ``render_markdown``
    and ``render_html``. With ``players`` the truths for the game master are left out.
    """
    s = settlement

    def t(text: str) -> str:
        return translate(text, language)

    def e(entry: Any, context: str) -> str:
        return entry_text(entry, language, context)

    def fields(*rows: tuple[str, Any], layout: str = "padded") -> Fields:
        return Fields(tuple((t(label), str(value)) for label, value in rows), layout)

    sections: list[Section] = []

    sections.append(
        Section(
            t("BASIC INFORMATION"),
            (
                fields(
                    ("Type", _type_name(s, language)),
                    ("Seed", s.seed),
                    ("Location", e(s.location, "location")),
                    ("Size", e(s.size, "size")),
                    ("Age", e(s.age, "age")),
                ),
            ),
        )
    )

    step1: list[tuple[str, Any]] = [
        ("Specialty", e(s.specialty, "specialty")),
        ("Visitor Flow", e(s.visitor_flow, "visitor_flow")),
    ]
    if s.condition:
        step1.append(("Condition", e(s.condition, "condition")))
    details = s.details
    if isinstance(details, FortificationDetails) and details.fortification_type:
        step1.append(("Fortification Type", e(details.fortification_type, "fortification_type")))
    sections.append(Section(t("STEP 1: BASIC DETAILS"), (fields(*step1),)))

    step2 = []
    for label, value, context in (
        ("Demographics", s.demographics, "demographics"),
        ("Population", s.population_density, "population_density"),
        ("Leadership", s.leadership, "leadership"),
        ("Law Enforcement", s.law_enforcement, "law_enforcement"),
    ):
        if value:
            step2.append((label, e(value, context)))
    step2 += [
        ("Attitude", e(s.attitude, "attitude")),
        ("Crime Rate", e(s.crime_rate, "crime_rate")),
        ("Wealth", e(s.wealth, "wealth")),
    ]
    sections.append(Section(t("STEP 2: COMMUNITY CHARACTERISTICS"), (fields(*step2),)))

    if isinstance(details, FortificationDetails) and details.garrison_size:
        military: list[tuple[str, Any]] = [
            ("Garrison Size", e(details.garrison_size, "garrison_size"))
        ]
        extra: tuple[tuple[str, Any, str], ...] = (
            ("Soldiers", details.garrison_soldiers, ""),
            ("Purpose", details.purpose, "purpose"),
            ("Morale", details.morale, "morale"),
        )
        for label, item, context in extra:
            if item:
                military.append((label, item if label == "Soldiers" else e(item, context)))
        sections.append(Section(t("MILITARY INFORMATION"), (fields(*military),)))

    if isinstance(details, CapitalDetails) and details.regions_influenced:
        sections.append(
            Section(
                t("REGIONAL INFLUENCE"),
                (fields(("Regions Governed", details.regions_influenced)),),
            )
        )

    if isinstance(details, VillageDetails) and details.adversities:
        sections.append(
            Section(
                t("ADVERSITIES"),
                (
                    Items(
                        tuple(Item(translate_adversity(a, language)) for a in details.adversities)
                    ),
                ),
            )
        )

    if settlement.districts:
        entries = []
        for district in settlement.districts:
            name = district_name(district, language)
            population = translate(district.population, language, "district_population")
            character = translate(district.character, language, "district_character")
            if language is Language.EN:
                entries.append(Item(f"{name}: {population}, {character}"))
            else:
                entries.append(
                    Item(f"{name}: población {population.lower()}, carácter {character}")
                )
        sections.append(Section(t("DISTRICTS"), (Items(tuple(entries)),)))

    map_section = map_report_section(s, language)
    if map_section is not None:
        sections.append(map_section)
    world_section = world_report_section(s, language)
    if world_section is not None:
        sections.append(world_section)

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

    in_word = "in" if language is Language.EN else "en"

    def where(context: str, item: str) -> str:
        """The district in brackets when the map says where a shop, service or temple stands."""
        index = s.place_districts.get(GROUP_KEYS.get(context, ""), {}).get(item)
        if index is None:
            return ""
        return f" ({in_word} {district_name(s.districts[index], language)})"

    lists: list[Block] = []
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
            found = tuple(
                Item(_place_name(i, language, context) + where(context, i)) for i in items
            )
            lists.append(Items(found, t(title), "count"))
        elif title in ("Shops", "Services", "Worship Places"):
            lists.append(Items((), t(title), "count", empty=t("None")))
    sections.append(Section(t("STEP 3: ESTABLISHMENTS"), tuple(lists)))

    if s.notable_places:
        places = []
        for place in s.notable_places:
            kind = _place_name(place.kind, language, place.group)
            site = ""
            if place.district is not None:
                site = f", {in_word} {district_name(s.districts[place.district], language)}"
            places.append(
                Item(
                    f"{place.name.get(language)} ({kind}{site})",
                    (place.trait.get(language), place.story.get(language)),
                )
            )
        sections.append(Section(t("NOTABLE PLACES"), (Items(tuple(places)),)))

    sections += people_report_sections(s, language)
    sections += faction_report_sections(s, language)
    census = census_report_section(s, language)
    if census is not None:
        sections.append(census)

    if s.modifiers:
        sections.append(
            Section(
                t("MODIFIERS"),
                (
                    Fields(
                        tuple((t(key), f"{value:+d}") for key, value in s.modifiers.items()),
                        "plain2",
                    ),
                ),
            )
        )

    if s.lore:
        master = "" if players else master_for(s, language)
        sections.append(Section(t("NARRATIVE (LORE)"), (Lore(s.lore.get(language), master),)))

    return Report(
        heading=t("SETTLEMENT"),
        name=s.name,
        language=language,
        kind=s.settlement_type.value,
        seed=s.seed,
        location=e(s.location, "location"),
        size=e(s.size, "size"),
        sections=tuple(sections),
    )


def settlement_full(
    settlement: Settlement, language: Language = Language.EN, *, players: bool = False
) -> str:
    """The complete report as text: every field, every list and the narrative lore.

    With ``players`` the truths of the hooks are left out of the lore.
    """
    return render_text(settlement_report(settlement, language, players=players))
