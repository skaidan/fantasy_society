"""Rumours about the society: people, relations and factions.

They are ordinary ``Hook`` items, written after the other hooks and the society are final
(``hooks.generate_society_hooks``, own stream ``derived_rng(seed, "society-hooks")``). A template
here is available when a *subject* of the stored data fits its predicate: a relation of kind K
(known or not), a faction of kind K (public or not), a person of a role, or one of the joins
(a faction and the ruler, a faction and the place its member runs, two families). Predicates
compare keys (kinds, roles, flags), never prose.

The rumour is what people say and names only what is public: a hidden faction or a secret
relation is told as a symptom (a light at night, a debt paid with no explanation) and the rumour
never names the faction nor both ends of a secret relation. The truth is for the game master and
is drawn from the stored goal, method, reason and motivation.

Marks inside a text: ``<name>`` slots (see ``slots_for``); ``{he|she}`` agrees with the person
``a``, ``[he|she]`` with the person ``b`` and ``<<m|f>>`` (Spanish) with the faction ``f``;
``((los dos|las dos))`` (Spanish) is feminine when both people are women.
"""

import re
from collections.abc import Callable
from dataclasses import dataclass, field

from .faction_agreement import grammar, said
from .faction_lore import _clause_es, _gender
from .hook_notable import place_slots
from .hook_types import ALL, Variant
from .i18n import LANGUAGES, Language, LocalizedText, euphony_es, with_article_es
from .models import Faction, Hook, Person, Relation, Settlement

ADULT = 18
HOSTILE = ("rivalry", "old_grudge", "blackmail")
SECRET_ONLY = ("blackmail", "shared_secret")


@dataclass(frozen=True)
class Subject:
    """What a rumour is about: ids of people (``a``, ``b``) and factions (``f``, ``g``), the index
    of a relation and of a notable place."""

    people: tuple[str, ...] = ()
    factions: tuple[str, ...] = ()
    relation: int | None = None
    place: int | None = None

    def keys(self) -> frozenset[str]:
        keys = {f"p:{p}" for p in self.people} | {f"f:{f}" for f in self.factions}
        if self.relation is not None:
            keys.add(f"r:{self.relation}")
        return frozenset(keys)


class Ctx:
    """The society of a settlement, indexed for the finders."""

    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.people: dict[str, Person] = {p.id: p for p in s.society.people}
        self.factions: dict[str, Faction] = {f.id: f for f in s.society.factions}
        self.relations: list[Relation] = s.society.relations
        self.families = {f.id: f for f in s.society.families}

    def adult(self, pid: str) -> bool:
        return self.people[pid].age >= ADULT

    def groups(self, pid: str) -> set[str]:
        """The factions a person leads or belongs to."""
        return {f.id for f in self.factions.values() if pid == f.leader or pid in f.members}

    def entities(self, pid: str) -> set[tuple[str, str]]:
        return {("person", pid)} | {("faction", f) for f in self.groups(pid)}

    def at_odds(self, p: str, q: str, skip: int | None = None) -> bool:
        """Whether a hostile relation (or a shared faction, for a hostile pair) divides them."""
        ep, eq = self.entities(p), self.entities(q)
        for i, r in enumerate(self.relations):
            if i == skip or r.kind not in HOSTILE:
                continue
            ends = {(r.source_type, r.source), (r.target_type, r.target)}
            if len(ends) == 2 and any(a in ep and b in eq for a in ends for b in ends if a != b):
                return True
        return False


Finder = Callable[[Ctx], list[Subject]]


@dataclass(frozen=True)
class SocietyTemplate:
    """A rumour of the society. ``predicate`` documents what the finder looks for, as
    ``("relation", kind, known)``, ``("faction", kind, public)``, ``("role", role)`` or
    ``("join", name)``. ``topics`` are the fields of ``Settlement`` that it touches (to keep
    clear of an existing rumour about the same subject) and ``place_named`` tells that its
    subject names a notable place."""

    key: str
    predicate: tuple
    variants: tuple[Variant, ...]
    find: Finder
    topics: tuple[str, ...] = ()
    types: frozenset = field(default=ALL)
    since: int = 1  # the content version that added it (see ``content``)


