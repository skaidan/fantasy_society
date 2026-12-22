"""Count how varied the generated lore is, and how soon a reader sees it repeat.

Usage:
    python scripts/count_lore_variants.py [--count 3000] [--seed 1] [--type village ...]
                                          [--profiles DIR] [--json FILE]

It prints three tables in Markdown and changes nothing:

1. The pools the lore draws from: options in English and Spanish, options for one key (a role, a
   kind of faction...), how an option is chosen and what filters the pool.
2. The draws of the run, place by place in the code: the random stream they use (the dice, or a
   stream of its own), how many settlements reach them, how many draws each makes and the size of
   the list at the moment of the draw (so the filters are counted).
3. The repetition of each topic. The settlements of the run are read in order. For the ones that
   show a topic: the median number of settlements read until an option shows up a second time,
   the chance that it does within 5 and within 10 settlements, and the share of what is shown
   that was already shown in the previous 10 settlements. A template with other names is the
   same option (the names of the settlement are masked) and he and she are the same word.

A run is ``--count`` settlements of mixed types (or of the ``--type`` given) with seeds ``--seed``,
``--seed + 1``..., or every profile of a folder of Azgaar profiles (read only; the ties between
neighbouring towns included). The same code, data and arguments give the same numbers.
"""

from __future__ import annotations

import argparse
import contextlib
import dataclasses
import importlib
import json
import math
import pkgutil
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Iterator, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, ClassVar

import fantasy_lore
from fantasy_lore import dice, tables
from fantasy_lore.city_profile import load_city_profile
from fantasy_lore.content import check_content, using_content
from fantasy_lore.district_lore import district_paragraphs
from fantasy_lore.enclave import EnclaveGenerator
from fantasy_lore.hooks import lore_text
from fantasy_lore.i18n import Language
from fantasy_lore.map_lore import map_paragraph
from fantasy_lore.models import Person, Settlement, SettlementType
from fantasy_lore.world_lore import world_paragraph
from fantasy_lore.world_ties import PlanEntry, Town, make_plan, make_town, ties_of

HORIZON = 200  # a reader is followed for this many settlements at most
WINDOW = 10  # "shown recently" means in the previous WINDOW settlements
SKIP_MODULES = frozenset({"__main__", "cli", "interactive"})
Site = tuple[str, str, str, str]  # (where, kind, stream, pool)


# -- the draws of a run --------------------------------------------------------------------------


@dataclass(frozen=True)
class Draw:
    """One call that picked something at random."""

    where: str  # module.function that made the call
    kind: str  # choice, choices, sample, randrange, randint or table
    stream: str  # "dice", or the name of a stream of its own
    pool: str  # the module constant the options come from, when it is one
    size: int  # options to pick from (the faces of a die)


def lore_modules() -> list[Any]:
    """Every module of the package that holds lore, imported."""
    names = [m.name for m in pkgutil.walk_packages(fantasy_lore.__path__, "fantasy_lore.")]
    return [importlib.import_module(n) for n in names if n.rsplit(".", 1)[-1] not in SKIP_MODULES]


def pool_index() -> dict[int, str]:
    """``id`` of a list, tuple, dict or dataclass held by a module constant -> its name.

    Only the module that writes a constant names it (``society_traits.TRAITS``, not the module
    that imports it). The keys of a dict become ``[*]``, so the pools of each role are one name.
    Strings are not indexed: pools share them.
    """
    index: dict[int, str] = {}

    def walk(obj: Any, path: str, depth: int) -> None:
        if depth > 4:
            return
        if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
            held = [(getattr(obj, f.name), f".{f.name}") for f in dataclasses.fields(obj)]
            children = [(v, p) for v, p in held if isinstance(v, (list, tuple, dict))]
        elif isinstance(obj, (list, tuple)):
            children = [(v, "") for v in obj]
        elif isinstance(obj, dict):
            children = [(v, "[*]") for v in obj.values()]
        else:
            return
        for child, suffix in children:
            if isinstance(child, (str, int, float, bool, type(None))):
                continue
            index.setdefault(id(child), path + suffix)
            walk(child, path + suffix, depth + 1)

    for module in lore_modules():
        source = Path(module.__file__).read_text(encoding="utf-8")
        short = module.__name__.removeprefix("fantasy_lore.")
        for name, value in sorted(vars(module).items()):
            writes = re.search(rf"^{re.escape(name)}\s*[:=\[]", source, re.MULTILINE)
            if writes and isinstance(value, (list, tuple, dict)):
                index.setdefault(id(value), f"{short}.{name}")
                walk(value, f"{short}.{name}", 0)
    return index


