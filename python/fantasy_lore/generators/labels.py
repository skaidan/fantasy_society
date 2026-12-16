"""The labels of the settlement lore, in both languages, in one table.

Headers and block titles are shown in capitals; the community and establishment items keep the
case they have here.
"""

from ..i18n import Language

# key -> (English, Spanish)
LABELS: dict[str, tuple[str, str]] = {
    # header fields (in capitals)
    "location": ("Location", "Ubicación"),
    "age": ("Age", "Antigüedad"),
    "government": ("Government", "Gobierno"),
    "size": ("Size", "Tamaño"),
    "specialty": ("Specialty", "Especialidad"),
    "regional_influence": ("Regional Influence", "Influencia regional"),
    # block titles (in capitals)
    "community": ("Community", "Comunidad"),
    "population_governance": ("Population & Governance", "Población y gobierno"),
    "establishments": ("Establishments", "Establecimientos"),
    "commerce": ("Commerce & Services", "Comercio y servicios"),
    "landmarks": ("Major Landmarks", "Lugares emblemáticos"),
    "government_buildings": ("Government Buildings", "Edificios gubernamentales"),
    # community items
    "visitor_flow": ("Visitor Flow", "Afluencia de visitantes"),
    "demographics": ("Demographics", "Demografía"),
    "population_density": ("Population Density", "Densidad de población"),
    "leadership": ("Leadership", "Liderazgo"),
    "law_enforcement": ("Law Enforcement", "Fuerzas del orden"),
    "crime_rate": ("Crime Rate", "Delincuencia"),
    "wealth": ("Wealth", "Riqueza"),
    "population_wealth": ("Population Wealth", "Riqueza de la población"),
    "attitude": ("Attitude", "Actitud"),
    "community_attitude": ("Community Attitude", "Actitud de la comunidad"),
    # establishment items
    "shops": ("Shops", "Tiendas"),
    "shops_traders": ("Shops & Traders", "Tiendas y comerciantes"),
    "services": ("Services", "Servicios"),
    "worship": ("Worship", "Lugares de culto"),
    "worship_sites": ("Worship Sites", "Lugares de culto"),
}


def label(key: str, language: Language) -> str:
    """The label ``key`` in ``language``."""
    en, es = LABELS[key]
    return en if language is Language.EN else es
