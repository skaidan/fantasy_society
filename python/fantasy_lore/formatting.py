"""Pure text formatting for settlements: functions return strings and never print."""

from typing import Any

from .around import around_report_section
from .encounters import encounters_report_section
from .factions import faction_report_sections
from .faith import faith_report_section
from .festivals import festivals_report_section
from .food import food_report_section
from .history import history_report_section
from .hooks import master_for
from .i18n import Language, district_name, entry_text, translate, translate_adversity
from .later import later_report_section
from .laws import laws_report_section
from .legends import legends_report_section
from .maps import GROUP_KEYS, map_report_section
from .models import CapitalDetails, CityDetails, FortificationDetails, Settlement, VillageDetails
from .notices import notices_report_section
from .report import PAD, Block, Fields, Item, Items, Lore, Report, Section, render_text
from .society import census_report_section, people_report_sections
from .trade import prices_report_section, trade_report_section
from .travel import travel_report_section
from .weather import weather_report_section
from .world import ties_report_section, world_report_section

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


class _View:
    """A settlement and a language, with the helpers every section of the report uses."""

    def __init__(self, settlement: Settlement, language: Language) -> None:
        self.s = settlement
        self.language = language
        self.in_word = "in" if language is Language.EN else "en"

    def t(self, text: str) -> str:
        return translate(text, self.language)

    def e(self, entry: Any, context: str) -> str:
        return entry_text(entry, self.language, context)

    def fields(self, *rows: tuple[str, Any], layout: str = "padded") -> Fields:
        return Fields(tuple((self.t(label), str(value)) for label, value in rows), layout)


def _basic_section(v: _View) -> Section:
    s = v.s
    return Section(
        v.t("BASIC INFORMATION"),
        (
            v.fields(
                ("Type", _type_name(s, v.language)),
                ("Seed", s.seed),
                ("Location", v.e(s.location, "location")),
                ("Size", v.e(s.size, "size")),
                ("Age", v.e(s.age, "age")),
            ),
        ),
    )


def _details_section(v: _View) -> Section:
    s = v.s
    rows: list[tuple[str, Any]] = [
        ("Specialty", v.e(s.specialty, "specialty")),
        ("Visitor Flow", v.e(s.visitor_flow, "visitor_flow")),
    ]
    if s.condition:
        rows.append(("Condition", v.e(s.condition, "condition")))
    details = s.details
    if isinstance(details, FortificationDetails) and details.fortification_type:
        rows.append(("Fortification Type", v.e(details.fortification_type, "fortification_type")))
    return Section(v.t("STEP 1: BASIC DETAILS"), (v.fields(*rows),))


def _community_section(v: _View) -> Section:
    s = v.s
    rows = []
    for label, value, context in (
        ("Demographics", s.demographics, "demographics"),
        ("Population", s.population_density, "population_density"),
        ("Leadership", s.leadership, "leadership"),
        ("Law Enforcement", s.law_enforcement, "law_enforcement"),
    ):
        if value:
            rows.append((label, v.e(value, context)))
    rows += [
        ("Attitude", v.e(s.attitude, "attitude")),
        ("Crime Rate", v.e(s.crime_rate, "crime_rate")),
        ("Wealth", v.e(s.wealth, "wealth")),
    ]
    return Section(v.t("STEP 2: COMMUNITY CHARACTERISTICS"), (v.fields(*rows),))


def _military_section(v: _View) -> Section | None:
    details = v.s.details
    if not (isinstance(details, FortificationDetails) and details.garrison_size):
        return None
    rows: list[tuple[str, Any]] = [("Garrison Size", v.e(details.garrison_size, "garrison_size"))]
    extra: tuple[tuple[str, Any, str], ...] = (
        ("Soldiers", details.garrison_soldiers, ""),
        ("Purpose", details.purpose, "purpose"),
        ("Morale", details.morale, "morale"),
    )
    for label, item, context in extra:
        if item:
            rows.append((label, item if label == "Soldiers" else v.e(item, context)))
    return Section(v.t("MILITARY INFORMATION"), (v.fields(*rows),))


def _regional_section(v: _View) -> Section | None:
    details = v.s.details
    if not (isinstance(details, CapitalDetails) and details.regions_influenced):
        return None
    return Section(
        v.t("REGIONAL INFLUENCE"), (v.fields(("Regions Governed", details.regions_influenced)),)
    )


def _adversities_section(v: _View) -> Section | None:
    details = v.s.details
    if not (isinstance(details, VillageDetails) and details.adversities):
        return None
    return Section(
        v.t("ADVERSITIES"),
        (Items(tuple(Item(translate_adversity(a, v.language)) for a in details.adversities)),),
    )


