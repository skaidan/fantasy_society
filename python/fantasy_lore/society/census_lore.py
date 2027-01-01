"""The census in words: the sentences of the lore and the section of the full report.

Nothing here draws dice. The census holds no secret, so the same text serves the game master
and the players.
"""

from collections import Counter
from functools import cache

from ..glance import glance_line
from ..i18n import Language, district_name
from ..models import Settlement
from ..report import Fields, Item, Items, Section
from . import roles as society_prof_more
from . import roles as society_roles
from . import work as society_work
from .lore import KINSHIP_WORD, STANDING_NAME

HEADING = {Language.EN: "CENSUS", Language.ES: "CENSO"}

# (lowest age, highest age or None, English band, Spanish band)
AGE_BANDS: tuple[tuple[int, int | None, str, str], ...] = (
    (0, 11, "children", "niños"),
    (12, 17, "young people", "jóvenes"),
    (18, 49, "adults", "adultos"),
    (50, 64, "older adults", "mayores"),
    (65, None, "elders", "ancianos"),
)


def _walk(value, found: set) -> None:
    if isinstance(value, society_roles.Prof):
        found.add(value)
    elif isinstance(value, dict):
        for v in value.values():
            _walk(v, found)
    elif isinstance(value, society_roles.Rule):
        _walk(value.professions, found)
    elif isinstance(value, (list, tuple)):
        for v in value:
            _walk(v, found)


@cache
def _generic() -> dict[str, tuple[str, str]]:
    """English name of an occupation (either gender) -> its masculine English and Spanish."""
    found: set = set()
    for module in (society_roles, society_prof_more, society_work):
        for value in vars(module).values():
            _walk(value, found)
    table: dict[str, tuple[str, str]] = {}
    for prof in sorted(found, key=lambda x: (x.en_m, x.es_m)):
        table.setdefault(prof.en_m, (prof.en_m, prof.es_m))
        table.setdefault(prof.en_f, (prof.en_m, prof.es_m))
    return table


def occupation_counts(s: Settlement) -> list[tuple[str, str, int]]:
    """(English, Spanish, people) for each occupation, the most common first; masculine forms."""
    counts: Counter[str] = Counter()
    spanish: dict[str, str] = {}
    for h in s.society.census:
        for m in h.members:
            if not m.occupation.en:
                continue
            en, es = _generic().get(m.occupation.en, (m.occupation.en, m.occupation.es))
            counts[en] += 1
            spanish.setdefault(en, es)
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return [(en, spanish[en], n) for en, n in ranked]


def age_counts(s: Settlement) -> list[int]:
    counts = [0] * len(AGE_BANDS)
    for h in s.society.census:
        for m in h.members:
            for i, (low, high, _, _) in enumerate(AGE_BANDS):
                if m.age >= low and (high is None or m.age <= high):
                    counts[i] += 1
    return counts


def census_section(s: Settlement, language: Language) -> str:
    """Heading and two sentences with the totals for the lore; empty without a census."""
    if not s.society.census:
        return ""
    people = sum(len(h.members) for h in s.society.census)
    homes = len(s.society.census)
    kids = age_counts(s)[0]
    working = [o for o in occupation_counts(s) if o[0] != society_work.RETIRED.en_m]
    if language is Language.EN:
        first = f"The census counts {people} people in {homes} households"
        first += f", {kids} of them under twelve." if kids > 1 else "."
        parts = [first]
        if working:
            en, _, n = working[0]
            parts.append(f"The most common occupation is {en}, with {n}.")
    else:
        first = f"El censo cuenta {people} personas repartidas en {homes} hogares"
        first += f", y {kids} no han cumplido doce años." if kids > 1 else "."
        parts = [first]
        if working:
            _, es, n = working[0]
            parts.append(f"El oficio más común es el de {es}, con {n} personas.")
    return f"{HEADING[language]}:\n" + " ".join(parts)


def census_report_section(
    s: Settlement, language: Language, *, players: bool = False
) -> Section | None:
    """The census for the full report: totals, then the households with each person and their
    look, voice and habit."""
    if not s.society.census:
        return None
    en = language is Language.EN
    houses = s.society.census
    people = sum(len(h.members) for h in houses)
    blocks: list[Fields | Items] = [
        Fields(
            (
                ("People" if en else "Personas", str(people)),
                ("Households" if en else "Hogares", str(len(houses))),
            ),
            "inline",
        )
    ]
    ages = [
        f"{band[2] if en else band[3]} {band[0]}{'+' if band[1] is None else f'-{band[1]}'}: {n}"
        for band, n in zip(AGE_BANDS, age_counts(s), strict=True)
    ]
    blocks.append(Items(tuple(map(Item, ages)), "By age" if en else "Por edad", "colon", "wrapped"))
    jobs = [f"{o[0] if en else o[1]} {o[2]}" for o in occupation_counts(s)]
    blocks.append(
        Items(tuple(map(Item, jobs)), "By occupation" if en else "Por oficio", "colon", "wrapped")
    )
    if s.districts:
        by_district: Counter[int | None] = Counter()
        for h in houses:
            by_district[h.district] += len(h.members)
        places = [
            f"{district_name(d, language)} {by_district[i]}"
            for i, d in enumerate(s.districts)
            if by_district[i]
        ]
        blocks.append(
            Items(
                tuple(map(Item, places)),
                "By district" if en else "Por distrito",
                "colon",
                "wrapped",
            )
        )
    word = KINSHIP_WORD[language]
    households = []
    for h in houses:
        where = (
            f" - {district_name(s.districts[h.district], language)}"
            if h.district is not None
            else ""
        )
        members = []
        for m in h.members:
            kin = word[m.kinship][1 if m.gender == "f" else 0]
            work = m.occupation.get(language)
            line = f"{m.name}, {m.age}: {kin}" + (f", {work}" if work else "")
            members.append(Item(line, glance_line(m.glance, language, players=players)))
        households.append(
            Item(
                f"{h.surname} ({STANDING_NAME[language][h.standing]}){where}",
                members=tuple(members),
            )
        )
    blocks.append(
        Items(tuple(households), "HOUSEHOLDS" if en else "HOGARES", "bare", detail_indent=8)
    )
    return Section(HEADING[language], tuple(blocks))
