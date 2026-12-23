"""More named people for the larger settlements (content version 10).

With many more factions a settlement needs more people who can lead one. From version 10 a
settlement has, besides the holders of the offices and the keepers of its notable places, a few
well-known residents with no office: each is an informal leader (somebody people listen to), with
a calling that tells what kind of faction they can lead (``society_factions_10``). They are drawn
at the end of the list of key characters, so everything before them is built as it was.
"""

import random

from .models import SettlementType
from .society_roles import Prof, p, p2

T = SettlementType


class Notable:
    """A well-known resident: the profession, the standings of the family, the ages, the pool of
    texts (a tag of ``society_roles``) and the calling."""

    def __init__(
        self,
        prof: Prof,
        standings: tuple[str, ...],
        ages: tuple[int, int],
        tags: tuple[str, ...],
        calling: str,
    ):
        self.prof, self.standings, self.ages, self.tags, self.calling = (
            prof,
            standings,
            ages,
            tags,
            calling,
        )


NOTABLES: tuple[Notable, ...] = (
    Notable(p("master craftsman", "maestro artesano", "maestra artesana"), ("craft",), (36, 66), (), "craft"),
    Notable(p("wealthy merchant", "rico mercader", "rica mercader"), ("merchant",), (34, 66), ("trader",), "trade"),
    Notable(p("moneychanger", "cambista"), ("merchant", "craft"), (34, 66), ("trader",), "money"),
    Notable(p("old campaigner", "viejo veterano", "vieja veterana"), ("common", "craft"), (42, 68), ("soldier",), "soldier"),
    Notable(p("sellsword captain", "capitán de mercenarios", "capitana de mercenarios"), ("common", "poor"), (32, 56), ("soldier",), "soldier"),
    Notable(p2("younger son of a great house", "younger daughter of a great house", "hijo menor de una gran casa", "hija menor de una gran casa"), ("noble",), (24, 50), (), "noble"),
    Notable(p("scion of an old house", "vástago de una casa antigua", "vástaga de una casa antigua"), ("noble",), (30, 62), (), "noble"),
    Notable(p("street preacher", "predicador callejero", "predicadora callejera"), ("poor", "common"), (30, 64), ("priest",), "faith"),
    Notable(p("disgraced priest", "sacerdote caído en desgracia", "sacerdotisa caída en desgracia"), ("poor", "common"), (40, 68), ("priest",), "faith"),
    Notable(p("physician", "médico", "médica"), ("craft", "merchant"), (34, 66), ("healer",), "healer"),
    Notable(p("herbalist", "herbolario", "herbolaria"), ("common", "craft"), (38, 70), ("healer",), "healer"),
    Notable(p("public scribe", "escribano público", "escribana pública"), ("common", "craft"), (28, 62), (), "scholar"),
    Notable(p("scholar without a chair", "estudioso sin cátedra", "estudiosa sin cátedra"), ("common", "poor"), (30, 66), (), "scholar"),
    Notable(p("advocate", "abogado", "abogada"), ("merchant", "craft"), (32, 64), (), "law"),
    Notable(p("carter", "carretero", "carretera"), ("common", "poor"), (30, 62), (), "road"),
    Notable(p("fixer", "intermediario", "intermediaria"), ("poor", "common"), (28, 58), (), "fixer"),
    Notable(p("minstrel", "juglar", "juglaresa"), ("common", "poor"), (24, 58), (), "art"),
    Notable(p("painter", "pintor", "pintora"), ("craft", "common"), (28, 64), (), "art"),
    Notable(p("trapper", "trampero", "trampera"), ("common", "poor"), (30, 64), (), "hunt"),
    Notable(p("old huntsman", "viejo cazador", "vieja cazadora"), ("common", "poor"), (44, 70), (), "hunt"),
    Notable(p("old beggar", "viejo mendigo", "vieja mendiga"), ("poor",), (46, 74), (), "beg"),
    Notable(p("foreign trader", "comerciante extranjero", "comerciante extranjera"), ("merchant", "craft"), (30, 62), ("trader",), "foreign"),
    Notable(p("head of an old family", "cabeza de una familia antigua", "cabeza de una familia antigua"), ("merchant", "craft", "noble"), (46, 72), (), "elder"),
)  # fmt: skip

# What the people of each type may be: how many extra people it has (the least and the most)
EXTRAS: dict[SettlementType, tuple[int, int]] = {
    T.VILLAGE: (0, 2),
    T.TRADING_POST: (1, 3),
    T.FORTIFICATION: (1, 3),
    T.VILLA: (2, 4),
    T.CITY: (5, 8),
    T.CAPITAL: (9, 13),
}

# The calling of a person, by the English word of their profession (either gender)
CALLING = {n.prof.en_m: n.calling for n in NOTABLES} | {n.prof.en_f: n.calling for n in NOTABLES}


def pick_notables(settlement_type: SettlementType, rng: random.Random) -> list[Notable]:
    """The well-known residents of a settlement: never the same calling twice in a row."""
    low, high = EXTRAS[settlement_type]
    count = rng.randint(low, high)
    pool = list(NOTABLES)
    chosen: list[Notable] = []
    while len(chosen) < count:
        if not pool:
            pool = list(NOTABLES)
        n = pool.pop(rng.randrange(len(pool)))
        chosen.append(n)
    return chosen