def _districts_section(v: _View) -> Section | None:
    if not v.s.districts:
        return None
    entries = []
    for district in v.s.districts:
        name = district_name(district, v.language)
        population = translate(district.population, v.language, "district_population")
        character = translate(district.character, v.language, "district_character")
        if district.character == "Moderate":
            # a wealth is told only when it is rich or poor
            entries.append(
                Item(
                    f"{name}: {population}"
                    if v.language is Language.EN
                    else f"{name}: población {population.lower()}"
                )
            )
        elif v.language is Language.EN:
            entries.append(Item(f"{name}: {population}, {character}"))
        else:
            entries.append(Item(f"{name}: población {population.lower()}, carácter {character}"))
    return Section(v.t("DISTRICTS"), (Items(tuple(entries)),))


def _establishments_section(v: _View) -> Section:
    s = v.s
    details = s.details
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

    def where(context: str, item: str) -> str:
        """The district in brackets when the map says where a shop, service or temple stands."""
        index = s.place_districts.get(GROUP_KEYS.get(context, ""), {}).get(item)
        if index is None:
            return ""
        return f" ({v.in_word} {district_name(s.districts[index], v.language)})"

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
                Item(_place_name(i, v.language, context) + where(context, i)) for i in items
            )
            lists.append(Items(found, v.t(title), "count"))
        elif title in ("Shops", "Services", "Worship Places"):
            lists.append(Items((), v.t(title), "count", empty=v.t("None")))
    return Section(v.t("STEP 3: ESTABLISHMENTS"), tuple(lists))


def _notable_places_section(v: _View) -> Section | None:
    s = v.s
    if not s.notable_places:
        return None
    places = []
    for place in s.notable_places:
        kind = _place_name(place.kind, v.language, place.group)
        site = ""
        if place.district is not None:
            site = f", {v.in_word} {district_name(s.districts[place.district], v.language)}"
        places.append(
            Item(
                f"{place.name.get(v.language)} ({kind}{site})",
                (place.trait.get(v.language), place.story.get(v.language)),
                plan=(v.t("Plan"), place.plan) if place.plan is not None else None,
            )
        )
    return Section(v.t("NOTABLE PLACES"), (Items(tuple(places)),))


def _modifiers_section(v: _View) -> Section | None:
    if not v.s.modifiers:
        return None
    return Section(
        v.t("MODIFIERS"),
        (
            Fields(
                tuple((v.t(key), f"{value:+d}") for key, value in v.s.modifiers.items()),
                "plain2",
            ),
        ),
    )


def _lore_section(v: _View, players: bool) -> Section | None:
    s = v.s
    if not s.lore:
        return None
    master = "" if players else master_for(s, v.language)
    return Section(v.t("NARRATIVE (LORE)"), (Lore(s.lore.get(v.language), master),))


def settlement_report(
    settlement: Settlement, language: Language = Language.EN, *, players: bool = False
) -> Report:
    """The content of the complete report: every field, every list and the narrative lore.

    It is built once and written by ``render_text`` (``settlement_full``), ``render_markdown``
    and ``render_html``. With ``players`` the truths for the game master are left out.
    """
    s = settlement
    v = _View(s, language)
    optional = (
        _military_section(v),
        _regional_section(v),
        _adversities_section(v),
        _districts_section(v),
        map_report_section(s, language),
        world_report_section(s, language),
    )
    sections: list[Section] = [_basic_section(v)]
    since = later_report_section(s, language)
    if since is not None:
        sections.append(since)
    sections += [_details_section(v), _community_section(v)]
    sections += [section for section in optional if section is not None]
    sections.append(_establishments_section(v))
    notable = _notable_places_section(v)
    if notable is not None:
        sections.append(notable)
    sections += people_report_sections(s, language, players=players)
    sections += faction_report_sections(s, language)
    for section in (
        ties_report_section(s, language, players=players),
        festivals_report_section(s, language),
        legends_report_section(s, language),
        prices_report_section(s, language),
        trade_report_section(s, language),
        food_report_section(s, language),
        laws_report_section(s, language),
        history_report_section(s, language),
        notices_report_section(s, language),
        around_report_section(s, language, players=players),
        travel_report_section(s, language),
        weather_report_section(s, language),
        faith_report_section(s, language),
        encounters_report_section(s, language, players=players),
        census_report_section(s, language, players=players),
        _modifiers_section(v),
        _lore_section(v, players),
    ):
        if section is not None:
            sections.append(section)

    return Report(
        heading=v.t("SETTLEMENT"),
        name=s.name,
        language=language,
        kind=s.settlement_type.value,
        seed=s.seed,
        location=v.e(s.location, "location"),
        size=v.e(s.size, "size"),
        sections=tuple(sections),
    )


def settlement_full(
    settlement: Settlement, language: Language = Language.EN, *, players: bool = False
) -> str:
    """The complete report as text: every field, every list and the narrative lore.

    With ``players`` the truths of the hooks are left out of the lore.
    """
    return render_text(settlement_report(settlement, language, players=players))
