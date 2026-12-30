"""Ties between neighbouring settlements: people and factions that exist in both.

A whole-world run (``world_run``) generates every settlement exactly as it would alone (pass 1)
and then adds ties between neighbouring pairs (pass 2). Nothing here changes a settlement that is
generated alone, and no draw is taken from a stream the settlements use: each unordered pair of
towns has one stream of its own, ``derived_rng`` seeded with both seeds and both ids, so the same
pair gets the same ties whichever other towns are in the run.

The plan (``make_plan``) says which pairs are neighbours and how many ties each may have. It is
made from the profiles alone, never from what was generated, so a run of one state and a run of the
whole world agree. A pair has one or two ties and a town at most ``MAX_PER_TOWN``.

A tie is told in both towns, from each side, with the right names and gender (see
``world_ties_text``). Nothing it says contradicts the facts of the people: the ages decide who can
be a cousin, an uncle or a master, the words of the traits and secrets rule out a letter, a debt or
a betrothal as they do for the relations of a settlement, and a person who can only have one
(a betrothal, a place of birth, a master) has it with one town only. What is for the game master
(``Tie.secret``) is never part of the public text.
"""

import hashlib
import random
import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

from .content import visible
from .dice import derived_rng
from .faction_agreement import grammar, said
from .i18n import Language, LocalizedText, euphony_es, using_towns, with_article_es
from .models import Faction, Family, Person, Settlement, Tie
from .relation_render import allows
from .society import ILLITERATE, agree
from .society_family import STANDING_RANK
from .society_relations import ADULT, theme_of
from .world_info import ProfileWorld
from .world_ties_text import COLOURS, SECRETS, WORDINGS, Wording

MAX_PER_TOWN = 4
# How the states of two towns stand to each other
SAME, ALLIED, BOUND, HOSTILE, OTHER = "same", "allied", "bound", "hostile", "other"

HOSTILE_RELATIONS = ("Suspicion", "Rival", "Enemy")
ALLIED_RELATIONS = ("Ally", "Friendly")
BOUND_RELATIONS = ("Vassal", "Suzerain")


# -- what pass 1 leaves for pass 2 -----------------------------------------------------------------


@dataclass(frozen=True)
class Town:
    """The part of a generated settlement that a tie reads."""

    id: int
    name: str
    seed: int
    world: ProfileWorld | None
    people: tuple[Person, ...]
    # Only the public factions: a hidden one is never named in a tie
    factions: tuple[Faction, ...]
    families: Mapping[str, Family]
    leaders: Mapping[str, str]
    # The ids of the towns this one may have ties with, in order (from the plan)
    partners: tuple[int, ...]
    # The skeletons of its legends (keys of the pieces), for a burg that tells the same story
    legends: tuple[tuple[str, ...], ...] = ()


def make_town(settlement: Settlement, town_id: int, plan: "Plan") -> Town:
    """The ``Town`` of a generated settlement."""
    society = settlement.society
    names = {p.id: p.name for p in society.people}
    public = tuple(f for f in society.factions if f.public)
    return Town(
        id=town_id,
        name=settlement.name,
        seed=settlement.seed or 0,
        world=settlement.world,
        people=tuple(society.people),
        factions=public,
        families={f.id: f for f in society.families},
        leaders={f.id: names.get(f.leader, "") for f in public},
        partners=plan.partners.get(town_id, ()),
        legends=tuple(tuple(legend.skeleton) for legend in settlement.legends),
    )


# -- the plan: who is a neighbour, from the profiles alone ----------------------------------------


@dataclass(frozen=True)
class PlanEntry:
    """What the plan needs of a profile: its id, its seed and the ids of its nearby burgs."""

    id: int
    seed: int
    nearby: tuple[int, ...]


@dataclass(frozen=True)
class Plan:
    """How many ties each pair of towns may have (``counts``, keyed by the two ids, lower first)
    and the towns each one is paired with (``partners``, sorted)."""

    counts: Mapping[tuple[int, int], int]
    partners: Mapping[int, tuple[int, ...]]