class _Tracing(random.Random):
    """A ``random.Random`` that notes who asks for a choice and gives exactly the same numbers."""

    sink: ClassVar[list[Draw] | None] = None
    index: ClassVar[dict[int, str]] = {}
    _inside: ClassVar[int] = 0

    def __init__(self, x: Any = None) -> None:
        super().__init__(x)
        part = sys._getframe(1).f_locals.get("part")  # set by dice.derived_rng
        self.stream = "dice" if part is None else str(part).split(":")[0]

    def _note(self, kind: str, population: Any, picked: Sequence[Any], size: int) -> None:
        if _Tracing.sink is None or _Tracing._inside:
            return
        frame: Any = sys._getframe(2)
        while frame.f_back is not None and (
            frame.f_code.co_name.startswith("<")  # a comprehension: take the function holding it
            or (
                frame.f_globals.get("__name__") == "fantasy_lore.dice"
                and frame.f_code.co_name == "sample"
            )
        ):
            frame = frame.f_back  # (DiceRoller.sample only filters: the draw is its caller's)
        module = frame.f_globals.get("__name__", "?").removeprefix("fantasy_lore.")
        pool = _Tracing.index.get(id(population), "")
        for item in picked:
            if pool:
                break
            pool = _Tracing.index.get(id(item), "")
            if not pool and isinstance(item, tuple) and item:
                pool = _Tracing.index.get(id(item[0]), "")
        where = f"{module}.{frame.f_code.co_name}"
        _Tracing.sink.append(Draw(where, kind, self.stream, pool, size))

    def _quiet(self, call: Callable[[], Any]) -> Any:
        """Run the real method; what it calls on the others is not drawn twice."""
        _Tracing._inside += 1
        try:
            return call()
        finally:
            _Tracing._inside -= 1

    def choice(self, seq: Any) -> Any:
        picked = self._quiet(lambda: super(_Tracing, self).choice(seq))
        self._note("choice", seq, [picked], len(seq))
        return picked

    def choices(
        self,
        population: Any,
        weights: Any = None,
        *,
        cum_weights: Any = None,
        k: int = 1,
    ) -> Any:
        picked = self._quiet(
            lambda: super(_Tracing, self).choices(population, weights, cum_weights=cum_weights, k=k)
        )
        self._note("choices", population, picked, len(population))
        return picked

    def sample(self, population: Any, k: int, *, counts: Any = None) -> Any:
        picked = self._quiet(lambda: super(_Tracing, self).sample(population, k, counts=counts))
        self._note("sample", population, picked, len(population))
        return picked

    def randrange(self, start: int, stop: int | None = None, step: int = 1) -> int:
        picked: int = self._quiet(lambda: super(_Tracing, self).randrange(start, stop, step))
        self._note("randrange", None, [], start if stop is None else stop - start)
        return picked

    def randint(self, a: int, b: int) -> int:
        picked: int = self._quiet(lambda: super(_Tracing, self).randint(a, b))
        self._note("randint", None, [], b - a + 1)
        return picked


class _RandomShim:
    """Stands in for the ``random`` module inside ``fantasy_lore.dice``."""

    Random = _Tracing

    def __getattr__(self, name: str) -> Any:
        return getattr(random, name)


@contextlib.contextmanager
def tracing(index: dict[int, str]) -> Iterator[None]:
    """While active, the generators made by ``fantasy_lore.dice`` note their draws in
    ``_Tracing.sink`` and ``DiceRoller.select_from_table`` notes the table it reads."""
    names = {id(v): f"tables.{k}" for k, v in vars(tables).items() if isinstance(v, list)}
    original_random, original_select = dice.random, dice.DiceRoller.select_from_table

    def select(self: dice.DiceRoller, table: list[tuple[int, Any]], roll: int) -> Any:
        if _Tracing.sink is not None:
            pool = names.get(id(table), "")
            _Tracing.sink.append(Draw("dice.select_from_table", "table", "dice", pool, len(table)))
        return original_select(self, table, roll)

    _Tracing.index = index
    dice.random = _RandomShim()  # type: ignore[assignment]
    dice.DiceRoller.select_from_table = select  # type: ignore[method-assign]
    try:
        yield
    finally:
        dice.random = original_random
        dice.DiceRoller.select_from_table = original_select  # type: ignore[method-assign]
        _Tracing.sink = None
        _Tracing.index = {}


