"""Pure text formatting for settlements: functions return strings and never print."""

from typing import Any

from .models import Settlement

WIDTH = 90


def _extra(settlement: Settlement, name: str) -> Any:
    """Type-specific attribute set by a generator, or None when the type lacks it."""
    return getattr(settlement, name, None)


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
    if _extra(s, "fortification_type"):
        lines.append(_field("Fortification Type", _extra(s, "fortification_type")))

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

    if _extra(s, "garrison_size"):
        lines += _section("MILITARY INFORMATION")
        lines.append(_field("Garrison Size", _extra(s, "garrison_size")))
        for label, attr in (
            ("Soldiers", "garrison_soldiers"),
            ("Purpose", "purpose"),
            ("Morale", "morale"),
        ):
            if _extra(s, attr):
                lines.append(_field(label, _extra(s, attr)))

    if _extra(s, "regions_influenced"):
        lines += _section("REGIONAL INFLUENCE")
        lines.append(_field("Regions Governed", _extra(s, "regions_influenced")))

    if _extra(s, "adversities"):
        lines += _section("ADVERSITIES")
        lines.extend(f"    - {a}" for a in _extra(s, "adversities"))

    if _extra(s, "districts"):
        lines += _section("DISTRICTS")
        for district in _extra(s, "districts"):
            lines.append(
                f"    - {district.get('name', 'Unknown')}: "
                f"{district.get('population', '?')}, {district.get('character', '?')}"
            )

    lines += _section("STEP 3: ESTABLISHMENTS")
    for title, items in (
        ("Shops", s.shops),
        ("Services", s.services),
        ("Worship Places", s.worship_places),
        ("Landmarks", _extra(s, "landmarks")),
        ("Government Buildings", _extra(s, "government_buildings")),
        ("Military Features", _extra(s, "military_features")),
        ("Support Features", _extra(s, "support_features")),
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
