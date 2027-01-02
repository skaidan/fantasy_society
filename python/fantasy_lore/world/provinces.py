"""What the page of a province says: an introduction, the governor, its towns, its mood and hooks.

Everything comes from the burgs of the province: their sheets (the ruler of the seat, wealth and
crime), their ``world`` blocks (land, culture, faith, the ways between them) and the Chronicle of
their state. Only the governor of a seat that is not in the run is invented. One
``ProvinceTeller`` serves a whole run, so that no line is said twice (``docs/PROVINCES.md``).
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from ..dice import derived_rng
from ..history.state import Sentence, StateTeller
from ..i18n import Language, LocalizedText, lower_first, using_towns
from ..society import FEMININE, MASCULINE, SURNAMES
from . import province_texts as pt
from .history import WorldChronicle, WorldEvent
from .lore import biome_name

if TYPE_CHECKING:  # pages imports nothing of this, but its records are read here
    from .pages import Record

# years within which a war or a rebellion is still felt
REBELLION_MEMORY, WAR_MEMORY = 150, 60

FEW_TOWNS = 4

BIG_TOWN, SMALL_TOWN = 5000, 1000

HOSTILE = ("Enemy", "Rival")

RULERS = ("ruler", "councillor", "informal_leader")

RICH = frozenset(
    {"Prosperous", "Wealthy", "Very Wealthy", "Extremely Wealthy", "Fabulously Rich", "Rich",
     "Good", "Excellent"}
)  # fmt: skip
POOR = frozenset({"No resources", "Impoverished", "Poor"})
# only the worst: "High" is too common a roll to mark a province
CRIME = frozenset({"Very High", "Constant crime"})

# A province's form: the family of its governor lines, its name in Spanish and the title of
# whoever heads it (English man, woman; Spanish man, woman)
FORMS: dict[str, tuple[str, str, tuple[str, str, str, str]]] = {
    "County": ("noble", "condado", ("count", "countess", "conde", "condesa")),
    "Earldom": ("noble", "condado", ("earl", "countess", "conde", "condesa")),
    "Shire": ("noble", "comarca", ("shire reeve", "shire reeve", "alguacil mayor", "alguacila mayor")),
    "Landgrave": ("noble", "landgraviato", ("landgrave", "landgravine", "landgrave", "landgravina")),
    "Margrave": ("noble", "margraviato", ("margrave", "margravine", "margrave", "margravina")),
    "March": ("noble", "marca", ("margrave", "margravine", "margrave", "margravina")),
    "Duchy": ("noble", "ducado", ("duke", "duchess", "duque", "duquesa")),
    "Barony": ("noble", "baronía", ("baron", "baroness", "barón", "baronesa")),
    "Captaincy": ("noble", "capitanía", ("captain", "captain", "capitán", "capitana")),
    "Seneschalty": ("noble", "senescalía", ("seneschal", "seneschal", "senescal", "senescala")),
    "Province": ("civil", "provincia", ("governor", "governor", "gobernador", "gobernadora")),
    "Department": ("civil", "departamento", ("prefect", "prefect", "prefecto", "prefecta")),
    "Governorate": ("civil", "gobernación", ("governor", "governor", "gobernador", "gobernadora")),
    "District": ("civil", "distrito", ("intendant", "intendant", "intendente", "intendenta")),
    "Canton": ("civil", "cantón", ("magistrate", "magistrate", "magistrado", "magistrada")),
    "Prefecture": ("civil", "prefectura", ("prefect", "prefect", "prefecto", "prefecta")),
    "State": ("civil", "estado", ("governor", "governor", "gobernador", "gobernadora")),
    "Republic": ("civil", "república", ("consul", "consul", "cónsul", "cónsul")),
    "Parish": ("church", "parroquia", ("high vicar", "high vicar", "vicario", "vicaria")),
    "Deanery": ("church", "deanato", ("dean", "dean", "deán", "deana")),
    "Council": ("communal", "concejo",
                ("first councillor", "first councillor", "primer consejero", "primera consejera")),
    "Commune": ("communal", "comuna", ("syndic", "syndic", "síndico", "síndica")),
    "Community": ("communal", "comunidad", ("headman", "headwoman", "alcalde", "alcaldesa")),
    "Tribe": ("communal", "tribu", ("chief", "chief", "jefe", "jefa")),
    "Clan": ("communal", "clan", ("clan chief", "clan chief", "jefe del clan", "jefa del clan")),
    "Territory": ("wild", "territorio", ("warden", "warden", "guardián", "guardiana")),
    "Land": ("wild", "tierra", ("warden", "warden", "guardián", "guardiana")),
    "Region": ("wild", "región", ("steward", "steward", "intendente", "intendenta")),
    "Dependency": ("wild", "dependencia", ("resident", "resident", "delegado", "delegada")),
    "Area": ("wild", "zona", ("steward", "steward", "intendente", "intendenta")),
    "Island": ("wild", "isla", ("castellan", "castellan", "alcaide", "alcaidesa")),
    "Islands": ("wild", "islas", ("castellan", "castellan", "alcaide", "alcaidesa")),
    "Colony": ("wild", "colonia", ("governor", "governor", "gobernador", "gobernadora")),
}  # fmt: skip
DEFAULT_FORM = FORMS["Province"]


@dataclass(frozen=True)
class Ruler:
    name: str
    gender: str
    profession: LocalizedText


@dataclass(frozen=True)
class Civic:
    """What a province page reads of the sheet of one of its burgs."""

    wealth: str
    crime: str
    ruler: Ruler | None


@dataclass
class ProvincePage:
    name: str
    full_name: str
    form: str  # in the language of the run, or empty
    seat: int
    people: int
    intro: list[Sentence] = field(default_factory=list)
    governor: Sentence = ()
    governor_name: str = ""
    invented: bool = False
    towns: list[tuple[int, Sentence]] = field(default_factory=list)
    mood: str = ""  # the key of the mood, the same in every language
    signs: list[Sentence] = field(default_factory=list)  # the mood line first
    hooks: list[Sentence] = field(default_factory=list)


def _majority(values: Sequence[str | None]) -> str | None:
    """The value that at least half of the burgs share (the first of the most common)."""
    found = Counter(v for v in values if v)
    if not found:
        return None
    value, count = found.most_common(1)[0]
    return value if 2 * count >= len(values) else None


def _share(records: Sequence[Record], test) -> int | None:
    """The first burg that passes ``test``, when at least half of them do."""
    found = [r.id for r in records if test(r)]
    return found[0] if found and 2 * len(found) >= len(records) else None


class ProvinceTeller(StateTeller):
    """The texts of the province pages of one run."""

    def __init__(
        self, world: Sequence[tuple[int, int | None]], language: Language, era: str | None
    ) -> None:
        super().__init__(world, language, era)
        self.rng = derived_rng(self.rng.getrandbits(48), "provinces")
        self.names: set[str] = set()

    # -- the mood -------------------------------------------------------------------------------

    def causes(
        self,
        records: Sequence[Record],
        chronicle: WorldChronicle,
        capital: Record | None,
    ) -> tuple[list[tuple[str, int]], str | None]:
        """Why the province feels as it does, the strongest first, each with the burg that shows
        it; and the hostile state at its border, when there is one."""
        ids = {r.id for r in records}
        worlds = [r.world for r in records if r.world is not None]
        now = next((w.calendar.year for w in worlds if w.calendar is not None), None)
        felt: dict[str, int] = {}

        def recent(e: WorldEvent, memory: int) -> bool:
            return now is None or e.end is None or now - max(e.year, e.end) <= memory

        for e in chronicle.events:
            near = next((b for b in e.near if b in ids), None)
            if near is None or e.type not in ("war", "battle"):
                continue
            name = e.name.lower()
            if "rebellion" in name or "revolt" in name:
                if recent(e, REBELLION_MEMORY):
                    crushed = e.role == "attacker" and e.result == "won"
                    felt.setdefault("oppressed" if crushed else "restless", near)
            elif recent(e, WAR_MEMORY):
                felt.setdefault("scarred", near)

        burg = _share(records, lambda r: r.civic is not None and r.civic.crime in CRIME)
        if burg is not None:
            felt["fearful"] = burg
        burg = _share(records, lambda r: r.civic is not None and r.civic.wealth in POOR)
        if burg is not None:
            felt["neglected"] = burg
        other = None
        for r in records:
            w = r.world
            if w is None:
                continue
            hostile = {n.name for n in w.neighbours if n.relation in HOSTILE}
            across = [n.state for n in w.nearby] + [t.state for t in w.travel if t.border]
            found = next((s for s in across if s in hostile), None)
            if found is not None:
                other = found
                felt["wary"] = r.id
                break
        home = capital.world if capital is not None else None
        if home is not None:
            for mine, theirs in (
                ([r.world.culture if r.world else None for r in records], home.culture),
                (
                    [r.world.religion.name if r.world and r.world.religion else None
                     for r in records],
                    home.religion.name if home.religion else None,
                ),
            ):  # fmt: skip
                value = _majority(mine)
                if value and theirs and value != theirs:
                    felt.setdefault("proud", records[mine.index(value)].id)
        burg = _share(records, lambda r: r.civic is not None and r.civic.wealth in RICH)
        if burg is not None and "neglected" not in felt:
            felt["prosperous"] = burg
        order = ("oppressed", "restless", "scarred", "fearful", "neglected", "wary", "proud",
                 "prosperous")  # fmt: skip
        causes = [(key, felt[key]) for key in order if key in felt]
        return causes or [("loyal", records[0].id)], other

    # -- the page -------------------------------------------------------------------------------

    def _intro(self, page: ProvincePage, records: Sequence[Record]) -> None:
        name = page.name
        count = len(records)
        band = "one" if count == 1 else "few" if count <= FEW_TOWNS else "many"
        page.intro.append(self.say(pt.SIZES, band, province=name))
        worlds = [r.world for r in records if r.world is not None]
        cases: list[tuple[str, dict[str, str]]] = []
        biome = _majority([biome_name(w, self.language) for w in worlds])
        if biome:
            cases.append(("biome", {"biome": biome}))
        for case, flags in (
            ("coast", [w.coast for w in worlds]),
            ("river", [w.river for w in worlds]),
        ):
            if flags and 2 * sum(map(bool, flags)) >= len(flags):
                cases.append((case, {}))
        case, slots = self.rng.choice(cases) if cases else ("land", {})
        page.intro.append(self.say(pt.LAND, case, province=name, **slots))
        people = {
            "culture": _majority([w.culture for w in worlds]),
            "religion": _majority([w.religion.name if w.religion else None for w in worlds]),
        }
        known = {k: v for k, v in people.items() if v}
        if known:
            case = "both" if len(known) == 2 and self.rng.random() < 0.5 else ""
            case = case or self.rng.choice(sorted(known))
            used = known if case == "both" else {case: known[case]}
            page.intro.append(self.say(pt.PEOPLE, case, province=name, **used))

    def _governor(self, page: ProvincePage, form_key: str, seat: Record | None, town: str) -> None:
        family, _, titles = FORMS.get(form_key, DEFAULT_FORM)
        ruler = seat.civic.ruler if seat is not None and seat.civic is not None else None
        if ruler is not None:
            name = ruler.name
            title = lower_first(ruler.profession.get(self.language))
        else:
            gender = self.rng.choice("fm")
            given = FEMININE if gender == "f" else MASCULINE
            for _ in range(20):
                name = f"{self.rng.choice(given)} {self.rng.choice(SURNAMES)}"
                if name not in self.names:
                    break
            offset = 0 if self.language is Language.EN else 2
            title = titles[offset + (gender == "f")]
            page.invented = True
        self.names.add(name)
        page.governor_name = name
        page.governor = self.say(
            pt.GOVERNORS, family, province=page.name, name=name, title=title, seat=town
        )

    def _town(self, record: Record, seat: bool) -> Sentence:
        w = record.world
        civic = record.civic
        features = w.features if w is not None else ()
        found = {
            "seat": seat,
            "capital": record.capital,
            "port": w is not None and w.port,
            "river": w is not None and w.river,
            "coast": w is not None and w.coast,
            "island": w is not None and w.island,
            "walls": "walls" in features,
            "citadel": "citadel" in features,
            "market": "plaza" in features,
            "temple": "temple" in features,
            "shanty": "shanty" in features,
            "rich": civic is not None and civic.wealth in RICH,
            "poor": civic is not None and civic.wealth in POOR,
            "crime": civic is not None and civic.crime in CRIME,
            "big": record.people >= BIG_TOWN,
            "small": record.people < SMALL_TOWN,
            "any": True,
        }
        case = "seat" if seat else self.rng.choice([k for k, holds in found.items() if holds])
        return self.say(pt.TOWNS, case, town=record.name)

    def page(
        self,
        name: str,
        records: Sequence[Record],
        state: str,
        chronicle: WorldChronicle,
        capital: Record | None,
    ) -> ProvincePage:
        """The page of the province ``name``, whose burgs are ``records`` (the capital of the
        state first, then the most populous)."""
        with using_towns([r.name for r in records]):
            worlds = [r.world.province for r in records if r.world and r.world.province]
            full = next((p.full_name for p in worlds if p.full_name), name)
            form_key = next((p.form_name for p in worlds if p.form_name), "")
            form = form_key
            if form_key in FORMS and self.language is Language.ES:
                form = FORMS[form_key][1]
            declared = next((p.seat for p in worlds if p.seat is not None), None)
            # a map whose seat is not in the run is governed from its first town, by a governor
            # who is not that town's ruler
            found = next((r for r in records if r.id == declared), None)
            seat = found or records[0]
            ordered = sorted(records, key=lambda r: r is not seat)
            page = ProvincePage(name, full, form, seat.id, sum(r.people for r in records))
            self._intro(page, records)
            reuse = found is not None or declared is None
            self._governor(page, form_key, seat if reuse else None, seat.name)
            page.towns = [(r.id, self._town(r, r is seat)) for r in ordered]
            causes, other = self.causes(records, chronicle, capital)
            page.mood = causes[0][0]
            slots: dict[str, str | int] = {
                "province": name, "state": state, "name": page.governor_name,
            }  # fmt: skip
            if other:
                slots["other"] = other
            page.signs = [self.say(pt.MOODS, page.mood, **slots)]
            for cause, burg in causes[:2]:
                page.signs.append(self.say(pt.SIGNS, cause, town=burg, **slots))
            cases = ["any", "governor", "town", "state"] + (["rival"] if other else [])
            for case in self.rng.sample(cases, 2):
                hook = dict(slots)
                if case == "town":
                    hook["town"] = self.rng.choice(records).id
                page.hooks.append(self.say(pt.HOOKS, case, **hook))
        return page