# -- the options a settlement shows ---------------------------------------------------------------

_PRONOUNS = (
    (re.compile(r"\b(?:he|she)\b", re.I), "they"),
    (re.compile(r"\b(?:him|her|his|hers)\b", re.I), "their"),
    (re.compile(r"\b(?:himself|herself)\b", re.I), "themself"),
    (re.compile(r"\b(?:man|woman)\b", re.I), "person"),
    (re.compile(r"\b(?:men|women)\b", re.I), "people"),
)
_CAPITALS = re.compile(
    r"\b[A-Z][\w'-]*(?:\s+(?:of|the|de|del|la|el|las|los)\s+[A-Z][\w'-]*|\s+[A-Z][\w'-]*)*"
)
_SPLIT = re.compile(r"(?<=[.!?])\s+")
_HEADER = re.compile(r"^([A-Z][A-Z &'/-]+?)(?: \(.*\))?:\s*$")
_FIELD_LINE = re.compile(r"^(?:- |[A-Z][A-Za-z ]{2,24}: )")
# Sections that only list the labels of the tables: they are not told in sentences
_LABEL_SECTIONS = frozenset(
    {"COMMUNITY", "ESTABLISHMENTS", "MAJOR LANDMARKS", "GOVERNMENT BUILDINGS"}
)


class Masker:
    """Turns a text into its template: the names of the settlement become ``~``, numbers ``#``."""

    def __init__(self, s: Settlement) -> None:
        names = {
            s.name,
            *(t.town for t in s.ties),
            *(d.name for d in s.districts if d.id),
        }
        for person in s.society.people:
            names.update([person.name, *person.name.split()])
        names.update(f.surname for f in s.society.families)
        for en in [f.name.en for f in s.society.factions] + [p.name.en for p in s.notable_places]:
            names.update([en, en.removeprefix("The ")])
        ordered = sorted((n for n in names if len(n) >= 3), key=len, reverse=True)
        self._names = re.compile("|".join(map(re.escape, ordered)), re.I) if ordered else None

    def __call__(self, text: str, *, any_name: bool = False) -> str:
        """``any_name``: every capitalised word is a name (ties name people of the other town)."""
        if any_name:
            text = _CAPITALS.sub("~", text)
        if self._names is not None:
            text = self._names.sub("~", text)
        for pattern, word in _PRONOUNS:
            text = pattern.sub(word, text)
        return re.sub(r"\d+", "#", " ".join(text.split())).lower()


def sections_of(text: str) -> dict[str, list[str]]:
    """The sentences of a lore text by section (the title and the lists of labels are left out)."""
    found: dict[str, list[str]] = defaultdict(list)
    section = "INTRODUCTION"
    for number, raw in enumerate(text.split("\n")):
        line = raw.strip()
        if not line or number == 0:
            continue
        header = _HEADER.match(line)
        if header:
            section = header.group(1).strip()
        elif section not in _LABEL_SECTIONS and not _FIELD_LINE.match(line):
            line = re.sub(r"^\d+\.\s+", "", line)
            found[section].extend(part for part in _SPLIT.split(line) if part)
    return found


Extractor = Callable[[Settlement, Masker], list[str]]


@dataclass(frozen=True)
class Topic:
    """Something a reader sees, and how to read its options out of a settlement.

    ``prominence``: 3 for what everybody reads and remembers (every settlement, in the text the
    players get), 2 for a later section, the game master's pages or something only some
    settlements have, 1 for a detail or the label of a table of the book.
    """

    key: str
    label: str
    prominence: int
    extract: Extractor


def _people(get: Callable[[Person], str]) -> Extractor:
    return lambda s, m: [m(get(p)) for p in s.society.people]


def _table(name: str) -> Extractor:
    return lambda s, m: [getattr(s, name).label.lower()]


def _world_sentences(s: Settlement, m: Masker) -> list[str]:
    paragraphs = (world_paragraph(s, Language.EN), map_paragraph(s, Language.EN))
    return [m(x) for p in paragraphs for x in _SPLIT.split(p) if x]


def _hooks(about_people: bool) -> Extractor:
    return lambda s, m: [
        m(h.rumour.en) for h in s.hooks if h.key.startswith("society_") == about_people
    ]