def pair_stream(lo: PlanEntry | Town, hi: PlanEntry | Town) -> tuple[random.Random, int]:
    """The stream of a pair of towns (the lower id first) and how many ties it asks for: the
    first draw of the stream, 1 or 2."""
    rng = derived_rng(lo.seed, f"ties:{lo.id}:{hi.seed}:{hi.id}")
    return rng, 1 + rng.randrange(2)


def make_plan(entries: Sequence[PlanEntry]) -> Plan:
    """The pairs of neighbouring towns and the ties each may have.

    A pair is two towns where either lists the other among its nearby burgs. The closest pairs
    come first and are given what they ask for, 1 or 2 ties, as long as neither town would pass
    ``MAX_PER_TOWN``; the rest get what is left, possibly nothing.
    """
    by_id = {e.id: e for e in entries}
    rank: dict[tuple[int, int], list[int]] = {}
    for entry in entries:
        for position, other in enumerate(entry.nearby):
            if other == entry.id or other not in by_id:
                continue
            key = (min(entry.id, other), max(entry.id, other))
            rank.setdefault(key, []).append(position)
    order = sorted(rank, key=lambda k: (min(rank[k]), max(rank[k]), k))
    used: dict[int, int] = {}
    counts: dict[tuple[int, int], int] = {}
    for lo, hi in order:
        _, wanted = pair_stream(by_id[lo], by_id[hi])
        count = min(wanted, MAX_PER_TOWN - used.get(lo, 0), MAX_PER_TOWN - used.get(hi, 0))
        if count <= 0:
            continue
        counts[(lo, hi)] = count
        used[lo] = used.get(lo, 0) + count
        used[hi] = used.get(hi, 0) + count
    partners: dict[int, list[int]] = {}
    for lo, hi in counts:
        partners.setdefault(lo, []).append(hi)
        partners.setdefault(hi, []).append(lo)
    return Plan(counts, {k: tuple(sorted(v)) for k, v in partners.items()})


def assigned_partner(town: Town, person_id: str) -> int | None:
    """The one town that a person who can have only one tie of a kind (a betrothal, a master, a
    place of birth) has it with; the choice depends on the plan alone."""
    if not town.partners:
        return None
    digest = hashlib.sha256(f"{town.seed}:{person_id}:tie-partner".encode()).hexdigest()
    return town.partners[int(digest, 16) % len(town.partners)]


# -- how the two states stand to each other ---------------------------------------------------------


def mood_of(first: ProfileWorld | None, second: ProfileWorld | None) -> str:
    """``same``, ``allied``, ``bound``, ``hostile`` or ``other``; a hostile word of either state
    wins over a friendly one."""
    a = first.state.name if first is not None and first.state is not None else None
    b = second.state.name if second is not None and second.state is not None else None
    if a is None or b is None:
        return OTHER
    if a == b:
        return SAME
    seen = set()
    for world, other in ((first, b), (second, a)):
        if world is not None:
            seen |= {n.relation for n in world.neighbours if n.name == other}
    if seen & set(HOSTILE_RELATIONS):
        return HOSTILE
    if seen & set(ALLIED_RELATIONS):
        return ALLIED
    if seen & set(BOUND_RELATIONS):
        return BOUND
    return OTHER


def _state(town: Town) -> str:
    w = town.world
    return w.state.name if w is not None and w.state is not None else ""


# -- who can be in a tie -----------------------------------------------------------------------------

Actor = Person | Faction


@dataclass(frozen=True)
class Cand:
    """Two actors for a tie. ``first`` lives in the town of index ``first_town`` (0 or 1) and has
    the first role of the wording; the other actor lives in the other town."""

    first_town: int
    first: Actor
    second: Actor


def _texts(p: Person) -> str:
    return " | ".join((p.trait.en, p.motivation.en, p.secret.en))


def _adult(p: Person) -> bool:
    return p.age >= ADULT


