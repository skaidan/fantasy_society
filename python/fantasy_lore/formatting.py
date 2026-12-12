"""Pure text formatting for settlements: functions return strings and never print."""

from typing import Any

from .models import (
    CapitalDetails,
    CityDetails,
    FortificationDetails,
    Settlement,
    VillageDetails,
)

WIDTH = 90


def _field(label: str, value: Any, indent: int = 2, pad: int = 21) -> str:
    return f"{' ' * indent}{label + ':':<{pad}}{value}"


def _section(title: str) -> list[str]:
    return ["", title, "-" * WIDTH]


def _bullets(title: str, items: list[Any]) -> list[str]:
    lines = [f"  {title} ({len(items)}):"]
    lines.extend(f"    - {item}" for item in items)
    return lines


def settlement_line(settlement: Settlement) -> str:
    """One line: name, location and size (used for batch listings)."""
    return f"{settlement.name:30s} | {settlement.location:30s} | Size: {settlement.size}"


def settlement_summary(settlement: Settlement) -> str:
    """A short block with the identifying fields and counts of places."""
    lines = [
        f"{settlement.name} ({settlement.settlement_type.name}, seed {settlement.seed})",
        _field("Location", settlement.location),
        _field("Size", settlement.size),
        _field("Age", settlement.age),
        _field("Specialty", settlement.specialty),
        _field(
            "Places",
            f"{len(settlement.shops)} shops, {len(settlement.services)} services, "
            f"{len(settlement.worship_places)} worship",
        ),
    ]
    return "\n".join(lines)


def settlement_full(settlement: Settlement) -> str:
    """The complete report: every field, every list and the narrative lore."""
    s = settlement
    lines = [
        "=" * WIDTH,
        f"SETTLEMENT: {s.name}".center(WIDTH).rstrip(),
        "=" * WIDTH,
    ]

    lines += _section("BASIC INFORMATION")
    lines += [
        _field("Type", s.settlement_type.name),
        _field("Seed", s.seed),
        _field("Location", s.location),
        _field("Size", s.size),
        _field("Age", s.age),
    ]

    lines += _section("STEP 1: BASIC DETAILS")
    lines += [_field("Specialty", s.specialty), _field("Visitor Flow", s.visitor_flow)]
    if s.condition:
        lines.append(_field("Condition", s.condition))
    details = s.details
    if isinstance(details, FortificationDetails) and details.fortification_type:
        lines.append(_field("Fortification Type", details.fortification_type))

    lines += _section("STEP 2: COMMUNITY CHARACTERISTICS")
    for label, value in (
        ("Demographics", s.demographics),
        ("Population", s.population_density),
        ("Leadership", s.leadership),
        ("Law Enforcement", s.law_enforcement),
    ):
        if value:
            lines.append(_field(label, value))
    lines += [
        _field("Attitude", s.attitude),
        _field("Crime Rate", s.crime_rate),
        _field("Wealth", s.wealth),
    ]

    if isinstance(details, FortificationDetails) and details.garrison_size:
        lines += _section("MILITARY INFORMATION")
        lines.append(_field("Garrison Size", details.garrison_size))
        military: tuple[tuple[str, Any], ...] = (
            ("Soldiers", details.garrison_soldiers),
            ("Purpose", details.purpose),
            ("Morale", details.morale),
        )
        for label, value in military:
            if value:
                lines.append(_field(label, value))

    if isinstance(details, CapitalDetails) and details.regions_influenced:
        lines += _section("REGIONAL INFLUENCE")
        lines.append(_field("Regions Governed", details.regions_influenced))

    if isinstance(details, VillageDetails) and details.adversities:
        lines += _section("ADVERSITIES")
        lines.extend(f"    - {a}" for a in details.adversities)

    if isinstance(details, CityDetails) and details.districts:
        lines += _section("DISTRICTS")
        for district in details.districts:
            lines.append(f"    - {district.name}: {district.population}, {district.character}")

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

    lines += _section("STEP 3: ESTABLISHMENTS")
    for title, items in (
        ("Shops", s.shops),
        ("Services", s.services),
        ("Worship Places", s.worship_places),
        ("Landmarks", landmarks),
        ("Government Buildings", government_buildings),
        ("Military Features", military_features),
        ("Support Features", support_features),
    ):
        if items:
            lines += _bullets(title, items)
            lines.append("")
        elif title in ("Shops", "Services", "Worship Places"):
            lines += [f"  {title}: None", ""]
    if lines[-1] == "":
        lines.pop()

    if s.modifiers:
        lines += _section("MODIFIERS")
        lines.extend(f"  {key}: {value:+d}" for key, value in s.modifiers.items())

    if s.lore:
        lines += _section("NARRATIVE (LORE)")
        lines.append(s.lore)

    lines += ["", "=" * WIDTH]
    return "\n".join(lines)
