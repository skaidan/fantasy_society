"""What each content version added, in a few words, in English and Spanish.

The web page lists the versions with these labels. A test checks that this table has exactly
one entry for each version from 1 to ``CONTENT_VERSION``, so whoever raises the version has to
add its label here (the long account is in ``docs/python-lore.md``, "The content version").
"""

from __future__ import annotations

LABELS: dict[int, tuple[str, str]] = {
    1: ("the lore of the first release", "el relato de la primera versión"),
    2: ("more traits, wants and secrets", "más rasgos, deseos y secretos"),
    3: ("even more traits, wants and secrets", "aún más rasgos, deseos y secretos"),
    4: ("many more rumours", "muchos más rumores"),
    5: ("more reasons for relations", "más motivos para las relaciones"),
    6: ("more faction goals and methods", "más objetivos y métodos de facciones"),
    7: ("more reasons to live alone", "más motivos para vivir a solas"),
    8: ("more traits and stories for places", "más rasgos e historias de los lugares"),
    9: ("varied openings per settlement", "arranques distintos en cada asentamiento"),
    10: ("more factions and more kinds", "más facciones y más tipos"),
    11: ("more professions and wordings of the tables", "más oficios y más frases de las tablas"),
    12: ("more sentences for districts and world", "más frases de distritos y del mundo"),
    13: ("more wordings for ties between towns", "más formas de decir los lazos entre pueblos"),
    14: ("many more given names and surnames", "muchos más nombres y apellidos"),
    15: ("Spanish agrees with faction names", "el español concuerda con los nombres de facciones"),
    16: ("agreement in faction paragraphs", "concordancia en los párrafos de facciones"),
    17: ("rumours about the newer factions", "rumores de las facciones nuevas"),
    18: ("festivals and customs", "fiestas y costumbres"),
    19: ("local legends", "leyendas locales"),
    20: ("prices and market days", "precios y días de mercado"),
    21: ("trade goods", "mercancías y comercio"),
    22: ("eating and drinking", "comer y beber"),
}
