"""The page of a state: an introduction, its history, how it stands today and hooks.

The history is the state's Chronicle (``world.chronicle``), nothing is invented: each event is told
in one or two sentences from the state's side, grouped by century, and its towns are named where an
event happened by them or before they existed. One ``StateTeller`` serves a whole run, so that no
line is used twice before every line of its kind has been used. ``docs/HISTORY.md`` has the design.

A sentence is a tuple of parts: texts and the ids of burgs, which the page turns into links.
"""

from __future__ import annotations

import hashlib
import random
import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from functools import cache

from ..dice import derived_rng
from ..i18n import Language, contract_es, euphony_es, upper_first, with_article_es
from ..world import WorldChronicle, WorldEvent, WorldNeighbour
from . import state_pieces as sp
from .build import year_words

Part = str | int
Sentence = tuple[Part, ...]

# a town of fewer than this is a small state, of this or more a large one
MID_SIZE, LARGE_SIZE = 3, 9

MAX_MENTIONS = 2  # of one town in the history of a state

MAX_NEIGHBOURS = 5

# Azgaar's relations, in the order the page tells them
RELATIONS = (
    "Suzerain", "Vassal", "Ally", "Enemy", "Rival", "Suspicion", "Friendly", "Neutral", "Unknown",
)  # fmt: skip

# The tags of a custom event, and the case it makes: the state that did it, and the other
TAG_CASES = (
    (("independence",), "founding", "split"),
    (("annexation", "union", "merger"), "union", "absorbed"),
    (("cession",), "cession_lost", "cession_gained"),
    (("capital",), "capital", "capital"),
    (("dynasty", "succession"), "dynasty", "dynasty"),
    (("form", "government", "reform"), "form", "form"),
    (("rebellion", "revolt"), "rebellion", "rebellion"),
)

# the cases whose lines name another state
NEEDS_FOE = re.compile(
    r"founding|split|union|absorbed|cession|war|campaign|rebel|rising|battle|vassal|ally"
)

_TOWN = re.compile("\x00([0-9]+)\x00")

_SLOT = re.compile(r"\{([A-Za-z_]+)\}")


@dataclass(frozen=True)
class BurgFacts:
    """A town of the state, as its page knows it; ``founded`` is the year of its own history."""

    id: int
    name: str
    people: int
    capital: bool
    founded: int | None = None


@dataclass
class Moment:
    year: int
    when: str
    sentences: list[Sentence]


@dataclass
class StatePage:
    name: str
    founded: int | None
    founded_text: str | None
    intro: list[Sentence] = field(default_factory=list)
    eras: list[tuple[str, list[Moment]]] = field(default_factory=list)
    lead: Sentence | None = None  # what happened before the first town, said once
    now: list[Sentence] = field(default_factory=list)
    hooks: list[Sentence] = field(default_factory=list)
    towns: list[BurgFacts] = field(default_factory=list)


@cache
def table(block: str) -> dict[str, tuple[tuple[str, str], ...]]:
    """The lines of a table by case."""
    found: dict[str, list[tuple[str, str]]] = {}
    for line in block.strip().splitlines():
        if line and not line.startswith("#"):
            case, en, es = (part.strip() for part in line.split(" || "))
            found.setdefault(case, []).append((en, es))
    return {case: tuple(rows) for case, rows in found.items()}