def _kin_ok(p: Person) -> bool:
    """Somebody who hid a past elsewhere has no cousins and no old friends to tell of."""
    return "was somebody else in another place" not in _texts(p)


def _writes(p: Person) -> bool:
    text = _texts(p)
    return (
        ILLITERATE not in text and "writes nothing down" not in text and allows("shared_secret", p)
    )


def _free_to_wed(p: Person, town: Town) -> bool:
    family = town.families.get(p.family)
    if family is not None and (
        any(m.kinship == "spouse" for m in family.members) or "spouse died" in family.note.en
    ):
        return False
    return ADULT <= p.age <= 60 and allows("love", p)


def _standing(p: Person, town: Town) -> int:
    family = town.families.get(p.family)
    return STANDING_RANK[family.standing] if family is not None else 0


def _cross(a: Sequence[Person], b: Sequence[Person], ok: Callable[..., bool]) -> list[Cand]:
    return [Cand(0, p, q) for p in a for q in b if ok(p, q)]


def _both_ways(a: Town, b: Town, ok: Callable[[Person, Person, Town, Town], bool]) -> list[Cand]:
    """Candidates for a wording with two roles: the first role in either town."""
    found = [Cand(0, p, q) for p in a.people for q in b.people if ok(p, q, a, b)]
    found += [Cand(1, q, p) for p in a.people for q in b.people if ok(q, p, b, a)]
    return found


def _cousins(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people,
        b.people,
        lambda p, q: (
            _adult(p) and _adult(q) and abs(p.age - q.age) <= 25 and _kin_ok(p) and _kin_ok(q)
        ),
    )


def _kin_elder(a: Town, b: Town) -> list[Cand]:
    return _both_ways(
        a,
        b,
        lambda old, young, _t, _u: (
            old.age >= 34
            and _adult(young)
            and old.age - young.age >= 16
            and _kin_ok(old)
            and _kin_ok(young)
        ),
    )


def _foster(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people,
        b.people,
        lambda p, q: (
            _adult(p) and _adult(q) and abs(p.age - q.age) <= 12 and _kin_ok(p) and _kin_ok(q)
        ),
    )


def _half_siblings(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people,
        b.people,
        lambda p, q: (
            _adult(p) and _adult(q) and abs(p.age - q.age) <= 22 and _kin_ok(p) and _kin_ok(q)
        ),
    )


def _comrades(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people,
        b.people,
        lambda p, q: (
            min(p.age, q.age) >= 32 and abs(p.age - q.age) <= 18 and _kin_ok(p) and _kin_ok(q)
        ),
    )


def _debt(a: Town, b: Town) -> list[Cand]:
    return _both_ways(
        a,
        b,
        lambda debtor, lender, t_debtor, t_lender: (
            _adult(debtor)
            and _adult(lender)
            and allows("debt", debtor)
            and _standing(lender, t_lender) >= STANDING_RANK["craft"]
        ),
    )


def _letters(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people, b.people, lambda p, q: _adult(p) and _adult(q) and _writes(p) and _writes(q)
    )


def _apprentice(a: Town, b: Town) -> list[Cand]:
    def ok(master: Person, pupil: Person, t_master: Town, t_pupil: Town) -> bool:
        return (
            master.age >= 38
            and 20 <= pupil.age <= 45
            and master.age - pupil.age >= 15
            and _kin_ok(master)
            and _kin_ok(pupil)
            and assigned_partner(t_pupil, pupil.id) == t_master.id
        )

    return _both_ways(a, b, ok)


def _betrothed(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people,
        b.people,
        lambda p, q: (
            _free_to_wed(p, a)
            and _free_to_wed(q, b)
            and abs(p.age - q.age) <= 14
            and _kin_ok(p)
            and _kin_ok(q)
            and assigned_partner(a, p.id) == b.id
            and assigned_partner(b, q.id) == a.id
        ),
    )