def _topics() -> list[Topic]:
    topics = [
        Topic("name", "Settlement name", 3, lambda s, m: [s.name.lower()]),
        Topic(
            "given",
            "Given names of the people",
            2,
            lambda s, m: [p.name.split()[0].lower() for p in s.society.people],
        ),
        Topic(
            "surname",
            "Surnames of the families",
            2,
            lambda s, m: [f.surname.lower() for f in s.society.families],
        ),
        Topic("profession", "Professions", 2, _people(lambda p: p.profession.en)),
        Topic("trait", "Traits of the people", 3, _people(lambda p: p.trait.en)),
        Topic("want", "Wants of the people", 3, _people(lambda p: p.motivation.en)),
        Topic(
            "secret",
            "Secrets of the people (game master)",
            2,
            _people(lambda p: p.secret.en),
        ),
        Topic(
            "alone",
            "Why a head of family lives alone",
            1,
            lambda s, m: [m(f.note.en) for f in s.society.families if f.note.en],
        ),
        Topic(
            "faction_name",
            "Names of the factions",
            2,
            lambda s, m: [f.name.en.lower() for f in s.society.factions],
        ),
        Topic(
            "faction_goal",
            "Goals of the factions (public ones)",
            3,
            lambda s, m: [m(f.goal.en) for f in s.society.factions if f.public],
        ),
        Topic(
            "faction_method",
            "Methods of the factions (game master)",
            2,
            lambda s, m: [m(f.method.en) for f in s.society.factions],
        ),
        Topic(
            "reason_known",
            "Reasons of the known relations",
            2,
            lambda s, m: [m(r.reason.en) for r in s.society.relations if r.known],
        ),
        Topic(
            "reason_secret",
            "Reasons of the secret relations (game master)",
            2,
            lambda s, m: [m(r.reason.en) for r in s.society.relations if not r.known],
        ),
        Topic("rumour", "Rumours about the place and the world", 3, _hooks(False)),
        Topic(
            "rumour_key",
            "Rumours about the place: the template alone",
            3,
            lambda s, m: [h.key for h in s.hooks if not h.key.startswith("society_")],
        ),
        Topic("rumour_people", "Rumours about the people and factions", 3, _hooks(True)),
        Topic(
            "place_name",
            "Names of the notable places",
            3,
            lambda s, m: [p.name.en.lower() for p in s.notable_places],
        ),
        Topic(
            "place_trait",
            "Traits of the notable places",
            3,
            lambda s, m: [m(p.trait.en) for p in s.notable_places],
        ),
        Topic(
            "place_story",
            "Stories of the notable places",
            3,
            lambda s, m: [m(p.story.en) for p in s.notable_places],
        ),
        Topic(
            "district",
            "Paragraphs of the districts",
            2,
            lambda s, m: [m(p) for p in district_paragraphs(s.districts, Language.EN)],
        ),
        Topic("world", "Sentences of the world and map paragraphs", 2, _world_sentences),
        Topic(
            "tie",
            "Ties with a neighbouring town",
            2,
            lambda s, m: [m(t.text.en, any_name=True) for t in s.ties],
        ),
        Topic("tie_kind", "Kinds of tie", 2, lambda s, m: [t.kind for t in s.ties]),
        Topic(
            "tie_secret",
            "Secrets of the ties (game master)",
            1,
            lambda s, m: [m(t.secret.en, any_name=True) for t in s.ties if t.secret.en],
        ),
    ]
    for name in ("location", "age", "specialty", "leadership", "wealth", "attitude"):
        topics.append(Topic(f"table_{name}", f"Book table: {name}", 1, _table(name)))
    return topics


SECTION_PROMINENCE = {
    "INTRODUCTION": 3,
    "NOTABLE PLACES": 3,
    "PEOPLE": 3,
    "FACTIONS": 3,
    "RUMOURS": 3,
}


# -- repetition -----------------------------------------------------------------------------------


@dataclass
class Repeat:
    """How soon a reader meets a repeat, over the settlements that show a topic."""

    settlements: int = 0  # settlements that show it
    appearances: int = 0  # options shown in all of them
    distinct: int = 0
    effective: float = math.nan  # options of a pool of equally likely ones that is as varied
    median_first: float = math.nan  # settlements read until an option shows up again
    within5: float = math.nan
    within10: float = math.nan
    recycled: float = math.nan  # share of the options shown that were in the previous WINDOW


