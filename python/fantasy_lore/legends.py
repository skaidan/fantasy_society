"""Local legends (content version 19): the choice, the words and the sections.

From version 19 every notable place of a settlement has a legend: what happened there, what people
say about it now and, for the game master, what is really so. A legend is a *skeleton* of six
independent pieces (origin, actor, object, outcome, saying, truth) written as bilingual templates
with conditions (``legend_pieces``, ``legend_pieces_a`` to ``_c``); this module reads what the
finished settlement is, picks the skeleton of each place, writes it and builds the sections.
``docs/LOCAL_LEGENDS.md`` tells the design and the guarantee of low repetition.

The choice runs after everything else is final (the society, the places, the festivals) and uses
no random stream that another part reads: the skeleton of a slot is a pure function of the key of
its world (or of the settlement, standing alone) and of the slot (``legend_space``), so a version
before 19 never gets here and no older draw moves.
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from functools import lru_cache

from . import legend_pieces_a, legend_pieces_b, legend_pieces_c
from . import legend_space as space
from .content import settlement_key, stable_pick, using_content, visible
from .dice import derived_rng
from .faction_agreement import agreed, grammar
from .festivals import Environment, environment
from .hook_notable import place_slots
from .i18n import (
    LANGUAGES,
    Language,
    LocalizedText,
    contract_es,
    euphony_es,
    upper_first,
    with_article_es,
)
from .legend_pieces import TABLES, Piece, parse_pieces
from .models import Legend, NotablePlace, Settlement
from .places import family_of
from .report import Item, Items, Section
from .world_info import using_towns_of

FROM = 19  # the first content version that has legends
PLACE_SLOTS = 6  # the most notable places of a settlement (a capital): slots of a burg
WANDER_SHARE = 0.03  # at most this share of the burgs of a world tell a wandering legend

HEADING = {Language.EN: "LOCAL LEGENDS", Language.ES: "LEYENDAS LOCALES"}
TRUTH_HEADING = {Language.EN: "LEGEND TRUTHS", Language.ES: "VERDAD DE LAS LEYENDAS"}
TRUTH_NOTE = {
    Language.EN: "what is really behind the local legends",
    Language.ES: "lo que hay de verdad tras las leyendas locales",
}
SAYS = {Language.EN: "Told today:", Language.ES: "Hoy se dice:"}
ALSO = {
    Language.EN: "They tell the same story in {name}.",
    Language.ES: "También la cuentan en {name}.",
}

ORIGINS: list[Piece] = parse_pieces(FROM, "origin", legend_pieces_a.ORIGINS)
ACTORS: list[Piece] = parse_pieces(FROM, "actor", legend_pieces_a.ACTORS)
OBJECTS: list[Piece] = parse_pieces(FROM, "object", legend_pieces_b.OBJECTS)
OUTCOMES: list[Piece] = parse_pieces(FROM, "outcome", legend_pieces_b.OUTCOMES)
SAYINGS: list[Piece] = parse_pieces(FROM, "saying", legend_pieces_c.SAYINGS)
TRUTHS: list[Piece] = parse_pieces(FROM, "truth", legend_pieces_c.TRUTHS)
POOLS: tuple[list[Piece], ...] = (ORIGINS, ACTORS, OBJECTS, OUTCOMES, SAYINGS, TRUTHS)

# What the full volume of the design holds (``docs/LOCAL_LEGENDS.md``)
TARGETS = (50, 30, 60, 30, 40, 25)

_SLOT = re.compile(r"<([a-z_0-9]+)>")
_ARTICLES = ("the", "el", "la", "los", "las")
_SENTENCE_END = re.compile(r"(?<=[.!?]) ")

# The world a settlement belongs to, as (its key, the id of the burg); set around a whole-world run
_world: ContextVar[tuple[str, int] | None] = ContextVar("fantasy_lore_legend_world", default=None)


@contextmanager
def using_world(key: str | None, burg: int = 0) -> Iterator[None]:
    """The legends of the settlement made inside the block are those of burg ``burg`` of the world
    with this key: their slots are the burg's and no two legends of the world share a skeleton
    (``None``: a settlement standing alone)."""
    token = _world.set(None if key is None else (key, burg))
    try:
        yield
    finally:
        _world.reset(token)


def world_key(burgs: Sequence[tuple[int, int]]) -> str:
    """The key of a world from its burgs as ``(id, seed)``: the lowest id and its seed, so a run
    of one state and the whole world are one world."""
    low = min(burgs)
    return f"world:{low[0]}:{low[1]}"


# -- the pools -----------------------------------------------------------------------------------


def pools(version: int) -> tuple[Sequence[Piece], ...]:
    """The pieces each table holds for a content version, in the order of ``TABLES``."""
    return tuple(visible(pool, version) for pool in POOLS)


def sizes(version: int) -> tuple[int, ...]:
    return tuple(len(pool) for pool in pools(version))


def combinations(version: int | None = None) -> int:
    """How many skeletons the tables hold (before conditions and before names)."""
    from .content import current  # noqa: PLC0415

    return space.total(sizes(current() if version is None else version))


# -- what a place is -----------------------------------------------------------------------------

FOES = ("Enemy", "Rival", "Suspicion")


@dataclass(frozen=True)
class Base:
    """What a legend reads of its settlement."""

    tokens: frozenset[str]
    env: Environment
    public: tuple  # the public factions, strongest first
    hidden: tuple


def base_of(s: Settlement) -> Base:
    env = environment(s)
    tokens = set(env.tags)
    if env.deity:
        tokens.add("deity")
    public = tuple(sorted((f for f in s.society.factions if f.public), key=_by_power))
    hidden = tuple(sorted((f for f in s.society.factions if not f.public), key=_by_power))
    tokens.update(f"fac:{f.kind}" for f in public)
    tokens.update(f"hid:{f.kind}" for f in hidden)
    tokens.update(f"role:{role}" for role in env.people)
    if public:
        tokens.add("pubfac")
    if hidden:
        tokens.add("hidfac")
    world = s.world
    if world is not None:
        if any(n.relation in FOES for n in world.neighbours):
            tokens.add("foe")
        if world.sheet is not None and world.sheet.events:
            tokens.add("battle")
    return Base(frozenset(tokens), env, public, hidden)


def _by_power(f) -> tuple[int, str]:
    return (-f.influence, f.id)


def place_tokens(base: Base, place: NotablePlace) -> frozenset[str]:
    """The tokens true of a legend of ``place``: the settlement's and the place's own."""
    return base.tokens | {f"place:{family_of(place.kind)}", f"group:{place.group}"}


def fits(piece: Piece, tokens: frozenset[str]) -> bool:
    """Whether a piece fits where the tokens are true."""
    if any(t in tokens for t in piece.avoid):
        return False
    return all(any(t in tokens for t in group) for group in piece.need)


def cross_tokens(chosen: Sequence[Piece]) -> frozenset[str]:
    """``table:tag`` for every tag of every chosen piece: what the pieces say about each other."""
    return frozenset(f"{TABLES[i]}:{tag}" for i, piece in enumerate(chosen) for tag in piece.tags)


def _crosses(piece: Piece) -> bool:
    """Whether the piece reads the pieces chosen in the other tables (a ``table:tag`` token)."""
    tokens = [t for group in piece.need for t in group] + list(piece.avoid)
    return any(t.partition(":")[0] in TABLES for t in tokens)


@lru_cache(maxsize=512)
def static_fits(tokens: frozenset[str], version: int) -> tuple[tuple[bool | None, ...], ...]:
    """For each table and each piece, whether it fits ``tokens``: ``None`` for a piece that reads
    the other pieces (it is judged once the skeleton is known)."""
    return tuple(
        tuple(None if _crosses(piece) else fits(piece, tokens) for piece in pool)
        for pool in pools(version)
    )


def violations(chosen: Sequence[Piece], tokens: frozenset[str]) -> int:
    """How many of the six pieces do not fit the place and the other pieces."""
    everything = tokens | cross_tokens(chosen)
    return sum(1 for piece in chosen if not fits(piece, everything))


# -- the choice ----------------------------------------------------------------------------------

PROBES = 48  # the draws of a lane before it is read from the start


def _seed(key: str, version: int) -> int:
    return int.from_bytes(hashlib.sha256(f"legend:{key}:{version}".encode()).digest()[:8], "big")


def choose(
    key: str,
    slot: int,
    tokens: frozenset[str],
    version: int,
    used: frozenset[tuple[int, int]] = frozenset(),
) -> tuple[int, ...]:
    """The positions of the six pieces of the legend of ``slot`` in the world ``key``.

    A lane of the space belongs to the slot (see ``legend_space``); the stream of the slot draws
    inside it until a skeleton whose six pieces fit the place comes up, then reads the whole lane
    for one. A lane with none (the tables are too small for the place) gives the skeleton with
    the fewest pieces that do not fit. ``used`` holds the pieces (table, position) that the other
    legends of the same settlement already use: a piece used again counts as one that does not
    fit, so the legends of one place seldom share a piece (they never share a skeleton).
    """
    lengths = pools(version)
    shape = tuple(len(p) for p in lengths)
    seed = _seed(key, version)
    count = space.lane_size(slot, space.total(shape))
    if count < 1:
        raise ValueError("the tables are too small for the number of slots")
    rng = derived_rng(seed, f"slot:{slot}")

    static = static_fits(tokens, version)

    def badness(digits: Sequence[int], stop: bool = False) -> int:
        """Pieces that do not fit or are used again (``stop``: give up at the first one)."""
        bad = 0
        reading = False
        for i, d in enumerate(digits):
            ok = static[i][d]
            if ok is None:
                reading = True
            elif not ok:
                bad += 1
            if (i, d) in used:
                bad += 1
            if stop and bad:
                return bad
        if reading:
            chosen = [lengths[i][d] for i, d in enumerate(digits)]
            everything = tokens | cross_tokens(chosen)
            bad += sum(
                1
                for i, d in enumerate(digits)
                if static[i][d] is None and not fits(chosen[i], everything)
            )
        return bad

    for _ in range(PROBES):
        digits = space.in_lane(slot, rng.randrange(count), shape, seed)
        if badness(digits, stop=True) == 0:
            return digits
    best: tuple[int, tuple[int, ...]] | None = None
    start = rng.randrange(count)
    for step in range(count):
        digits = space.in_lane(slot, (start + step) % count, shape, seed)
        bad = badness(digits)
        if bad == 0:
            return digits
        if best is None or bad < best[0]:
            best = (bad, digits)
    assert best is not None
    return best[1]


def slot_of(s: Settlement, index: int) -> tuple[str, int]:
    """The key of the world of a settlement and the slot of the legend of place ``index``."""
    world = _world.get()
    if world is not None:
        return world[0], (world[1] * PLACE_SLOTS + index) % space.LANES
    return settlement_key(s), index


def build_legends(s: Settlement) -> list[Legend]:
    """The legends of a finished settlement (version 19 and later), one for each notable place."""
    with using_content(s.content), using_towns_of(s):
        base = base_of(s)
        legends = []
        used: set[tuple[int, int]] = set()
        tables = pools(s.content)
        for index, place in enumerate(s.notable_places):
            key, slot = slot_of(s, index)
            digits = choose(key, slot, place_tokens(base, place), s.content, frozenset(used))
            used.update(enumerate(digits))
            chosen = [tables[i][d] for i, d in enumerate(digits)]
            legends.append(write_legend(s, base, index, chosen))
        return legends


# -- the wandering legends -----------------------------------------------------------------------


@dataclass(frozen=True)
class WanderEntry:
    """What the wandering of a burg needs of its profile: its id, its state and its nearby burgs."""

    id: int
    state: str | None
    nearby: tuple[int, ...]


def wanderers(key: str, entries: Sequence[WanderEntry]) -> dict[int, tuple[int, ...]]:
    """The burgs of a world that tell a wandering legend, each with the burgs it may have the
    story from (same state first, then the nearest first).

    At most ``WANDER_SHARE`` of the burgs, and every burg has a legend at least (it has a notable
    place), so at most that share of the legends of the world is a wandering one. A burg never
    takes a story from another that wanders. The choice reads the profiles alone.
    """
    count = int(len(entries) * WANDER_SHARE)
    by_id = {e.id: e for e in entries}

    def rank(e: WanderEntry) -> bytes:
        return hashlib.sha256(f"{key}:wander:{e.id}".encode()).digest()

    chosen = sorted(entries, key=rank)[:count]
    taken = {e.id for e in chosen}
    found: dict[int, tuple[int, ...]] = {}
    for e in chosen:
        sources = [i for i in e.nearby if i in by_id and i != e.id and i not in taken]
        sources.sort(key=lambda i: by_id[i].state != e.state)  # stable: nearest first
        if sources:
            found[e.id] = tuple(sources)
    return found


def wander(s: Settlement, sources: Sequence[tuple[str, Sequence[Sequence[str]]]]) -> Legend | None:
    """Give ``s`` a wandering legend: the first story of the first source (its name and its
    skeletons, in order of preference) that fits one of its places replaces the legend of that
    place, which then says where else it is told. ``None`` when nothing fits."""
    if not s.legends:
        return None
    with using_content(s.content), using_towns_of(s):
        base = base_of(s)
        tables = pools(s.content)
        by_key = [{p.key: p for p in pool} for pool in tables]
        mine = {tuple(legend.skeleton) for legend in s.legends}
        for name, skeletons in sources:
            for skeleton in skeletons:
                if tuple(skeleton) in mine or len(skeleton) != len(TABLES):
                    continue
                chosen = [by_key[i].get(k) for i, k in enumerate(skeleton)]
                if any(piece is None for piece in chosen):
                    continue
                for index, place in enumerate(s.notable_places):
                    if violations(chosen, place_tokens(base, place)) == 0:  # type: ignore[arg-type]
                        legend = write_legend(s, base, index, chosen)  # type: ignore[arg-type]
                        legend.also = name
                        s.legends[index] = legend
                        return legend
    return None


# -- the words -----------------------------------------------------------------------------------


def _lower_article(name: str) -> str:
    """A name inside a sentence: its leading article in lower case ("The Anvil" -> "the Anvil")."""
    first, _, rest = name.partition(" ")
    return f"{first.lower()} {rest}" if rest and first.lower() in _ARTICLES else name


def _faction_slots(prefix: str, faction, language: Language) -> dict[str, str]:
    name = _lower_article(faction.name.get(language))
    slots = {prefix: faction.name.get(language), f"{prefix}_l": name}
    if language is Language.ES:
        slots[f"{prefix}_de"] = with_article_es("de", name)
        slots[f"{prefix}_a"] = with_article_es("a", name)
    return slots


def _slots(s: Settlement, base: Base, index: int, language: Language) -> dict[str, str]:
    """The names a text of the legend of place ``index`` may use, in one language."""
    place = s.notable_places[index]
    key = f"{settlement_key(s)}/legend/{index}"
    shown = _lower_article(place_slots(place)[language]["place"])
    slots = {"town": s.name, "place": shown}
    if language is Language.ES:
        slots.update(
            place_de=with_article_es("de", shown),
            place_a=with_article_es("a", shown),
            place_en=f"en {shown}",
        )
    adults = sorted((p for p in s.society.people if p.age >= 18), key=lambda p: p.id)
    if adults:
        first = stable_pick(adults, f"{key}/person")
        rest = [p for p in adults if p.id != first.id] or adults
        slots["person"] = first.name
        slots["person2"] = stable_pick(rest, f"{key}/person2").name
    rulers = base.env.people.get("ruler")
    if rulers:
        slots["ruler"] = rulers[0].name
    if base.env.deity:
        slots["deity"] = base.env.deity
    if base.public:
        slots.update(_faction_slots("fac", stable_pick(base.public, f"{key}/faction"), language))
    if base.hidden:
        slots.update(_faction_slots("hid", stable_pick(base.hidden, f"{key}/hidden"), language))
    return slots


def _grammars(s: Settlement, base: Base, index: int) -> dict[str, str]:
    """The Spanish gender and number of the place and of the factions of a legend."""
    place = s.notable_places[index]
    key = f"{settlement_key(s)}/legend/{index}"
    grammars = {"p": grammar(_lower_article(place_slots(place)[Language.ES]["place"]))}
    if base.public:
        grammars["f"] = grammar(stable_pick(base.public, f"{key}/faction").name.es)
    if base.hidden:
        grammars["h"] = grammar(stable_pick(base.hidden, f"{key}/hidden").name.es)
    return grammars


def _fill(text: str, slots: dict[str, str], grammars: dict[str, str], language: Language) -> str:
    """A text with its Spanish marks read and its slots written in."""
    if language is Language.ES:
        text = agreed(text, grammars)
    text = _SLOT.sub(lambda m: slots.get(m.group(1), m.group(0)), text)
    return euphony_es(contract_es(text)) if language is Language.ES else text


def _sentences(text: str) -> str:
    """``text`` with a capital letter at the start of every sentence."""
    return " ".join(upper_first(part) for part in _SENTENCE_END.split(text))


def write_legend(s: Settlement, base: Base, index: int, chosen: Sequence[Piece]) -> Legend:
    """The legend of place ``index`` written from its six pieces, in both languages."""
    origin, actor, thing, outcome, saying, truth = chosen
    grammars = _grammars(s, base, index)
    out: dict[str, dict[Language, str]] = {"text": {}, "saying": {}, "truth": {}}
    for language in LANGUAGES:
        i = 0 if language is Language.EN else 1
        slots = _slots(s, base, index, language)
        grammars_now = dict(grammars)
        if actor.grammar == "fac":
            grammars_now["w"] = grammars.get("f", "ms")
        else:
            grammars_now["w"] = actor.grammar
        who = _fill(actor.text[i], slots, grammars_now, language)
        slots["who"] = who
        if language is Language.ES:
            slots["who_de"] = with_article_es("de", who)
            slots["who_a"] = with_article_es("a", who)
        if actor.gm is not None:
            real = _fill(actor.gm[i], slots, grammars_now, language)
            grammars_now["g"] = grammars.get("h", "ms")
        else:
            real = who
            grammars_now["g"] = grammars_now["w"]
        slots["who_gm"] = real
        out["text"][language] = " ".join(
            _sentences(_fill(piece.text[i], slots, grammars_now, language))
            for piece in (origin, thing, outcome)
        )
        out["saying"][language] = _sentences(_fill(saying.text[i], slots, grammars_now, language))
        out["truth"][language] = _sentences(_fill(truth.text[i], slots, grammars_now, language))
    return Legend(
        place=index,
        skeleton=[piece.key for piece in chosen],
        text=LocalizedText(out["text"][Language.EN], out["text"][Language.ES]),
        saying=LocalizedText(out["saying"][Language.EN], out["saying"][Language.ES]),
        truth=LocalizedText(out["truth"][Language.EN], out["truth"][Language.ES]),
    )


# -- the words of the sections -------------------------------------------------------------------


def legend_story(legend: Legend, language: Language) -> str:
    """What happened, and where else it is told when the legend wanders."""
    story = legend.text.get(language)
    if legend.also:
        story += " " + ALSO[language].format(name=legend.also)
    return story


def legend_of(s: Settlement, index: int) -> Legend | None:
    """The legend of notable place ``index``, if it has one."""
    return next((legend for legend in s.legends if legend.place == index), None)


def legends_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report: a place and its legend, with what people say now (the
    truth is in the game master's part)."""
    if not s.legends:
        return None
    items = []
    for legend in s.legends:
        place = s.notable_places[legend.place]
        items.append(
            Item(
                place.name.get(language),
                (legend_story(legend, language), f"{SAYS[language]} {legend.saying.get(language)}"),
            )
        )
    return Section(HEADING[language], (Items(tuple(items)),))


def legends_master(s: Settlement, language: Language) -> str:
    """The truths behind the legends, for the game master; nothing without legends."""
    if not s.legends:
        return ""
    lines = [
        f"- {s.notable_places[legend.place].name.get(language)}: {legend.truth.get(language)}"
        for legend in s.legends
    ]
    return f"{TRUTH_HEADING[language]}:\n" + "\n".join(lines)


def skeleton_pieces(skeleton: Sequence[str], version: int) -> list[Piece]:
    """The pieces of a skeleton of keys (an error for a key the version does not hold)."""
    tables = pools(version)
    by_key = [{p.key: p for p in pool} for pool in tables]
    return [by_key[i][k] for i, k in enumerate(skeleton)]