def _childhood(a: Town, b: Town) -> list[Cand]:
    def ok(mover: Person, stayed: Person, t_mover: Town, t_stayed: Town) -> bool:
        return (
            min(mover.age, stayed.age) >= 22
            and abs(mover.age - stayed.age) <= 12
            and _kin_ok(mover)
            and _kin_ok(stayed)
            and assigned_partner(t_mover, mover.id) == t_stayed.id
        )

    return _both_ways(a, b, ok)


def _split_family(a: Town, b: Town) -> list[Cand]:
    return _cross(
        a.people,
        b.people,
        lambda p, q: (
            _adult(p) and _adult(q) and abs(p.age - q.age) <= 30 and _kin_ok(p) and _kin_ok(q)
        ),
    )


def _with_roles(roles: tuple[str, ...]) -> Callable[[Town, Town], list[Cand]]:
    def find(a: Town, b: Town) -> list[Cand]:
        return _cross(a.people, b.people, lambda p, q: p.role in roles and q.role in roles)

    return find


def _factions(kinds: tuple[str, ...], same_theme: bool = False) -> Callable[..., list[Cand]]:
    def find(a: Town, b: Town) -> list[Cand]:
        found = []
        for f in a.factions:
            for g in b.factions:
                if f.kind not in kinds or g.kind not in kinds:
                    continue
                if same_theme and f.kind != g.kind and theme_of(f) != theme_of(g):
                    continue
                found.append(Cand(0, f, g))
        return found

    return find


def _smugglers(a: Town, b: Town) -> list[Cand]:
    carriers = ("merchants", "caravaneers", "criminal", "burghers", "guild")
    return [
        Cand(0, f, g)
        for f in a.factions
        for g in b.factions
        if f.kind in carriers and g.kind in carriers
    ]


@dataclass(frozen=True)
class Kind:
    """A kind of tie: who can be in it, how likely it is by the mood between the two states and
    the chance that it comes with a secret for the game master."""

    key: str
    find: Callable[[Town, Town], list[Cand]]
    weight: tuple[float, ...]  # by mood: same, allied, bound, hostile, other
    secret_chance: float = 0.5
    needs_states: bool = False


def _w(same: float, allied: float, bound: float, hostile: float, other: float) -> tuple[float, ...]:
    return (same, allied, bound, hostile, other)


MOODS = (SAME, ALLIED, BOUND, HOSTILE, OTHER)
TRADERS = ("merchants", "caravaneers", "burghers", "guild", "farmers")

KINDS: tuple[Kind, ...] = (
    Kind("cousins", _cousins, _w(3, 3, 3, 1, 3), 0.0),
    Kind("kin_elder", _kin_elder, _w(2, 2, 2, 0.7, 2), 0.0),
    Kind("foster", _foster, _w(1.5, 1.5, 1.5, 0.5, 1.5), 0.0),
    Kind("half_siblings", _half_siblings, _w(1.5, 1.5, 1.5, 0.5, 1.5), 0.0),
    Kind("comrades", _comrades, _w(2, 2, 2, 0.7, 2), 0.4),
    Kind("debt", _debt, _w(2, 2, 2, 0.5, 2), 0.6),
    Kind("letters", _letters, _w(2.5, 2.5, 2.5, 0.7, 2.5), 0.5),
    Kind("apprentice", _apprentice, _w(1.5, 1.5, 1.5, 0.5, 1.5), 0.0),
    Kind("betrothed", _betrothed, _w(1, 1.5, 1.2, 1.2, 1), 0.6),
    Kind("childhood", _childhood, _w(2, 2, 2, 0.5, 2), 0.0),
    Kind("split_family", _split_family, _w(0, 0, 0, 6, 0), 0.6, True),
    Kind(
        "councils",
        _with_roles(("ruler", "councillor", "informal_leader")),
        _w(2, 4, 3, 0, 0.8),
        0.5,
    ),
    Kind("pilgrims", _with_roles(("worship",)), _w(1.5, 1.5, 1.5, 0.4, 1.5), 0.4),
    Kind("watch", _with_roles(("law", "officer")), _w(1.5, 2, 1.5, 0.3, 1.5), 0.4),
    Kind("trade", _factions(TRADERS), _w(3, 4, 3, 0.4, 3), 0.4),
    Kind(
        "feud", _factions(TRADERS + ("noble", "guard", "criminal"), True), _w(2.5, 1, 1, 3, 2), 0.5
    ),
    Kind("smuggling", _smugglers, _w(0, 0.3, 1, 6, 1), 1.0, True),
)
KIND_KEYS = tuple(k.key for k in KINDS)
# The kinds a sentence about the two states can be added to, by mood: a quarrel between the states
# says something about a letter or a debt, nothing about who taught whom a trade
COLOURED = {
    HOSTILE: (
        "cousins",
        "kin_elder",
        "foster",
        "half_siblings",
        "comrades",
        "letters",
        "debt",
        "betrothed",
        "trade",
    ),
    ALLIED: (
        "cousins",
        "comrades",
        "letters",
        "debt",
        "betrothed",
        "trade",
        "councils",
        "watch",
        "pilgrims",
    ),
    BOUND: ("debt", "trade", "councils", "watch"),
}
EXCLUSIVE_KINDS = ("apprentice", "betrothed", "childhood")