# -- the finders ---------------------------------------------------------------------------------


def relation_finder(kind: str, known: bool, named: str) -> Finder:
    """Person-to-person relations of a kind; ``named`` is the end the rumour speaks of (the
    other end is only in the truth). Both are adults and not at odds with each other's groups."""

    def find(c: Ctx) -> list[Subject]:
        out = []
        for i, r in enumerate(c.relations):
            if r.kind != kind or r.known != known:
                continue
            if r.source_type != "person" or r.target_type != "person":
                continue
            if not (c.adult(r.source) and c.adult(r.target)):
                continue
            hostile = kind in HOSTILE
            if hostile and set(c.groups(r.source)) & set(c.groups(r.target)):
                continue
            if not hostile and c.at_odds(r.source, r.target, skip=i):
                continue
            a, b = (r.source, r.target) if named == "source" else (r.target, r.source)
            out.append(Subject(people=(a, b), relation=i))
        return out

    return find


def faction_finder(kind: str, public: bool) -> Finder:
    def find(c: Ctx) -> list[Subject]:
        return [
            Subject(people=(f.leader,), factions=(f.id,))
            for f in c.factions.values()
            if f.kind == kind and f.public == public and c.adult(f.leader)
        ]

    return find


def _business(c: Ctx, p: Person) -> bool:
    """Whether the person runs a shop or a service: a shrine has no customers or back room."""
    return p.place is not None and c.s.notable_places[p.place].group != "worship"


def role_finder(role: str) -> Finder:
    def find(c: Ctx) -> list[Subject]:
        return [
            Subject(people=(p.id,), place=p.place if role == "keeper" else None)
            for p in c.people.values()
            if p.role == role and p.age >= ADULT and (role != "keeper" or _business(c, p))
        ]

    return find


def _no_relation(c: Ctx, p: str, q: str) -> bool:
    ends = {("person", p), ("person", q)}
    return not any(
        {(r.source_type, r.source), (r.target_type, r.target)} == ends for r in c.relations
    )


def find_leader_and_ruler(c: Ctx) -> list[Subject]:
    """A public faction whose leader is not the ruler, and the ruler: no bond between them."""
    rulers = [p for p in c.people.values() if p.role == "ruler" and p.age >= ADULT]
    out = []
    for f in c.factions.values():
        if not f.public or not c.adult(f.leader):
            continue
        for ruler in rulers:
            if ruler.id in (f.leader, *f.members) or not _no_relation(c, f.leader, ruler.id):
                continue
            if c.at_odds(f.leader, ruler.id):
                continue
            out.append(Subject(people=(f.leader, ruler.id), factions=(f.id,)))
    return out


def find_member_place(c: Ctx) -> list[Subject]:
    """A public faction and the notable place that one of its members runs."""
    out = []
    for f in c.factions.values():
        if not f.public:
            continue
        for pid in (f.leader, *f.members):
            p = c.people[pid]
            if _business(c, p) and c.adult(pid):
                out.append(Subject(people=(pid, f.leader), factions=(f.id,), place=p.place))
    return out


def find_two_families(c: Ctx) -> list[Subject]:
    """Two people of different families with a relation that everybody knows."""
    out = []
    for i, r in enumerate(c.relations):
        if not r.known or r.source_type != "person" or r.target_type != "person":
            continue
        if r.kind in HOSTILE or not (c.adult(r.source) and c.adult(r.target)):
            continue
        if c.people[r.source].family != c.people[r.target].family:
            out.append(Subject(people=(r.source, r.target), relation=i))
    return out


# -- rendering -----------------------------------------------------------------------------------

_SLOT = re.compile(r"<([a-z_]+)>")
_A = re.compile(r"\{([^|{}]*)\|([^|{}]*)\}")
_B = re.compile(r"\[([^|\[\]]*)\|([^|\[\]]*)\]")
_PAIR = re.compile(r"\(\(([^|()]*)\|([^|()]*)\)\)")
_F = re.compile(r"<<([^|<>]*)\|([^|<>]*)>>")


