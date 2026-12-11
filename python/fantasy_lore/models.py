"""Data model shared by the generators, exporters and formatters."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class SettlementType(Enum):
    """Supported settlement types"""

    TRADING_POST = "puestos_comerciales"
    VILLAGE = "pueblos"
    VILLA = "villas"
    CITY = "ciudades"
    CAPITAL = "capitales"
    FORTIFICATION = "fortificaciones"


@dataclass
class Characteristic:
    """Base class for settlement characteristics"""

    value: Any
    modifier: int = 0
    description: str = ""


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

    # Detailed characteristics
    characteristics: dict[str, Any] = field(default_factory=dict)
    modifiers: dict[str, int] = field(default_factory=dict)
    lore: str = ""
