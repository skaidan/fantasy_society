"""Families: who lives with a key character, their ages and the district they live in.

Everything here draws from the ``random.Random`` it is given (the stream of the society), never
from the dice. Ages follow kinship: a parent is at least 16 years older than a child, spouses
are within a few years of each other, siblings within a dozen.
"""

import random
from dataclasses import dataclass

from . import district_lore
from .content import added, current, visible
from .i18n import LocalizedText
from .map_rules import noble_denied
from .models import District, FamilyMember, Settlement
from .society_names import (
    FEMININE,
    FEMININE_14,
    MASCULINE,
    MASCULINE_14,
    SURNAMES,
    SURNAMES_14,
    pool_for,
)

MAX_MEMBERS = 6
MIN_PARENT_GAP = 16
MAX_AGE = 92

STANDING_RANK = {"poor": 0, "common": 1, "craft": 2, "merchant": 3, "noble": 4}

# Rank of the highest standing that a wealth tier supports (0 destitute ... 4 rich)
WEALTH_TIER = {
    "No resources": 0, "Impoverished": 0, "Poor": 1, "Average": 2, "Fair": 2, "Prosperous": 3,
    "Good": 3, "Wealthy": 4, "Very Wealthy": 4, "Rich": 4, "Excellent": 4,
    "Extremely Wealthy": 4, "Fabulously Rich": 4,
}  # fmt: skip


def standing_cap(wealth_label: str) -> int:
    """The highest standing rank compatible with the wealth: no nobles where it is poor."""
    tier = WEALTH_TIER.get(wealth_label, 2)
    return 1 if tier == 0 else 3 if tier == 1 else 4


def settlement_cap(s: Settlement) -> int:
    """The highest standing rank of the settlement: its wealth allows it and, with a map, the
    map has noble estates for a noble family to live in."""
    cap = standing_cap(s.wealth.label)
    return min(cap, STANDING_RANK["merchant"]) if noble_denied(s) else cap


def allowed_standings(preferred: tuple[str, ...], cap: int) -> list[str]:
    """The preferred standings that the wealth allows; the best one that it allows if none."""
    allowed = [s for s in preferred if STANDING_RANK[s] <= cap]
    if allowed:
        return allowed
    return [max((s for s in STANDING_RANK if STANDING_RANK[s] <= cap), key=STANDING_RANK.get)]  # type: ignore[arg-type]


# -- names -------------------------------------------------------------------


class NamePool:
    """Given names and surnames that do not repeat while some remain."""

    def __init__(self, rng: random.Random):
        self.rng = rng
        self.used: dict[str, set[str]] = {"f": set(), "m": set(), "s": set()}
        self.full: set[str] = set()

    def _pick(self, kind: str, pool: tuple[str, ...], more: tuple[str, ...]) -> str:
        # ``pool`` is the names of version 1 and ``more`` those of version 14, which a settlement
        # of an earlier version does not see (``society_names.pool_for``)
        source = visible(pool_for(pool, more, current()))
        fresh = [n for n in source if n not in self.used[kind]]
        if not fresh:
            self.used[kind].clear()
            fresh = list(source)
        name = self.rng.choice(fresh)
        self.used[kind].add(name)
        return name

    def given(self, gender: str) -> str:
        if gender == "f":
            return self._pick(gender, FEMININE, FEMININE_14)
        return self._pick(gender, MASCULINE, MASCULINE_14)

    def surname(self) -> str:
        return self._pick("s", SURNAMES, SURNAMES_14)


def slug(text: str) -> str:
    return text.lower().replace(" ", "-")


# -- composition -------------------------------------------------------------

ALONE_REASONS: list[tuple[int, str, LocalizedText]] = [
    (34, "any", LocalizedText("has lived alone since a spouse died", "vive {solo|sola} desde que enviudó")),
    (22, "any", LocalizedText("has never married and lives alone", "nunca se casó y vive {solo|sola}")),
    (46, "any", LocalizedText("lives alone since the children grew up and left", "vive {solo|sola} desde que los hijos se hicieron mayores y se marcharon")),
    (22, "any", LocalizedText("came here alone and has no family in the settlement", "llegó {solo|sola} y no tiene aquí a nadie de su sangre")),
    (22, "any", LocalizedText("lives alone, and the work takes all {his|her} time", "vive {solo|sola}, y el trabajo le ocupa todo el tiempo")),
    (24, "worship", LocalizedText("lives alone by choice, as {his|her} vocation asks", "vive {solo|sola} por decisión propia, como pide su vocación")),
]  # fmt: skip