def repetition(rows: Sequence[Sequence[str]]) -> Repeat:
    """The repetition of a topic; ``rows`` holds the options of each settlement that shows it.

    From every settlement as a start, the reader goes on until one shows an option already seen
    since the start (or shows one twice); a start with no repeat inside ``HORIZON`` counts as
    ``HORIZON + 1``, and a start too near the end to tell is left out.
    """
    result = Repeat(settlements=len(rows))
    counts = Counter(option for row in rows for option in row)
    result.appearances, result.distinct = sum(counts.values()), len(counts)
    if counts:
        total = result.appearances
        result.effective = 2 ** -sum(c / total * math.log2(c / total) for c in counts.values())
    firsts: list[int] = []
    for start in range(len(rows)):
        seen: set[str] = set()
        first = 0
        for step, row in enumerate(rows[start : start + HORIZON], 1):
            unique = set(row)
            if len(unique) < len(row) or unique & seen:
                first = step
                break
            seen |= unique
        if first:
            firsts.append(first)
        elif start + HORIZON <= len(rows):
            firsts.append(HORIZON + 1)
    if firsts:
        result.median_first = float(statistics.median(firsts))
        result.within5 = sum(f <= 5 for f in firsts) / len(firsts)
        result.within10 = sum(f <= 10 for f in firsts) / len(firsts)
    shown = again = 0
    for number in range(WINDOW, len(rows)):
        window = {o for earlier in rows[number - WINDOW : number] for o in earlier}
        shown += len(rows[number])
        again += sum(o in window for o in rows[number])
    if shown:
        result.recycled = again / shown
    return result


# -- a run -----------------------------------------------------------------------------------------


@dataclass
class SiteStats:
    """What one place of the code draws, over a run."""

    settlements: int = 0
    draws: int = 0
    sizes: Counter[int] = field(default_factory=Counter)


@dataclass
class Run:
    """The settlements of a run, read in order."""

    label: str
    settlements: int = 0
    sites: dict[Site, SiteStats] = field(default_factory=dict)
    options: dict[str, list[list[str]]] = field(default_factory=lambda: defaultdict(list))


def observe(run: Run, settlement: Settlement, draws: list[Draw], topics: list[Topic]) -> None:
    """Add a settlement and what it drew to a run."""
    run.settlements += 1
    per_site: dict[Site, list[int]] = defaultdict(list)
    for d in draws:
        per_site[(d.where, d.kind, d.stream, d.pool)].append(d.size)
    for site, sizes in per_site.items():
        stats = run.sites.setdefault(site, SiteStats())
        stats.settlements += 1
        stats.draws += len(sizes)
        stats.sizes.update(sizes)
    masker = Masker(settlement)
    found = {t.key: t.extract(settlement, masker) for t in topics}
    for section, sentences in sections_of(lore_text(settlement, Language.EN)).items():
        found[f"sentences:{section}"] = [masker(x) for x in sentences]
    for key, values in found.items():
        if values:
            run.options[key].append(values)


def generate_traced(generator: EnclaveGenerator, **kwargs: Any) -> tuple[Settlement, list[Draw]]:
    """A settlement and the draws it made (inside ``tracing``)."""
    draws: list[Draw] = []
    _Tracing.sink = draws
    try:
        return generator.generate_settlement(**kwargs), draws
    finally:
        _Tracing.sink = None


def run_mixed(count: int, seed: int, types: Sequence[SettlementType]) -> Run:
    """``count`` settlements of the given types (picked by a generator with a fixed seed)."""
    run = Run(f"{count} settlements of {', '.join(t.value for t in types)}; seeds from {seed}")
    topics, picker, generator = _topics(), random.Random(0), EnclaveGenerator()
    with tracing(pool_index()):
        for i in range(count):
            kind = picker.choice(list(types))
            settlement, draws = generate_traced(generator, settlement_type=kind, seed=seed + i)
            observe(run, settlement, draws, topics)
    return run