def slots_for(c: Ctx, subject: Subject, language: Language) -> dict[str, str]:
    """The words a text of this subject can use, in a language."""
    en = language is Language.EN
    out: dict[str, str] = {}
    for tag, pid in zip("ab", subject.people, strict=False):
        p = c.people[pid]
        out[tag] = p.name
        out[f"prof_{tag}"] = p.profession.get(language)
        out[f"fam_{tag}"] = c.families[p.family].surname
        if tag == "a":
            out["motive"] = p.motivation.get(language)
    for tag, fid in zip("fg", subject.factions, strict=False):
        name = c.factions[fid].name.get(language)
        out[tag] = name
        out[f"{tag}_de"] = f"of {name}" if en else with_article_es("de", name)
        out[f"{tag}_a"] = f"to {name}" if en else with_article_es("a", name)
    if subject.factions:
        f = c.factions[subject.factions[0]]
        goal = f.goal.get(language)
        out["goal"] = goal if en else _clause_es(goal)
        out["method"] = f.method.get(language)
    if subject.relation is not None:
        out["reason"] = c.relations[subject.relation].reason.get(language)
    if subject.place is not None:
        raw = place_slots(c.s.notable_places[subject.place])[language]
        out["p"] = raw["place"]
        if not en:
            out.update({"p_de": raw["of_place"], "p_en": raw["in_place"], "p_a": raw["to_place"]})
    return out


def fill(text: str, slots: dict[str, str], ga: str, gb: str, gf: str, language: Language) -> str:
    """A text with its slots and gender marks resolved."""

    def slot(m: re.Match) -> str:
        if m.group(1) not in slots:
            raise KeyError(m.group(1))
        return slots[m.group(1)]

    text = _F.sub(lambda m: m.group(2) if gf == "f" else m.group(1), text)
    text = _PAIR.sub(lambda m: m.group(2) if ga == gb == "f" else m.group(1), text)
    text = _SLOT.sub(slot, text)
    text = _A.sub(lambda m: m.group(2) if ga == "f" else m.group(1), text)
    text = _B.sub(lambda m: m.group(2) if gb == "f" else m.group(1), text)
    return euphony_es(text) if language is Language.ES else text


def genders(c: Ctx, subject: Subject) -> tuple[str, str, str]:
    people = [c.people[p].gender for p in subject.people]
    ga = people[0] if people else "m"
    gb = people[1] if len(people) > 1 else "m"
    gf = _gender(c.factions[subject.factions[0]]) if subject.factions else "m"
    return ga, gb, gf


def neutral_key(key: str) -> str:
    """The key a hook carries: it must say nothing of the secret behind it."""
    import hashlib  # noqa: PLC0415

    return "society_" + hashlib.sha256(key.encode()).hexdigest()[:8]


def render(c: Ctx, template: SocietyTemplate, variant: Variant, subject: Subject) -> Hook:
    ga, gb, gf = genders(c, subject)
    # From content version 15 the Spanish words that depend on a faction agree with its name
    grammars = {
        tag: grammar(c.factions[fid].name.es)
        for tag, fid in zip("fg", subject.factions, strict=False)
    }
    texts = {}
    for language in LANGUAGES:
        slots = slots_for(c, subject, language)
        i = 0 if language is Language.EN else 1
        rumour, truth = variant.rumour[i], variant.truth[i]
        if language is Language.ES:
            rumour, truth = said(rumour, grammars), said(truth, grammars)
        texts[language] = (
            fill(rumour, slots, ga, gb, gf, language),
            fill(truth, slots, ga, gb, gf, language),
        )
    return Hook(
        key=neutral_key(template.key),
        rumour=LocalizedText(*(texts[lang][0] for lang in LANGUAGES)),
        truth=LocalizedText(*(texts[lang][1] for lang in LANGUAGES)),
        sources=["society"],
    )