class StateTeller:
    """The texts of the state pages of one run."""

    def __init__(
        self, world: Sequence[tuple[int, int | None]], language: Language, era: str | None
    ) -> None:
        digest = hashlib.sha256(repr(sorted(world, key=repr)).encode()).hexdigest()
        self.rng: random.Random = derived_rng(int(digest[:12], 16), "state-history")
        self.language = language
        self.era = era
        self.decks: dict[tuple[str, str], list[int]] = {}
        self.said: set[str] = set()

    # -- words ----------------------------------------------------------------------------------

    def _draw(self, block: str, case: str) -> tuple[str, str]:
        """The next line of a case: every line is used before one comes back."""
        rows = table(block)[case]
        deck = self.decks.get((block, case))
        if not deck:
            deck = self.decks[block, case] = self.rng.sample(range(len(rows)), len(rows))
        return rows[deck.pop()]

    def say(self, block: str, case: str, **slots: str | int) -> Sentence:
        """A line of ``case`` with its marks filled; a burg mark takes the id of the burg."""
        values: dict[str, str] = {}
        es = self.language is Language.ES
        for key, value in slots.items():
            text = f"\x00{value}\x00" if isinstance(value, int) else value
            values[key] = text
            if es:
                if isinstance(value, int):  # the article of a town's name is never contracted
                    values.update({f"de_{key}": f"de {text}", f"a_{key}": f"a {text}"})
                else:
                    values[f"de_{key}"] = with_article_es("de", text)
                    values[f"a_{key}"] = with_article_es("a", text)
        for _ in range(len(table(block)[case])):
            line = self._draw(block, case)[1 if es else 0]
            text = _SLOT.sub(lambda m: values.get(m.group(1), m.group(0)), line)
            if es:
                text = euphony_es(contract_es(text))
            if text not in self.said:
                break
        self.said.add(text)
        pieces = _TOWN.split(upper_first(text))
        return tuple(int(p) if i % 2 else p for i, p in enumerate(pieces) if i % 2 or p)

    def years(self, year: int) -> str:
        return year_words(year, self.era, self.language)

    def era_heading(self, year: int) -> str:
        en = self.language is Language.EN
        if year <= 0:
            return "Before the era" if en else "Antes de la era"
        first = (year - 1) // 100 * 100 + 1
        last = self.years(first + 99)
        return f"Years {first} to {last}" if en else f"Del año {first} al {last}"

    # -- the history ----------------------------------------------------------------------------

    def _war(self, e: WorldEvent, slots: dict[str, str | int]) -> str:
        name = e.name.lower()
        rebellion = "rebellion" in name or "revolt" in name
        if e.end is None:
            return "war_ongoing"
        if rebellion:
            if e.result is None:
                return "rebellion"
            if e.role == "attacker":
                return "rebellion_put_down" if e.result == "won" else "rebellion_held"
            return "rising_won" if e.result == "won" else "rising_lost"
        if "campaign" in name:
            return "campaign"
        if e.allies and self.rng.random() < 0.5:
            slots["allies"] = e.allies[0]
            return "war_allies"
        return f"war_{e.role}"

    def _case(self, e: WorldEvent, slots: dict[str, str | int]) -> str:
        case = "other"
        if e.type == "war":
            case = self._war(e, slots)
        elif e.type == "battle":
            case = f"battle_{e.result}" if e.result else "battle"
        elif e.type == "vassalage":
            case = f"vassal_start_{e.role}"
        elif e.type == "alliance":
            case = "ally_start"
        else:
            for tags, first, second in TAG_CASES:
                if any(t in e.tags for t in tags):
                    case = second if e.role == "other" else first
                    break
        if not e.states and NEEDS_FOE.match(case):
            return "other"
        return case

    def _event(self, e: WorldEvent, state: str) -> list[tuple[int, str, Moment]]:
        """The moments of one event: its start and, for a bond, its end."""
        slots: dict[str, str | int] = {"state": state, "name": self._quoted(e.name)}
        case = self._case(e, slots)
        if e.states:
            several = case == "union" and len(e.states) > 1
            slots["foe"] = self._join(e.states) if several else e.states[0]
        sentences = [self.say(sp.EVENTS, case, **slots)]
        told = case.startswith(("war_", "campaign", "rebellion")) and case != "war_ongoing"
        # a rebellion with a winner has already said how it ended
        told = told and not case.startswith("rebellion_")
        if e.type == "war" and e.end is not None and told and "foe" in slots:
            end = self.years(e.end)
            sentences.append(self.say(sp.OUTCOMES, e.result or "peace", end=end, **slots))
        out = [(e.year, case, Moment(e.year, self.years(e.year), sentences))]
        if e.type in ("vassalage", "alliance") and e.end is not None and "foe" in slots:
            over = f"vassal_end_{e.role}" if e.type == "vassalage" else "ally_end"
            line = self.say(sp.EVENTS, over, **slots)
            out.append((e.end, over, Moment(e.end, self.years(e.end), [line])))
        return out

    def _quoted(self, name: str) -> str:
        return f'"{name}"' if self.language is Language.EN else f"«{name}»"

    def _join(self, names: Sequence[str]) -> str:
        word = "and" if self.language is Language.EN else "y"
        return f"{', '.join(names[:-1])} {word} {names[-1]}"

    def _mention(
        self, e: WorldEvent, case: str, towns: dict[int, BurgFacts], counts: dict[int, int]
    ) -> tuple[str, int] | None:
        """Which town an event names, and how: by it, before it existed or as the new capital."""
        if case == "capital":
            for town in towns.values():
                if re.search(rf"(?<!\w){re.escape(town.name)}(?!\w)", e.name):
                    return "chosen", town.id
        for burg in e.near:
            if burg in towns and counts.get(burg, 0) < MAX_MENTIONS:
                founded = towns[burg].founded
                return ("before" if founded is not None and e.year < founded else "near"), burg
        return None

    def history(
        self, page: StatePage, chronicle: WorldChronicle, towns: dict[int, BurgFacts]
    ) -> None:
        moments: list[tuple[int, int, Moment]] = []
        counts: dict[int, int] = {}
        for order, e in enumerate(chronicle.events):
            for year, case, moment in self._event(e, page.name):
                mention = self._mention(e, case, towns, counts) if year == e.year else None
                if mention is not None:
                    how, burg = mention
                    counts[burg] = counts.get(burg, 0) + 1
                    name = self._quoted(e.name)
                    line = self.say(sp.TOWNS, how, town=burg, state=page.name, name=name)
                    moment.sentences.append(line)
                moments.append((year, order, moment))
        dated = [t for t in towns.values() if t.founded is not None]
        if moments and dated:
            oldest = min(dated, key=lambda t: (t.founded, t.id))
            assert oldest.founded is not None
            if min(m[0] for m in moments) < oldest.founded:
                page.lead = self.say(sp.TOWNS, "before_all", town=oldest.id, state=page.name)
                line = self.say(sp.TOWNS, "oldest", town=oldest.id, state=page.name)
                moment = Moment(oldest.founded, self.years(oldest.founded), [line])
                moments.append((oldest.founded, -1, moment))
        for _, _, moment in sorted(moments, key=lambda m: (m[0], m[1])):
            heading = self.era_heading(moment.year)
            if not page.eras or page.eras[-1][0] != heading:
                page.eras.append((heading, []))
            page.eras[-1][1].append(moment)

    # -- the page -------------------------------------------------------------------------------

    def intro(
        self, page: StatePage, form: str | None, culture: str | None, faith: str | None,
        deity: str | None,
    ) -> None:  # fmt: skip
        case = form if form in table(sp.FORMS) else "*"
        size = len(page.towns)
        band = "small" if size < MID_SIZE else "large" if size >= LARGE_SIZE else "mid"
        page.intro = [
            self.say(sp.FORMS, case, state=page.name),
            self.say(sp.SIZES, band, state=page.name),
        ]
        people = [
            (kind, value)
            for kind, value in (("culture", culture), ("religion", faith), ("deity", deity))
            if value
        ]
        if people:
            kind, value = self.rng.choice(people)
            page.intro.append(self.say(sp.PEOPLE, kind, state=page.name, **{kind: value}))

    def today(self, page: StatePage, neighbours: Sequence[WorldNeighbour]) -> None:
        capital = next((t for t in page.towns if t.capital), None)
        if capital is not None:
            page.now.append(self.say(sp.NOW, "capital", state=page.name, capital=capital.id))
        known = sorted(neighbours, key=lambda n: (RELATIONS.index(n.relation), n.name))
        for n in known[:MAX_NEIGHBOURS]:
            page.now.append(self.say(sp.NOW, n.relation, state=page.name, other=n.name))
        if not known:
            page.now.append(self.say(sp.NOW, "alone", state=page.name))

    def hooks(
        self,
        page: StatePage,
        neighbours: Sequence[WorldNeighbour],
        events: Sequence[WorldEvent],
    ) -> None:
        enemies = [n.name for n in neighbours if n.relation == "Enemy"]
        enemies += [e.states[0] for e in events if e.type == "war" and e.end is None and e.states]
        fought = [e.name for e in events if e.type in ("war", "battle")]
        cases: list[tuple[str, dict[str, str]]] = [("*", {})]
        if enemies:
            cases.append(("war", {"enemy": self.rng.choice(enemies)}))
        if neighbours:
            cases.append(("neighbour", {"other": self.rng.choice(neighbours).name}))
        if fought:
            cases.append(("event", {"name": self._quoted(self.rng.choice(fought))}))
        wanted = self.rng.randint(2, 3)
        chosen = self.rng.sample(cases, min(wanted, len(cases)))
        while len(chosen) < wanted:
            chosen.append(("*", {}))
        for case, slots in chosen:
            page.hooks.append(self.say(sp.HOOKS, case, state=page.name, **slots))