def run_profiles(folder: Path) -> Run:
    """Every profile of ``folder`` by burg id, with the ties of the whole set (read only)."""
    paths = sorted(folder.glob("*.json"), key=lambda p: (int(p.name.split("-")[0]), p.name))
    profiles = {}
    for number, path in enumerate(paths):
        profile = load_city_profile(path)
        world = profile.world
        profiles[world.id if world and world.id is not None else number] = profile
    plan = make_plan(
        [
            PlanEntry(i, p.seed, tuple(b.id for b in p.world.nearby) if p.world else ())
            for i, p in profiles.items()
        ]
    )
    run = Run(f"{len(profiles)} profiles of {folder.name}")
    topics, generator = _topics(), EnclaveGenerator()
    towns: dict[int, Town] = {
        i: make_town(generator.generate_settlement(profile=p), i, plan) for i, p in profiles.items()
    }
    with tracing(pool_index()):
        for i, profile in profiles.items():
            settlement, draws = generate_traced(generator, profile=profile)
            settlement.ties = ties_of(towns[i], towns, plan)
            observe(run, settlement, draws, topics)
    return run


# -- the pools -------------------------------------------------------------------------------------

Entries = dict[str, tuple[list[str], list[str]]]  # key -> (English options, Spanish options)


def _texts(
    options: Iterable[Sequence[Any]], en: int = 0, es: int = 1
) -> tuple[list[str], list[str]]:
    rows = list(options)
    return (
        [str(getattr(r[en], "en", r[en])) for r in rows],
        [str(getattr(r[es], "es", r[es])) for r in rows],
    )


def _key(key: Any) -> str:
    return "/".join(map(str, key)) if isinstance(key, tuple) else str(key)


@dataclass(frozen=True)
class Pool:
    """A list of options that the lore draws from."""

    module: str
    attr: str  # the constant; for "lists" the English one (its _ES twin is read too)
    how: str  # how an option is chosen
    filters: str  # what limits the options for one settlement
    shape: str = "pairs"  # pairs, keyed, strings, lists, hooks or wordings
    en: int = 0  # position of the English text in an option
    es: int = 1  # position of the Spanish text

    def entries(self) -> Entries:
        """The options by key: ``all`` for a pool with no key."""
        module = importlib.import_module(f"fantasy_lore.{self.module}")
        value = getattr(module, self.attr)
        if self.shape == "pairs":
            return {"all": _texts(value, self.en, self.es)}
        if self.shape == "keyed":
            return {_key(k): _texts(v, self.en, self.es) for k, v in value.items()}
        if self.shape == "strings":
            return {"all": (list(value), list(value))}
        if self.shape == "lists":
            return {
                "all": (
                    list(value),
                    list(getattr(module, self.attr.replace("_EN", "_ES"))),
                )
            }
        if self.shape == "hooks":
            return {t.key: _texts([v.rumour for v in t.variants]) for t in value}
        return {k: _texts([(w.en[0], w.es[0]) for w in v]) for k, v in value.items()}