# -- telling a tie ------------------------------------------------------------------------------------

_MARK = re.compile(r"<(\w+)>")
_OTHER_MARK = re.compile(r"\[([^|\[\]]*)\|([^|\[\]]*)\]")
_BOTH_MARK = re.compile(r"\(([^|()]*)\|([^|()]*)\)")


def _name(actor: Actor, language: Language) -> str:
    return actor.name if isinstance(actor, Person) else actor.name.get(language)


def _gender(actor: Actor) -> str:
    return actor.gender if isinstance(actor, Person) else "m"


def _fill(
    text: str,
    language: Language,
    me: Actor,
    you: Actor,
    mine: Town,
    theirs: Town,
) -> str:
    en = language is Language.EN
    me_name, you_name = _name(me, language), _name(you, language)
    values = {
        "me": me_name,
        "you": you_name,
        "me_de": f"of {me_name}" if en else with_article_es("de", me_name),
        "you_de": f"of {you_name}" if en else with_article_es("de", you_name),
        "me_a": f"to {me_name}" if en else with_article_es("a", me_name),
        "you_a": f"to {you_name}" if en else with_article_es("a", you_name),
        "town": theirs.name,
        "here": mine.name,
        "mystate": _state(mine),
        "yourstate": _state(theirs),
        "myleader": mine.leaders.get(me.id, "") if isinstance(me, Faction) else "",
        "yourleader": theirs.leaders.get(you.id, "") if isinstance(you, Faction) else "",
    }
    # the marks of gender first, then the names: a name of the user's is never read as a mark
    if not en:
        # From content version 15 the words that depend on a faction agree with its name
        text = said(
            text,
            {
                slot: grammar(actor.name.es)
                for slot, actor in (("me", me), ("you", you))
                if isinstance(actor, Faction)
            },
        )
    text = agree(text, _gender(me))
    other = _gender(you)
    text = _OTHER_MARK.sub(lambda m: m.group(2) if other == "f" else m.group(1), text)
    women = _gender(me) == "f" and other == "f"
    text = _BOTH_MARK.sub(lambda m: m.group(2) if women else m.group(1), text)
    done = _MARK.sub(lambda m: values[m.group(1)], text)
    return done if en else euphony_es(done)


def _side(
    wording: Wording, role: int, language: Language, me: Actor, you: Actor, mine: Town, theirs: Town
) -> str:
    texts = wording.en if language is Language.EN else wording.es
    return _fill(texts[role], language, me, you, mine, theirs)


def _usable(wordings: Sequence[Wording], a: Town, b: Town) -> list[Wording]:
    both = bool(_state(a) and _state(b))
    return [w for w in visible(wordings) if both or not w.states]