# Content version 7: more reasons, so that a head who lives alone is not explained the same way in
# every settlement. A reason that speaks of a spouse or children asks for an age of 34 or more.
ALONE_REASONS += [
    added(7, reason)
    for reason in [
        (18, "any", LocalizedText("moved out of a crowded house as soon as {he|she} could", "se fue de una casa abarrotada en cuanto pudo")),
        (20, "any", LocalizedText("lives alone because {he|she} snores like a bellows and knows it", "vive {solo|sola} porque ronca como un fuelle y lo sabe")),
        (30, "any", LocalizedText("nursed {his|her} parents to the end and has kept their house since", "cuidó de sus padres hasta el final y desde entonces conserva su casa")),
        (36, "any", LocalizedText("lost a spouse to a fever and has never wished to marry again", "perdió a su cónyuge por unas fiebres y no ha querido volver a casarse")),
        (22, "any", LocalizedText("was promised to someone who left, and has looked for nobody since", "estuvo {prometido|prometida} con alguien que se marchó, y desde entonces no ha buscado a nadie")),
        (20, "any", LocalizedText("likes the quiet and says so to anyone who offers company", "aprecia el silencio y se lo dice a quien le ofrece compañía")),
        (25, "any", LocalizedText("keeps so many animals that nobody else could bear the house", "tiene tantos animales que nadie más soportaría vivir en esa casa")),
        (30, "any", LocalizedText("is all that is left of a household the fever took", "es {el único|la única} que queda de una casa que se llevaron las fiebres")),
        (50, "any", LocalizedText("sends what {he|she} earns to children who settled far away", "manda lo que gana a unos hijos que se establecieron lejos")),
        (22, "any", LocalizedText("lost {his|her} home to a fire and lodges alone in a single room", "perdió su casa en un incendio y vive {solo|sola} en un único cuarto")),
        (22, "any", LocalizedText("quarrelled with the whole household and left with one bundle", "se peleó con toda la casa y se marchó con un solo hatillo")),
        (25, "any", LocalizedText("is away so often that the house stands shut half the year", "pasa tanto tiempo fuera que la casa está cerrada medio año")),
        (60, "any", LocalizedText("has outlived everyone {he|she} ever shared a roof with", "ha sobrevivido a todas las personas con las que compartió techo")),
        (30, "any", LocalizedText("left a marriage that nobody here talks about", "dejó atrás un matrimonio del que aquí nadie habla")),
        (18, "any", LocalizedText("is saving to bring someone here and lives alone until then", "ahorra para traer aquí a alguien y vive {solo|sola} mientras tanto")),
        (22, "any", LocalizedText("cannot abide another person's habits and has stopped trying", "no soporta las costumbres ajenas y ha dejado de intentarlo")),
        (26, "any", LocalizedText("came back after years away to find nobody left at home", "volvió tras años fuera y ya no quedaba nadie en casa")),
        (40, "any", LocalizedText("lives alone since a partner of many years walked out one spring", "vive {solo|sola} desde que una pareja de muchos años se marchó una primavera")),
        (35, "any", LocalizedText("sent the household away when trouble came and never called it back", "despidió a los suyos cuando llegaron los problemas y nunca los hizo volver")),
        (18, "any", LocalizedText("is the last of {his|her} line here and keeps the old house open", "es {el último|la última} de su linaje aquí y mantiene abierta la vieja casa")),
        (45, "any", LocalizedText("never had children, and the house has grown quiet around {him|her}", "no tuvo hijos, y la casa se ha quedado en silencio a su alrededor")),
        (24, "worship", LocalizedText("keeps a vow of solitude and opens the door only to those in need", "guarda un voto de soledad y solo abre la puerta a quien lo necesita")),
        (30, "worship", LocalizedText("sleeps alone in a bare room near the place of prayer", "duerme {solo|sola} en un cuarto desnudo junto al lugar de oración")),
        (22, "worship", LocalizedText("lives alone to keep a watch of prayer through the night", "vive {solo|sola} para velar en oración toda la noche")),
    ]
]  # fmt: skip


def alone_reason(age: int, worship: bool, rng: random.Random) -> LocalizedText:
    """A reason for living alone that reads naturally at this age (gender marks unresolved)."""
    options = [
        r
        for min_age, kind, r in visible(ALONE_REASONS)
        if age >= min_age and kind in ("any", "worship" if worship else "any")
    ]
    return rng.choice(options)


@dataclass
class Draft:
    """A family being built: its head and the other listed members."""

    head_gender: str
    head_age: int
    members: list[FamilyMember]
    alone: bool


