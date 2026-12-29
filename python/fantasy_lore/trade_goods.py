"""The goods of trade (content version 21): Azgaar's default catalogue in English and Spanish.

The names on the left are the ones of the catalogue of the Fantasy Map Generator
(``src/data/goods.ts``); a world profile carries them as they are. The Spanish name is the noun a
trader would say, with its gender and number for the words that have to agree with it. A good that
is not here (one the author of a map made up) keeps its own name in both languages.

``family`` says which lines can describe the good (``trade_texts.MAKE``). The last rows are not in
Azgaar's catalogue: they are what a settlement with no economy of a map can still sell.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GoodName:
    en: str
    es: str
    gender: str  # "m", "f" or "" when not known (a good of the author of the map)
    plural: bool  # in English
    plural_es: bool  # in Spanish: "jewelry" is one thing, "joyas" are many
    family: str


_ROWS = """
Wood|madera|f|wood
Stone|piedra|f|stone
Marble|mármol|m|stone
Iron|hierro|m|metal
Copper|cobre|m|metal
Tin|estaño|m|metal
Silver|plata|f|metal
Gold|oro|m|metal
Grain|grano|m|food
Cattle|ganado|m|livestock
Fish|pescado|m|sea
Game|caza|f|hunt
Wine|vino|m|cellar
Olives|aceitunas|fp|food
Honey|miel|f|food
Salt|sal|f|stone
Dates*|dátiles|mp|food
Horses*|caballos|mp|livestock
Ivory|marfil|m|luxury
Camels*|camellos|mp|livestock
Hemp|cáñamo|m|cloth
Pearls*|perlas|fp|luxury
Gemstones*|piedras preciosas|fp|luxury
Dyes*|tintes|mp|luxury
Incense|incienso|m|luxury
Silk|seda|f|cloth
Spices*|especias|fp|luxury
Amber|ámbar|m|luxury
Furs*|pieles|fp|hunt
Wool|lana|f|cloth
Slaves*|esclavos|mp|captive
Tar|brea|f|other
Saltpeter|salitre|m|stone
Coal|carbón|m|stone
Oil|aceite|m|cellar
Mahogany|caoba|f|wood
Blubber|grasa de ballena|f|sea
Sugar|azúcar|m|food
Tea|té|m|luxury
Tobacco|tabaco|m|luxury
Clay|arcilla|f|stone
White sand|arena blanca|f|stone
Leather|cuero|m|cloth
Cloth|paño|m|cloth
Garments*|ropa|f|cloth
Ceramics*|cerámica|f|craft
Glass|vidrio|m|craft
Ropes*|cuerdas|fp|craft
Paper|papel|m|learning
Ink|tinta|f|learning
Books*|libros|mp|learning
Sails*|velas de barco|fp|craft
Boats*|barcas|fp|craft
Boots*|botas|fp|cloth
Tack|arreos|mp|craft
Barrels*|toneles|mp|craft
Bronze|bronce|m|metal
Tools*|herramientas|fp|craft
Arms*|armas|fp|craft
Gunpowder|pólvora|f|craft
Artillery|artillería|f|craft
Coins*|moneda acuñada|f|metal
Jewelry|joyas|fp|luxury
Preserved food|conservas|fp|food
Vinegar|vinagre|m|cellar
Cheese|queso|m|food
Beer|cerveza|f|cellar
Liquor|aguardiente|m|cellar
Candles*|velas|fp|luxury
Soap|jabón|m|luxury
Perfume|perfume|m|luxury
Vegetables*|hortalizas|fp|food
Fruit|fruta|f|food
Herbs*|hierbas medicinales|fp|food
Charcoal|carbón vegetal|m|wood
Ore|mineral|m|metal
Paintings*|cuadros|mp|craft
Relics*|reliquias|fp|craft
"""

# a plural English name has a "*" after it, a plural Spanish one a "p" after its gender
GOODS: dict[str, GoodName] = {}
for _line in _ROWS.strip().splitlines():
    _en, _es, _gender, _family = _line.split("|")
    _key = _en.rstrip("*")
    GOODS[_key] = GoodName(
        _key.lower(), _es, _gender[0], _en.endswith("*"), _gender.endswith("p"), _family
    )

# The family of a good the catalogue does not have, by its Azgaar tags (first that holds)
TAG_FAMILY = (
    ("aquatic", "sea"), ("food", "food"), ("metal", "metal"), ("ore", "metal"),
    ("mineral", "stone"), ("construction", "wood"), ("fuel", "wood"), ("clothing", "cloth"),
    ("mounted", "livestock"), ("luxury", "luxury"), ("educational", "learning"),
    ("storage", "craft"), ("naval", "craft"), ("machinery", "craft"),
)  # fmt: skip


def good_name(key: str, tags: tuple[str, ...] = ()) -> GoodName:
    """The names and family of a good: the catalogue's, or its own name when it is not there."""
    found = GOODS.get(key)
    if found is not None:
        return found
    family = next((family for tag, family in TAG_FAMILY if tag in tags), "other")
    return GoodName(key, key, "", False, False, family)