def pair_ties(lo: Town, hi: Town, allowed: int) -> tuple[list[Tie], list[Tie]]:
    """The ties of a pair of towns (the one with the lower id first), told for each: up to
    ``allowed`` of them, each of a different kind and about different people and factions.

    The same two settlements always give the same ties: the only draws are from the stream of the
    pair.
    """
    with using_towns([lo.name, hi.name]):
        return _pair_ties(lo, hi, allowed)


def _pair_ties(lo: Town, hi: Town, allowed: int) -> tuple[list[Tie], list[Tie]]:
    """``pair_ties`` with the names of both towns known to the Spanish texts."""
    rng, _ = pair_stream(lo, hi)
    mood = mood_of(lo.world, hi.world)
    column = MOODS.index(mood)
    towns = (lo, hi)
    options = {k.key: k.find(lo, hi) for k in KINDS if k.weight[column] > 0}
    taken: set[tuple[int, str]] = set()
    used_kinds: set[str] = set()
    first_ties: list[Tie] = []
    second_ties: list[Tie] = []

    for _ in range(allowed):
        pool = []
        for kind in KINDS:
            if kind.key in used_kinds or kind.key not in options:
                continue
            if kind.needs_states and not (_state(lo) and _state(hi)):
                continue
            free = [
                c
                for c in options[kind.key]
                if (c.first_town, c.first.id) not in taken
                and (1 - c.first_town, c.second.id) not in taken
            ]
            if free:
                pool.append((kind, free))
        if not pool:
            break
        kind, free = rng.choices(pool, [k.weight[column] for k, _ in pool])[0]
        cand = free[rng.randrange(len(free))]
        wordings = _usable(WORDINGS[kind.key], lo, hi)
        wording = wordings[rng.randrange(len(wordings))]
        secrets = _usable(SECRETS.get(kind.key, ()), lo, hi)
        secret = (
            secrets[rng.randrange(len(secrets))]
            if secrets and rng.random() < kind.secret_chance
            else None
        )
        colours = _usable(COLOURS.get(mood, ()), lo, hi)
        colour = (
            colours[rng.randrange(len(colours))]
            if colours and kind.key in COLOURED.get(mood, ()) and rng.random() < 0.5
            else None
        )
        used_kinds.add(kind.key)
        taken |= {(cand.first_town, cand.first.id), (1 - cand.first_town, cand.second.id)}
        # The town of the first role says the first text, the other town the second
        for index, ties in ((0, first_ties), (1, second_ties)):
            mine, theirs = towns[index], towns[1 - index]
            role = 0 if cand.first_town == index else 1
            me, you = (cand.first, cand.second) if role == 0 else (cand.second, cand.first)
            texts = {}
            for language in (Language.EN, Language.ES):
                text = _side(wording, role, language, me, you, mine, theirs)
                if colour is not None:
                    text += " " + _side(colour, role, language, me, you, mine, theirs)
                texts[language] = text
            hidden = LocalizedText()
            if secret is not None:
                hidden = LocalizedText(
                    *(_side(secret, role, lang, me, you, mine, theirs) for lang in Language)
                )
            ties.append(
                Tie(
                    kind=kind.key,
                    town=theirs.name,
                    town_id=theirs.id,
                    text=LocalizedText(texts[Language.EN], texts[Language.ES]),
                    secret=hidden,
                    people=[me.id] if isinstance(me, Person) else [],
                    factions=[me.id] if isinstance(me, Faction) else [],
                )
            )
    return first_ties, second_ties


def ties_of(town: Town, others: Mapping[int, Town], plan: Plan) -> list[Tie]:
    """Every tie of a town with the neighbours that are in the run (``others`` by id), ordered by
    the id of the other town and then as the pair told them."""
    found: list[Tie] = []
    for other_id in town.partners:
        other = others.get(other_id)
        if other is None:
            continue
        lo, hi = (town, other) if town.id < other.id else (other, town)
        count = plan.counts.get((lo.id, hi.id), 0)
        first, second = pair_ties(lo, hi, count)
        found += first if town is lo else second
    return found