def _opposite_or_any(gender: str, rng: random.Random) -> str:
    other = "m" if gender == "f" else "f"
    return other if rng.random() < 0.88 else gender


MAX_MOTHER_AGE = 45  # the oldest a mother is when a child is born


def _child_ages(count: int, floor: int, ceiling: int, rng: random.Random) -> list[int]:
    ceiling = max(ceiling, 0)
    floor = min(max(floor, 0), ceiling)
    return sorted((rng.randint(floor, ceiling) for _ in range(count)), reverse=True)


_CHILD_SHAPES = {"couple_kids", "single_parent", "three_generations", "adult_child", "grandchild"}


def _shape_options(
    age: int, max_size: int, together: bool, children: bool, heir: bool
) -> list[tuple[int, str]]:
    """The shapes a family can take, each with its weight (no dice drawn here)."""
    shapes: list[tuple[int, str]] = []
    if max_size >= 2:
        shapes += [(5, "couple"), (2, "sibling")]
        if age + MIN_PARENT_GAP <= MAX_AGE:
            shapes += [(3, "parent")]
        if age >= 40:
            shapes += [(4, "adult_child")]
    if max_size >= 3:
        shapes += [(6, "couple_kids"), (2, "single_parent")]
    if max_size >= 4 and age + MIN_PARENT_GAP <= MAX_AGE:
        shapes += [(2, "three_generations")]
    if max_size >= 3 and age >= 52:
        shapes += [(2, "grandchild")]
    if not together and not children:
        shapes += [(2 if max_size > 1 else 1, "alone")]
    if children:
        shapes = [s for s in shapes if s[1] in _CHILD_SHAPES]
        if not shapes and max_size >= 2:
            shapes = [(1, "single_parent")]
    if heir and max_size >= 2 and age >= 40:
        shapes = [(1, "adult_child")]
    return shapes or [(1, "alone")]


class _Household:
    """Builds the members of one head's family; every method draws from the same ``rng``."""

    def __init__(
        self, gender: str, age: int, surname: str, pool: NamePool, rng: random.Random, max_size: int
    ) -> None:
        self.gender = gender
        self.age = age
        self.surname = surname
        self.pool = pool
        self.rng = rng
        self.max_size = max_size

    def member(self, kinship: str, g: str, a: int) -> FamilyMember:
        return FamilyMember(f"{self.pool.given(g)} {self.surname}", g, a, kinship)

    def spouse(self) -> FamilyMember:
        a = max(18, min(MAX_AGE, self.age + self.rng.randint(-6, 6)))
        return self.member("spouse", _opposite_or_any(self.gender, self.rng), a)

    def kids(self, count: int, partner: FamilyMember | None) -> list[FamilyMember]:
        """Children of the head and ``partner``: 16 years or more younger than both, and not
        born when the only mother is past 45 (two mothers or none: no limit)."""
        age = self.age
        ceiling = min(age, partner.age if partner else age) - MIN_PARENT_GAP
        mothers = [
            a
            for g, a in ((self.gender, age), (partner.gender, partner.age) if partner else ("", 0))
            if g == "f"
        ]
        floor = mothers[0] - MAX_MOTHER_AGE if len(mothers) == 1 else 0
        ages = _child_ages(count, floor, ceiling, self.rng)
        return [self.member("child", self.rng.choice("fm"), a) for a in ages]

    def _grown_child(self) -> FamilyMember:
        rng, age = self.rng, self.age
        return self.member(
            "child",
            rng.choice("fm"),
            rng.randint(
                max(18, age - MAX_MOTHER_AGE if self.gender == "f" else 18), age - MIN_PARENT_GAP
            ),
        )

    def _parent(self, reach: int) -> FamilyMember:
        rng = self.rng
        return self.member(
            "parent", rng.choice("fm"), min(MAX_AGE, self.age + rng.randint(MIN_PARENT_GAP, reach))
        )

    def _couple(self) -> list[FamilyMember]:
        return [self.spouse()]

    def _parent_only(self) -> list[FamilyMember]:
        return [self._parent(30)]

    def _sibling(self) -> list[FamilyMember]:
        rng = self.rng
        return [self.member("sibling", rng.choice("fm"), max(18, self.age + rng.randint(-10, 10)))]

    def _adult_child(self) -> list[FamilyMember]:
        return [self._grown_child()]

    def _couple_kids(self) -> list[FamilyMember]:
        partner = self.spouse()
        count = self.rng.randint(1, min(3, self.max_size - 2))
        return [partner, *self.kids(count, partner)]

    def _single_parent(self) -> list[FamilyMember]:
        return self.kids(self.rng.randint(1, min(2, self.max_size - 1)), None)

    def _three_generations(self) -> list[FamilyMember]:
        partner = self.spouse()
        return [partner, *self.kids(1, partner), self._parent(28)]

    def _grandchild(self) -> list[FamilyMember]:
        rng = self.rng
        child = self._grown_child()
        grand_ceiling = child.age - MIN_PARENT_GAP
        if grand_ceiling >= 0:
            return [
                child,
                self.member("grandchild", rng.choice("fm"), rng.randint(0, grand_ceiling)),
            ]
        return [child]

    def build(self, shape: str) -> list[FamilyMember]:
        builders = {
            "couple": self._couple,
            "parent": self._parent_only,
            "sibling": self._sibling,
            "adult_child": self._adult_child,
            "couple_kids": self._couple_kids,
            "single_parent": self._single_parent,
            "three_generations": self._three_generations,
            "grandchild": self._grandchild,
        }
        return builders[shape]() if shape in builders else []


