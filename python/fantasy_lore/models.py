"""Data model shared by the generators, exporters and formatters."""

from dataclasses import dataclass, field
from enum import Enum


class SettlementType(Enum):
    """Supported settlement types"""

    TRADING_POST = "puestos_comerciales"
    VILLAGE = "pueblos"
    VILLA = "villas"
    CITY = "ciudades"
    CAPITAL = "capitales"
    FORTIFICATION = "fortificaciones"


@dataclass
class District:
    """A city district."""

    name: str
    population: str
    character: str


@dataclass
class VillageDetails:
    """Adversities suffered by a village."""

    adversities: list[str] = field(default_factory=list)
    adversities_count: int = 0


@dataclass
class CityDetails:
    """Districts and landmarks of a city."""

    districts: list[District] = field(default_factory=list)
    landmarks: list[str] = field(default_factory=list)


@dataclass
class CapitalDetails:
    """Regional reach, government buildings and landmarks of a capital."""

    regions_influenced: int = 0
    government_buildings: list[str] = field(default_factory=list)
    landmarks: list[str] = field(default_factory=list)


@dataclass
class FortificationDetails:
    """Military data of a fortification."""

    fortification_type: str = ""
    garrison_size: str = ""
    garrison_soldiers: int = 0
    purpose: str = ""
    morale: str = ""
    military_features: list[str] = field(default_factory=list)
    support_features: list[str] = field(default_factory=list)


Details = VillageDetails | CityDetails | CapitalDetails | FortificationDetails


@dataclass
class Settlement:
    """Complete settlement data"""

    settlement_type: SettlementType
    name: str = "Unnamed Settlement"
    seed: int | None = None

    # Basic information
    location: str = ""
    age: str = ""
    specialty: str = ""
    visitor_flow: str = ""
    condition: str = ""
    size: str = ""

    # Community
    demographics: str = ""
    attitude: str = ""
    population_density: str = ""
    leadership: str = ""
    law_enforcement: str = ""
    crime_rate: str = ""
    wealth: str = ""

    # Places of interest
    shops: list[str] = field(default_factory=list)
    services: list[str] = field(default_factory=list)
    worship_places: list[str] = field(default_factory=list)

    # Generation scratch state (dice modifiers); displayed in the full report
    modifiers: dict[str, int] = field(default_factory=dict)

    # Type-specific section (None for trading posts and villas)
    details: Details | None = None
    lore: str = ""
