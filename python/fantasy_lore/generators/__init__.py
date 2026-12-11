"""Settlement generators, one per settlement type."""

from ..models import SettlementType
from .base import SettlementGenerator
from .capital import CapitalGenerator
from .city import CityGenerator
from .fortification import FortificationGenerator
from .trading_post import TradingPostGenerator
from .villa import VillaGenerator
from .village import VillageGenerator

GENERATORS: dict[SettlementType, type[SettlementGenerator]] = {
    SettlementType.TRADING_POST: TradingPostGenerator,
    SettlementType.VILLAGE: VillageGenerator,
    SettlementType.VILLA: VillaGenerator,
    SettlementType.CITY: CityGenerator,
    SettlementType.CAPITAL: CapitalGenerator,
    SettlementType.FORTIFICATION: FortificationGenerator,
}

__all__ = [
    "GENERATORS",
    "CapitalGenerator",
    "CityGenerator",
    "FortificationGenerator",
    "SettlementGenerator",
    "TradingPostGenerator",
    "VillaGenerator",
    "VillageGenerator",
]