def compose(
    gender: str,
    age: int,
    surname: str,
    pool: NamePool,
    rng: random.Random,
    max_size: int,
    *,
    together: bool = False,
    children: bool = False,
    worship: bool = False,
    heir: bool = False,
) -> Draft:
    """The other members of the family of a head of ``gender`` and ``age``.

    ``together`` forbids living alone and ``children`` asks for at least one child; both give
    way only when ``max_size`` leaves no room for them.
    """
    shapes = _shape_options(age, max_size, together, children, heir)
    shape = rng.choices([s[1] for s in shapes], [s[0] for s in shapes])[0]
    members = _Household(gender, age, surname, pool, rng, max_size).build(shape)[: max_size - 1]
    # a trimmed shape can lose the child that a grandchild needs
    kinds = {m.kinship for m in members}
    if "grandchild" in kinds and "child" not in kinds:
        members = [m for m in members if m.kinship != "grandchild"]
    return Draft(gender, age, members, alone=not members)


KIN_ORDER = {"head": 0, "spouse": 1, "parent": 2, "sibling": 3, "child": 4, "grandchild": 5}


def sort_members(members: list[FamilyMember]) -> list[FamilyMember]:
    return sorted(members, key=lambda m: (KIN_ORDER[m.kinship], -m.age))


# -- districts ---------------------------------------------------------------

# Flavour of a district -> score for a standing; a missing standing excludes the district
FIT: dict[str, dict[str, int]] = {
    "noble": {"noble": 6, "administrative": 3, "merchant": 3, "temple": 2, "mixed": 2, "residential": 1},
    "merchant": {"merchant": 6, "harbor": 4, "mixed": 3, "noble": 2, "craftsman": 2, "administrative": 2, "residential": 1},
    "craft": {"craftsman": 6, "industrial": 4, "mixed": 4, "merchant": 3, "harbor": 3, "residential": 2, "temple": 1, "administrative": 1},
    "common": {"residential": 5, "mixed": 5, "craftsman": 3, "harbor": 3, "temple": 3, "merchant": 2, "industrial": 2, "administrative": 1, "military": 1},
    "poor": {"residential": 6, "mixed": 3, "harbor": 3, "industrial": 3, "craftsman": 1, "merchant": 1},
}  # fmt: skip

# Roles that make some flavours more likely
ROLE_BONUS: dict[str, dict[str, int]] = {
    "worship": {"temple": 4},
    "law": {"military": 4, "administrative": 3},
    "officer": {"military": 5, "administrative": 2},
    "ruler": {"administrative": 3, "noble": 2},
    "councillor": {"administrative": 3, "noble": 1},
}


def district_fit(standing: str, role: str, district: District) -> int:
    """How well a family of ``standing`` fits a district (0: it does not belong there)."""
    flavour = district_lore.flavour_of(district)
    base = FIT[standing].get(flavour, 0)
    if base == 0:
        return 0
    character = district.character
    if standing == "noble" and character == "Poor":
        return 0
    if standing == "merchant" and character == "Poor":
        return 0
    if standing == "poor" and character == "Rich":
        return 0
    score = base
    if (standing in ("noble", "merchant") and character == "Rich") or (
        standing == "poor" and character == "Poor"
    ):
        score += 2
    if standing == "common" and character == "Moderate":
        score += 1
    return score + ROLE_BONUS.get(role, {}).get(flavour, 0)