def pools() -> list[Pool]:
    """The pools of the lore (``docs/LORE_VARIANTS.md`` says what each is and where it shows)."""
    soc = "society stream; not used before in this settlement"
    role = soc + "; half the draws take the role's"
    own = "own stream"
    # the frames are counted: in versions 1 to 8 by position in the list, from version 9 on by
    # position in an order of the settlement and the slot (``content.framed``), with no stream
    order = " (version 9: in the settlement's own order)"
    return [
        Pool("society_traits", "TRAITS", soc, "any person"),
        Pool("society_traits", "ROLE_TRAITS", role, "role of the person", "keyed"),
        Pool("society_wants", "MOTIVATIONS", soc, "any person"),
        Pool("society_wants", "ROLE_MOTIVATIONS", role, "role of the person", "keyed"),
        Pool("society_wants", "SECRETS", soc, "what the person may not have"),
        Pool("society_wants", "ROLE_SECRETS", role, "role of the person", "keyed"),
        Pool(
            "society_family",
            "ALONE_REASONS",
            "society stream",
            "age of the head",
            "pairs",
            2,
            2,
        ),
        Pool(
            "society_family",
            "FEMININE",
            "society stream; not repeated",
            "gender",
            "strings",
        ),
        Pool(
            "society_family",
            "MASCULINE",
            "society stream; not repeated",
            "gender",
            "strings",
        ),
        Pool(
            "society_family",
            "SURNAMES",
            "society stream; not repeated",
            "none",
            "strings",
        ),
        Pool(
            "faction_names",
            "NAMES",
            "factions stream",
            "kind; not used; not a place name",
            "keyed",
        ),
        Pool(
            "faction_goals",
            "GOALS",
            "factions stream",
            "kind; public ones if public; map",
            "keyed",
            1,
            2,
        ),
        Pool("faction_goals", "METHODS", "factions stream", "kind; map", "keyed"),
        Pool(
            "relation_reasons",
            "REASONS",
            "factions stream",
            "kind of bond and its two ends",
            "keyed",
        ),
        Pool(
            "hooks",
            "CATALOG",
            "hooks stream: template by weight, then variant",
            "type, fields, places, map",
            "hooks",
        ),
        Pool(
            "hook_society_catalog",
            "TEMPLATES",
            "society-hooks stream",
            "people, factions, relations",
            "hooks",
        ),
        Pool(
            "places_names",
            "NAMES",
            f"{own} 'places'",
            "family; not used; no shared word",
            "keyed",
        ),
        Pool("places_text", "TRAITS", f"{own} 'places'", "family of the place", "keyed"),
        Pool("places_text", "STORIES", f"{own} 'places'", "family of the place", "keyed"),
        Pool(
            "district_lore",
            "BODIES",
            "counted: first unused",
            "kind and wealth of the district",
            "keyed",
        ),
        Pool("places", "OPENING_EN", f"counted: place number{order}", "kind of place", "lists"),
        Pool(
            "places",
            "NAMED_OPENING_EN",
            f"counted: place number{order}",
            "temples and shrines",
            "lists",
        ),
        Pool("places", "WHERE_EN", f"counted: place number{order}", "has a district", "lists"),
        Pool("society_lore", "OPENINGS_EN", f"counted: person number{order}", "none", "lists"),
        Pool("society_lore", "TRAIT_EN", f"counted: person number{order}", "none", "lists"),
        Pool("society_lore", "WANT_EN", f"counted: person number{order}", "none", "lists"),
        Pool(
            "society_lore",
            "HOME_EN",
            f"counted: person number{order}",
            "has a household",
            "lists",
        ),
        Pool(
            "faction_lore",
            "OPENINGS_EN",
            f"counted: faction number{order}",
            "none",
            "lists",
        ),
        Pool("faction_lore", "GOAL_EN", f"counted: faction number{order}", "none", "lists"),
        Pool(
            "faction_lore", "MEMBERS_EN", f"counted: faction number{order}", "has members", "lists"
        ),
        Pool("society_lore", "ALONE_EN", f"counted: person number{order}", "lives alone", "lists"),
        Pool("places", "STAND_EN", f"counted: district number{order}", "has a place", "lists"),
        Pool("places", "ALSO_EN", f"counted: district number{order}", "has two places", "lists"),
        Pool(
            "world_ties_text",
            "WORDINGS",
            f"{own} per pair of towns",
            "kind of tie; some need states",
            "wordings",
        ),
        Pool(
            "world_ties_text",
            "SECRETS",
            f"{own} per pair of towns",
            "kind of tie",
            "wordings",
        ),
        Pool("names", "STEMS", f"{own} 'names:<type>'", "type and location", "strings"),
        Pool(
            "names",
            "NEUTRAL_PREFIXES",
            f"{own} 'names:<type>'",
            "type and location",
            "strings",
        ),
    ]


def describe(pool: Pool) -> dict[str, Any]:
    """Counts of a pool: distinct English and Spanish options, keys and options per key."""
    entries = pool.entries()
    sizes = sorted(len(en) for en, _ in entries.values())
    return {
        "pool": f"{pool.module}.{pool.attr}",
        "how": pool.how,
        "filters": pool.filters,
        "en": len({s for en, _ in entries.values() for s in en}),
        "es": len({s for _, es in entries.values() for s in es}),
        "keys": len(entries),
        "per_key": [sizes[0], statistics.median(sizes), sizes[-1]],
    }


def dice_tables() -> dict[str, int]:
    """The dice tables of the book (lists of ``(top roll, value)``) and their options."""
    return {
        k: len(v)
        for k, v in vars(tables).items()
        if isinstance(v, list) and v and isinstance(v[0], tuple) and isinstance(v[0][0], int)
    }


# -- the report ------------------------------------------------------------------------------------


def _pct(value: float) -> str:
    return "-" if math.isnan(value) else f"{value:.0%}"


def _num(value: float) -> str:
    return "-" if math.isnan(value) else f"{value:g}"


def repeat_rows(run: Run) -> list[tuple[str, int, Repeat]]:
    """(topic, prominence, repetition), the most recycled and prominent first."""
    known = {t.key: (t.label, t.prominence) for t in _topics()}
    rows = []
    for key, options in run.options.items():
        section = key.removeprefix("sentences:")
        label, prominence = known.get(
            key,
            (
                f"Sentences of {section.capitalize()}",
                SECTION_PROMINENCE.get(section, 2),
            ),
        )
        rows.append((label, prominence, repetition(options)))
    rows.sort(
        key=lambda r: (
            -r[1] * (0 if math.isnan(r[2].recycled) else r[2].recycled),
            r[0],
        )
    )
    return rows


def report(run: Run) -> str:
    """The three tables, in Markdown."""
    out = [f"# Lore variants: {run.label}", "", "## Pools", ""]
    out += [
        "| Pool | EN | ES | Keys | Per key (min/median/max) | Chosen how | Filter |",
        "|---|---:|---:|---:|---|---|---|",
    ]
    for entry in pools():
        d = describe(entry)
        low, mid, high = d["per_key"]
        out.append(
            f"| {d['pool']} | {d['en']} | {d['es']} | {d['keys']} | {low}/{mid:g}/{high}"
            f" | {d['how']} | {d['filters']} |"
        )
    book = dice_tables()
    out += [
        "",
        f"Dice tables of `tables.py`: {len(book)} tables, {sum(book.values())} entries.",
        "",
    ]
    out += [
        "## Draws of the run",
        "",
        "| Where | Kind | Stream | Pool | Settlements | Draws each | Size (min/median/max) |",
        "|---|---|---|---|---:|---:|---|",
    ]
    ordered = sorted(run.sites.items(), key=lambda kv: (kv[0][2], kv[0][0], kv[0][1], kv[0][3]))
    for (where, kind, stream, pool), stats in ordered:
        sizes = sorted(stats.sizes.elements())
        out.append(
            f"| {where} | {kind} | {stream} | {pool or '-'} | {stats.settlements / run.settlements:.0%}"
            f" | {stats.draws / stats.settlements:.1f} | {sizes[0]}/{statistics.median(sizes):g}/{sizes[-1]} |"
        )
    out += [
        "",
        "## Repetition",
        "",
        f"The settlements are read in order; only those that show the topic count (a reader is followed for {HORIZON} at most).",
        "",
        "| Topic | Prom. | Shown in | Options each | Distinct | Effective | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for label, prominence, r in repeat_rows(run):
        out.append(
            f"| {label} | {prominence} | {r.settlements / run.settlements:.0%}"
            f" | {r.appearances / max(r.settlements, 1):.1f} | {r.distinct} | {r.effective:.0f}"
            f" | {_num(r.median_first)} | {_pct(r.within5)} | {_pct(r.within10)} | {_pct(r.recycled)} |"
        )
    return "\n".join(out) + "\n"


def as_data(run: Run) -> dict[str, Any]:
    """The same numbers as plain data."""
    return {
        "run": run.label,
        "settlements": run.settlements,
        "pools": [describe(p) for p in pools()],
        "dice_tables": dice_tables(),
        "draws": [
            {
                "where": where,
                "kind": kind,
                "stream": stream,
                "pool": pool,
                "settlements": stats.settlements,
                "draws": stats.draws,
                "sizes": dict(sorted(stats.sizes.items())),
            }
            for (where, kind, stream, pool), stats in sorted(run.sites.items())
        ],
        "repetition": [
            {"topic": topic, "prominence": prominence, **dataclasses.asdict(r)}
            for topic, prominence, r in repeat_rows(run)
        ],
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("--count", type=int, default=3000, help="settlements to generate")
    parser.add_argument("--seed", type=int, default=1, help="seed of the first settlement")
    parser.add_argument(
        "--type",
        action="append",
        choices=[t.value for t in SettlementType],
        help="only this type (repeat the option for several)",
    )
    parser.add_argument("--profiles", type=Path, help="a folder of profiles, instead of --count")
    parser.add_argument("--json", type=Path, help="also write the numbers to this file")
    parser.add_argument(
        "--content",
        type=int,
        default=None,
        help="content version of every settlement (default: the latest)",
    )
    args = parser.parse_args(argv)
    with using_content(check_content(args.content)):
        if args.profiles is not None:
            run = run_profiles(args.profiles)
        else:
            types = [SettlementType(t) for t in args.type] if args.type else list(SettlementType)
            run = run_mixed(args.count, args.seed, types)
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    print(report(run))
    if args.json is not None:
        args.json.write_text(
            json.dumps(as_data(run), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
