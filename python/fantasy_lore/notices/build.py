"""The notice board: jobs, bounties and requests posted in the settlement.

Four to eight notices, each with a title, the text as it is posted (in the voice of who posted
it), who posted it, the reward in the local money and a deadline. They come from the settlement:
its people and factions, its laws (a bounty is for a crime they name), its prices (a reward fits
them and what the poster can pay), its trade, taverns, festivals and legends, its hooks and the
aims of its factions and, in an Azgaar world, the burgs around it and the wars of its state. What
is really behind some of them is for the game master. ``docs/NOTICE_BOARD.md`` has the design;
the kinds are in ``notices.kinds`` and everything else in ``notices.pieces``. All of it is original.

Everything random comes from ``derived_rng(seed, "notices")``, after the history.
"""

from __future__ import annotations

import random
import re
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from functools import cache

from ..dice import derived_rng
from ..factions.lore import _clause_es
from ..history import tags_of as history_tags
from ..i18n import (
    LANGUAGES,
    Language,
    LocalizedText,
    contract_es,
    euphony_es,
    lower_first,
    town_es,
    upper_first,
    with_article_es,
)
from ..models import Faction, Notice, NoticeBoard, Settlement, SettlementType
from ..names import generate_name
from ..report import Item, Items, Section
from ..society_names import FEMININE, MASCULINE, SURNAMES
from ..trade import nice, show_both
from ..trade.build import _article_en
from ..world import WorldNearby, using_towns_of
from . import kinds as nk
from . import pieces as np

T = SettlementType

HEADING = {Language.EN: "NOTICE BOARD", Language.ES: "TABLÓN DE ANUNCIOS"}

MASTER_HEADING = {Language.EN: "BEHIND THE NOTICES", Language.ES: "LO QUE HAY TRAS LOS ANUNCIOS"}

MASTER_NOTE = {
    Language.EN: "and what is behind the notices",
    Language.ES: "y lo que hay tras los anuncios",
}

LABELS = {
    Language.EN: {
        "where": "Where", "signed": "Posted by", "reward": "Reward", "until": "Terms",
        "place": "Leads to",
    },
    Language.ES: {
        "where": "Dónde", "signed": "Firma", "reward": "Recompensa", "until": "Condiciones",
        "place": "Lleva a",
    },
}  # fmt: skip

CATEGORIES = ("job", "bounty", "request", "odd")

# (least, most) notices of a settlement, by type
COUNT = {
    T.VILLAGE: (4, 5), T.TRADING_POST: (4, 6), T.VILLA: (5, 6), T.CITY: (6, 8),
    T.CAPITAL: (6, 8), T.FORTIFICATION: (4, 6),
}  # fmt: skip

CATEGORY_WEIGHT = {"job": 4, "bounty": 2, "request": 3, "odd": 2}

CATEGORY_MOST = {"job": 4, "bounty": 2, "request": 3, "odd": 2}

# The reward of a pay class, as days of wage ("w") or horses ("h"): (unit, least, most)
PAY: dict[str, tuple[str, float, float]] = {
    "errand": ("w", 1, 2),
    "small": ("w", 2, 5),
    "job": ("w", 5, 15),
    "danger": ("h", 0.25, 0.7),
    "great": ("h", 0.7, 1.5),
}

# Who cannot pay at least this much of a class does not post it
LEAST: dict[str, tuple[str, float]] = {
    "errand": ("w", 1), "small": ("w", 2), "job": ("w", 4), "danger": ("h", 0.15),
    "great": ("h", 0.4), "fine": ("w", 10),
}  # fmt: skip

DEFAULT_WAGE, DEFAULT_HORSE = 20, 7500

RICH_FACTIONS = frozenset(
    {"merchants", "noble", "guild", "temple", "court", "burghers", "rival_house", "relic_dealers"}
)

POOR_FACTIONS = frozenset({"popular", "farmers", "beggars", "debtors", "youth_gang", "charity"})

GOAL_CHANCE = 0.6  # the first tie is a faction's aim (else a rumour)

SECOND_TIE_CHANCE = 0.35

TRUTH_CHANCE = 0.2

DEADLINE_CHANCE = 0.65

# The kinds that may ask for a weapon, and the odd ones that are a text somebody wrote
ARMED = ("escort_road", "escort_sea", "guard_", "recruit_", "beast_", "outlaws")

WRITTEN = frozenset({"poem", "lonely_heart"})

_SLOT = re.compile(r"\{([A-Za-z_]+)\}")

_POSTER = re.compile(r"\[([^|\[\]]*)\|([^|\[\]]*)\]")

_TARGET = re.compile(r"<([^|<>]*)\|([^|<>]*)>")

_SENTENCE = re.compile(r"([.!?]\s+)([a-záéíóúñ])")

_EL = re.compile(r"\b(de|a) el\b")


@dataclass(frozen=True)
class Piece:
    head: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str

    def text(self, language: Language) -> str:
        return self.en if language is Language.EN else self.es


@dataclass(frozen=True)
class Kind:
    key: str
    category: str
    voices: tuple[str, ...]
    pay: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    subject: tuple[str, str]
    texts: tuple[tuple[str, str], ...]
    truths: tuple[tuple[str, str], ...] = ()


def _conditions(tokens: Sequence[str]) -> tuple[tuple[tuple[str, ...], ...], tuple[str, ...]]:
    need = tuple(tuple(t.split("|")) for t in tokens if t != "-" and not t.startswith("!"))
    return need, tuple(t[1:] for t in tokens if t.startswith("!"))


@cache
def pieces(block: str) -> tuple[Piece, ...]:
    found = []
    for line in block.strip().splitlines():
        first, en, es = (part.strip() for part in line.split(" || "))
        head, *conditions = first.split()
        found.append(Piece(head, *_conditions(conditions), en, es))
    return tuple(found)


@cache
def kinds() -> tuple[Kind, ...]:
    found: list[dict] = []
    for block in nk.KIND_BLOCKS:
        for line in block.strip().splitlines():
            if not line:
                continue
            mark, rest = line[0], line[2:]
            if mark == "=":
                key, category, voices, pay, *conditions = rest.split()
                need, avoid = _conditions(conditions)
                found.append(
                    {"key": key, "category": category, "voices": tuple(voices.split(",")),
                     "pay": pay, "need": need, "avoid": avoid, "texts": [], "truths": []}
                )  # fmt: skip
                continue
            en, es = (part.strip() for part in rest.split(" || "))
            if mark == "S":
                found[-1]["subject"] = (en, es)
            else:
                found[-1]["texts" if mark == "T" else "truths"].append((en, es))
    return tuple(
        Kind(**{**k, "texts": tuple(k["texts"]), "truths": tuple(k["truths"])}) for k in found
    )


def fits(piece: Kind | Piece, tags: frozenset[str] | set[str]) -> bool:
    return all(any(t in tags for t in group) for group in piece.need) and not any(
        t in tags for t in piece.avoid
    )


def _routes(s: Settlement) -> tuple[list[WorldNearby], list[WorldNearby]]:
    """The burgs of the world one can travel to by land and by sea."""
    nearby = s.world.nearby if s.world is not None else ()
    land = [n for n in nearby if n.by in ("road", "trail")]
    if not land and s.world is not None and not s.world.island:
        land = [n for n in nearby if n.by is None]
    return land, [n for n in nearby if n.by == "sea"]


def _foes(s: Settlement) -> list[str]:
    """The states at war with that of the burg now."""
    events = s.world.history if s.world is not None else ()
    for e in events:
        if e.type == "war" and e.end is None and e.role in ("attacker", "defender") and e.states:
            return list(e.states)
    return []


def _serious(s: Settlement) -> list:
    return [p for p in s.laws.penalties if p.severity >= 2] if s.laws is not None else []


def tags_of(s: Settlement) -> frozenset[str]:
    """Everything true of the place that a piece may ask for."""
    tags = set(history_tags(s))
    world = s.world
    land, sea = _routes(s)
    if land or world is None:
        tags.add("near_land")
    if sea or (world is None and tags & {"coast", "port", "harbour"}):
        tags.add("near_sea")
    if tags & {"near_land", "near_sea"}:
        tags.add("near")
    if tags & {"forest", "mountain", "plains", "grass", "farm", "village", "desert", "swamp",
               "river", "coast", "cold", "tundra", "valley", "rural", "post", "fort"}:  # fmt: skip
        tags.add("wild")
    if s.worship_places:
        tags.add("worship")
    if s.law_enforcement.label != "None":
        tags.add("town_watch")
    if s.prices is not None and s.prices.market.rule != "none":
        tags.add("market")
    else:
        tags.discard("market")
    if _foes(s):
        tags.add("war_now")
    if _serious(s):
        tags.add("crime")
    if s.festivals:
        tags.add("feast")
    if s.legends:
        tags.add("legend")
    if s.food is not None and s.food.taverns:
        tags.add("tavern")
    if s.trade is not None and s.trade.buys:
        tags.add("buys")
    return frozenset(tags)


# -- who posts ---------------------------------------------------------------------------------


@dataclass(frozen=True)
class Poster:
    """``kind`` is ``person`` (a key character), ``member`` (of a family), ``faction``,
    ``tavern``, ``office`` or ``anon``; ``key`` is the id of the person, family or faction."""

    kind: str
    key: str
    name: LocalizedText
    gender: str
    standing: str
    voices: frozenset[str]


_OFFICES = {
    "decree": (("the authorities", "la autoridad"), "f"),
    "watch": (("the watch", "la guardia"), "f"),
    "temple": (("the temple", "el templo"), "m"),
}


def posters(s: Settlement, tags: frozenset[str]) -> list[Poster]:
    """Everybody who may hang a notice here."""
    soc = s.society
    standing = {f.id: f.standing for f in soc.families}
    found: list[Poster] = []
    keys = {p.id: p for p in soc.people}
    for family in soc.families:
        widowed = not any(m.kinship == "spouse" for m in family.members)
        for m in family.members:
            person = keys.get(m.person or "")
            voices: set[str] = set()
            if m.age < 14:
                if m.age >= 6:
                    voices.add("child")
            elif m.age >= 18:
                voices.add("neighbour")
                if family.standing in ("poor", "common", "craft"):
                    voices.add("plea")
                if family.standing in ("merchant", "craft"):
                    voices.add("merchant")
                if family.standing in ("merchant", "craft", "noble"):
                    voices.add("scholar")
                if m.gender == "f" and m.kinship == "head" and widowed and m.age >= 30:
                    voices.add("widow")
            if person is not None and person.age >= 18:
                if person.role in ("ruler", "councillor", "law"):
                    voices.add("decree")
                if person.role in ("law", "officer") and "town_watch" in tags:
                    voices.add("watch")
                if person.role == "worship":
                    voices.add("temple")
                if person.role == "keeper":
                    voices.update(("merchant", "scholar"))
            if voices:
                found.append(
                    Poster(
                        "person" if person else "member",
                        person.id if person else family.id,
                        LocalizedText(m.name, m.name),
                        m.gender,
                        standing[family.id],
                        frozenset(voices),
                    )
                )
    for f in soc.factions:
        if f.public:
            found.append(
                Poster("faction", f.id, f.name, "f", f.kind, frozenset({"faction", "merchant"}
                       if f.kind == "merchants" else {"faction"}))
            )  # fmt: skip
    for voice, ((en, es), gender) in _OFFICES.items():
        if voice == "watch" and "town_watch" not in tags:
            continue
        if voice == "temple" and "worship" not in tags:
            continue
        if any(voice in p.voices and p.kind == "person" for p in found):
            continue
        found.append(Poster("office", voice, LocalizedText(en, es), gender, "", frozenset({voice})))
    if s.food is not None:
        for eatery in s.food.taverns:
            found.append(Poster("tavern", "", eatery.name, "m", "", frozenset({"tavern"})))
    found.append(
        Poster("anon", "", LocalizedText("unsigned", "sin firma"), "m", "", frozenset({"anon"}))
    )
    return found


def money(s: Settlement) -> tuple[int, int]:
    """The day's wage and the price of a horse here, in copper."""
    prices = {p.key: p.copper for p in s.prices.items} if s.prices is not None else {}
    return prices.get("hand", DEFAULT_WAGE), prices.get("horse", DEFAULT_HORSE)


def means(s: Settlement, kind: str, key: str) -> int:
    """The most a poster of a kind (and person, family or faction ``key``) can pay, in copper."""
    wage, horse = money(s)
    if kind == "faction":
        f = next(f for f in s.society.factions if f.id == key)
        if f.kind in RICH_FACTIONS:
            most: float = 0.4 * horse * f.influence
        elif f.kind in POOR_FACTIONS:
            most = 5 * wage * f.influence
        else:
            most = 0.2 * horse * f.influence
    elif kind in ("person", "member"):
        family = key
        if kind == "person":
            family = next(p.family for p in s.society.people if p.id == key)
        standing = next(f.standing for f in s.society.families if f.id == family)
        most = {
            "poor": 3 * wage,
            "common": 12 * wage,
            "craft": max(12 * wage, 0.4 * horse),
            "merchant": 1.2 * horse,
            "noble": 2.5 * horse,
        }[standing]
    else:
        most = {"office": 2 * horse, "tavern": 0.5 * horse, "anon": 0.6 * horse}[kind]
    return nice(most)


# -- writing -----------------------------------------------------------------------------------


class _Writer:
    """The stream of the board, what the place is and how a text is written."""

    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.tags = tags_of(s)
        self.rng: random.Random = derived_rng(s.seed if s.seed is not None else 0, "notices")
        self.wage, self.horse = money(s)
        self.posters = posters(s, self.tags)
        self.used: set[str] = set()  # pieces and posters already on the board

    def pool(self, block: str, heads: Sequence[str], extra: frozenset[str] = frozenset()) -> list:
        tags = self.tags | extra
        return [p for p in pieces(block) if p.head in heads and fits(p, tags)]

    def pick(self, pool: Sequence, weights: Sequence[float] | None = None):
        return self.rng.choices(pool, weights)[0]

    def fresh(self, block: str, heads: Sequence[str] = ("*",), extra=frozenset()) -> Piece:
        """A piece not on the board yet; one about this place counts for more."""
        pool = self.pool(block, heads, extra)
        pool = [p for p in pool if p.en not in self.used] or pool
        piece = self.pick(pool, [3 if p.need else 1 for p in pool])
        self.used.add(piece.en)
        return piece

    def pair(self, block: str, extra: frozenset[str] = frozenset()) -> LocalizedText:
        piece = self.fresh(block, ("*",), extra)
        return LocalizedText(piece.en, piece.es)

    def invented_name(self) -> tuple[str, str]:
        """A name that is none of the people of the place, and its gender."""
        taken = {m.name for f in self.s.society.families for m in f.members}
        while True:
            gender = self.rng.choice("fm")
            given = self.rng.choice(FEMININE if gender == "f" else MASCULINE)
            name = f"{given} {self.rng.choice(SURNAMES)}"
            if name not in taken and name not in self.used:
                self.used.add(name)
                return name, gender

    def destination(self, sea: bool) -> tuple[str, str, str]:
        """A town one can go to and how, in English and Spanish."""
        found = _routes(self.s)[1 if sea else 0]
        if found:
            near = self.pick(found)
            name, by = near.name, near.by
        else:
            seed = (self.s.seed or 0) * 31 + (13 if sea else 7)
            name = generate_name(T.VILLAGE, self.s.location.label, seed)
            by = "sea" if sea else "road"
        ways = {
            "road": ("by the road", "por el camino"),
            "trail": ("by the trail", "por la senda"),
            "sea": ("by sea", "por mar"),
            None: ("across open country", "a campo través"),
        }
        return (name, *ways[by])

    def write(self, text: str, language: Language, slots: Mapping[str, str], poster: str,
              target: str) -> str:  # fmt: skip
        """``text`` with its slots and gender marks read, sentence capitals and contractions."""
        text = _POSTER.sub(lambda m: m.group(2) if poster == "f" else m.group(1), text)
        text = _TARGET.sub(lambda m: m.group(2) if target == "f" else m.group(1), text)
        text = _SLOT.sub(lambda m: slots.get(m.group(1), m.group(0)), text)
        if language is Language.ES:
            text = _EL.sub(lambda m: "del" if m.group(1) == "de" else "al", text)
            text = euphony_es(contract_es(text))
        text = _SENTENCE.sub(lambda m: m.group(1) + m.group(2).upper(), text)
        for mark in ("", '"', "«", "¿", "¡"):
            if text.startswith(mark) and mark:
                return mark + upper_first(text[len(mark) :])
        return upper_first(text)

    def words(self, texts: str) -> tuple[dict[str, str], dict[str, str], str, dict]:
        """The words of the marks found in ``texts``, in both languages, the gender of the person
        looked for and what was looked up (the neighbour and the route)."""
        s = self.s
        wanted = set(_SLOT.findall(texts))
        en: dict[str, str] = {"town": s.name}
        es: dict[str, str] = {
            "town": s.name,
            "de_town": town_es("de", s.name),
            "a_town": town_es("a", s.name),
            "en_town": town_es("en", s.name),
        }
        info: dict[str, str] = {}
        target = "m"

        def table(mark: str, block: str) -> None:
            if mark in wanted:
                value = self.pair(block)
                en[mark], es[mark] = value.en, value.es

        for mark, block in (
            ("spot", np.SPOTS), ("water", np.WATER_SPOTS), ("item", np.ITEMS), ("animal", np.ANIMALS), ("beast", np.BEASTS),
            ("raider", np.RAIDERS), ("wbeast", np.WATER_BEASTS),
            ("dish", np.DISHES), ("kin", np.KIN), ("mark", np.MARKS), ("alias", np.ALIASES),
            ("apply", np.APPLY),
        ):  # fmt: skip
            table(mark, block)
        if "target" in wanted:
            en["target"], target = self.invented_name()
            es["target"] = en["target"]
        if "someone" in wanted:
            en["someone"] = es["someone"] = self.invented_name()[0]
        if "dest" in wanted:
            name, way_en, way_es = self.destination(False)
            en["dest"], es["dest"], info["town"] = name, name, name
            en["way"], es["way"], info["route"] = way_en, way_es, way_en
        if wanted & {"crime", "lcrime"}:
            found = _serious(s)
            fresh = [p for p in found if p.crime.en not in self.used] or found
            penalty = self.pick(fresh)
            self.used.add(penalty.crime.en)
            en["lcrime"] = lower_first(penalty.crime.en)
            es["lcrime"] = lower_first(penalty.crime.es)
            info["fine"] = str(penalty.fine)
        if "foe" in wanted or "de_foe" in wanted:
            foe = _foes(s)[0]
            en["foe"] = es["foe"] = foe
            es["de_foe"] = with_article_es("de", foe)
        if wanted & {"place", "de_place"}:
            place = s.notable_places[self.pick(s.legends).place].name
            en["place"], es["place"] = place.en, place.es
            es["de_place"] = with_article_es("de", place.es)
        if wanted & {"feast"}:
            name = self.pick(s.festivals).name
            en["feast"], es["feast"] = _article_en(name.en), name.es
        if wanted & {"good"}:
            trade = s.trade
            goods = list(trade.buys if trade and trade.buys else ())
            if goods:
                name = self.pick(goods).name
                en["good"], es["good"] = name.en, name.es
            else:
                en["good"], es["good"] = "goods", "género"
        return en, es, target, info

    # -- one notice --------------------------------------------------------------------------

    def free(self, voice: str, pay: str) -> list[Poster]:
        """The posters with this voice who are not on the board and can pay the class."""
        unit, amount = LEAST.get(pay, ("w", 0))
        least = amount * (self.wage if unit == "w" else self.horse)
        return [
            p
            for p in self.posters
            if voice in p.voices
            and (p.kind in ("office", "anon") or f"poster:{p.name.en}" not in self.used)
            and (pay in ("kind", "none") or means(self.s, p.kind, p.key) >= least)
        ]

    def voices(self, kind: Kind) -> list[tuple[str, list[Poster]]]:
        """The voices of a kind that somebody here can take, with who can. In a theocracy the
        notices of the authorities and the watch go through the temple."""
        found: list[tuple[str, list[Poster]]] = []
        for voice in kind.voices:
            if "theocracy" in self.tags and voice in ("decree", "watch"):
                voice = "temple"
            who = self.free(voice, kind.pay)
            if who and all(voice != v for v, _ in found):
                found.append((voice, who))
        return found

    def reward(
        self, pay: str, poster: Poster, info: Mapping[str, str], voice: str
    ) -> tuple[int, LocalizedText]:
        if pay == "none":
            return 0, LocalizedText()
        cap = means(self.s, poster.kind, poster.key) if pay != "kind" else 0
        if pay == "kind" or (
            poster.standing == "poor" and pay in ("errand", "small") and self.rng.random() < 0.4
        ):
            return 0, self.pair(np.IN_KIND, frozenset({"child"} if voice == "child" else ()))
        if pay == "fine":
            fine = int(info.get("fine", "0"))
            base = max(fine, self.wage * 20 if not fine else 3 * self.wage)
            amount = min(base * self.rng.uniform(0.8, 1.6), 1.5 * self.horse)
        else:
            unit, low, high = PAY[pay]
            amount = self.rng.uniform(low, high) * (self.wage if unit == "w" else self.horse)
        copper = min(nice(amount), cap)
        assert self.s.prices is not None
        return copper, show_both(copper, self.s.prices.currency)

    def signature(self, poster: Poster) -> LocalizedText:
        if poster.kind == "person":
            p = next(p for p in self.s.society.people if p.id == poster.key)
            return LocalizedText(f"{p.name}, {p.profession.en}", f"{p.name}, {p.profession.es}")
        if poster.kind == "tavern":
            return poster.name
        return LocalizedText(upper_first(poster.name.en), upper_first(poster.name.es))

    def compose(
        self,
        kind_key: str,
        category: str,
        voice: str,
        poster: Poster,
        subject: tuple[str, str],
        body: tuple[str, str],
        pay: str,
        extra: frozenset[str] = frozenset(),
        fixed: Mapping[str, tuple[str, str]] | None = None,
    ) -> Notice:
        """A whole notice from its parts."""
        if poster.kind not in ("office", "anon"):
            self.used.add(f"poster:{poster.name.en}")
        opening = self.fresh(np.OPENINGS, (voice,), extra)
        closing = self.fresh(np.CLOSINGS, (voice,), extra)
        texts = " ".join((opening.en, body[0], closing.en, subject[0],
                          opening.es, body[1], closing.es, subject[1]))  # fmt: skip
        en, es, target, info = self.words(texts)
        en["poster"], es["poster"] = poster.name.en, poster.name.es
        if poster.kind == "faction":
            en["poster"] = _article_en(poster.name.en)
        if poster.kind == "faction":
            en["fac"], es["fac"] = _article_en(poster.name.en), poster.name.es
            en["fac_up"], es["fac_up"] = (upper_first(poster.name.en), upper_first(poster.name.es))
            en["de_fac"], en["a_fac"] = f"of {en['fac']}", en["fac"]
            es["de_fac"] = with_article_es("de", poster.name.es)
            es["a_fac"] = with_article_es("a", poster.name.es)
        if poster.kind == "tavern":
            en["tavern"], es["tavern"] = poster.name.en, poster.name.es
            es["de_tavern"] = with_article_es("de", poster.name.es)
        for mark, (word_en, word_es) in (fixed or {}).items():
            en[mark], es[mark] = word_en, word_es
        more = frozenset({"bounty_crime"} if "lcrime" in en else ())
        title_extra = extra | ({"crime"} if more else frozenset())
        title_tags = (self.tags - {"crime", "wild"}) | title_extra
        if kind_key in ("asking", "find_person", "find_item"):
            title_tags |= {"news"}
        if category == "bounty" and not more:
            title_tags |= {"wild"} if {"beast", "raider", "wbeast"} & set(en) else set()
        titles = [p for p in pieces(np.TITLES) if p.head in ("*", category) and fits(p, title_tags)]
        titles = [p for p in titles if p.en not in self.used] or titles
        title = self.pick(titles, [1 if p.head == "*" else 3 for p in titles])
        self.used.add(title.en)

        written = []
        for i, language in enumerate(LANGUAGES):
            words = en if i == 0 else es
            read = lambda t, lang=language, w=words: self.write(t, lang, w, poster.gender, target)  # noqa: E731
            what = read(subject[i])
            if not subject[i].startswith("{target}"):
                what = lower_first(what)
            head = (
                title.text(language)
                .replace("{subject}", what)
                .replace("{Subject}", upper_first(what))
            )
            parts = (opening.text(language), body[i], closing.text(language))
            written.append((read(head), " ".join(read(part) for part in parts)))

        amount, shown = self.reward(pay, poster, info, voice)
        deadline = LocalizedText()
        chance = DEADLINE_CHANCE / 3 if category == "odd" else DEADLINE_CHANCE
        if self.rng.random() < chance:
            tags = title_extra | ({"feast"} if "feast" in en else set())
            tags |= {"item"} if "item" in en else set()
            tags |= {"armed"} if kind_key.startswith(ARMED) else set()
            tags |= {"named"} if kind_key in ("wanted_thief", "wanted_fled") else set()
            pool = [
                p
                for p in pieces(np.DEADLINES)
                if p.head in (("odd",) if category == "odd" else ("*", category))
                and fits(p, (self.tags - {"feast", "crime"}) | tags)
                and p.en not in self.used
            ]
            piece = self.pick(pool, [3 if p.head != "*" or p.need else 1 for p in pool])
            self.used.add(piece.en)
            deadline = LocalizedText(
                self.write(piece.en, Language.EN, en, poster.gender, target),
                self.write(piece.es, Language.ES, es, poster.gender, target),
            )
        return Notice(
            key=kind_key,
            category=category,
            voice=voice,
            title=LocalizedText(written[0][0], written[1][0]),
            text=LocalizedText(written[0][1], written[1][1]),
            signed=self.signature(poster),
            poster_kind=poster.kind,
            poster_id=poster.key,
            reward=amount,
            reward_text=shown,
            deadline=deadline,
            town=info.get("town", ""),
            route=info.get("route", ""),
        )

    # -- the ties and the truths ---------------------------------------------------------------

    def truth_of(self, block: str, words: Mapping[str, tuple[str, str]]) -> LocalizedText:
        piece = self.fresh(block)
        out = []
        for i, language in enumerate(LANGUAGES):
            slots = {k: v[i] for k, v in words.items()}
            out.append(self.write(piece.text(language), language, slots, "m", "m"))
        return LocalizedText(out[0], out[1])

    def goal_notice(self) -> Notice | None:
        """A faction's errand: a notice that is one step of its aim. A hidden faction posts it
        with no name."""
        aims = [f for f in self.s.society.factions if f.goal]
        self.rng.shuffle(aims)
        for f in aims:
            if f.public:
                who = [p for p in self.free("faction", "job") if p.key == f.id]
                voice = "faction"
            else:
                who, voice = self.free("anon", "job"), "anon"
            if who:
                notice = self.compose(
                    "errand", "request", voice, who[0], self._pair(np.ERRAND_SUBJECTS),
                    self._pair(np.ERRAND), "job",
                )  # fmt: skip
                notice.tie = "faction"
                notice.truth = self.truth_of(np.GOAL_TRUTHS, self._faction_words(f))
                return notice
        return None

    def _pair(self, block: str) -> tuple[str, str]:
        piece = self.fresh(block)
        return piece.en, piece.es

    def _faction_words(self, f: Faction) -> dict[str, tuple[str, str]]:
        en, es = _article_en(f.name.en), f.name.es
        return {
            "fac": (en, es),
            "fac_up": (upper_first(en), upper_first(es)),
            "a_fac": (en, with_article_es("a", es)),
            "de_fac": (f"of {en}", with_article_es("de", es)),
            "goal": (f.goal.en, _clause_es(f.goal.es)),
            "method": (f.method.en, f.method.es),
        }

    def hook_notice(self) -> Notice | None:
        """A notice about a rumour: the game master is told which, and what the poster is."""
        if not self.s.hooks:
            return None
        number = self.rng.randrange(len(self.s.hooks))
        rumour = self.s.hooks[number].rumour
        voices = [v for v in ("neighbour", "anon", "merchant", "scholar") if self.free(v, "small")]
        voice = self.pick(voices)
        poster = self.pick(self.free(voice, "small"))

        def quoted(text: str) -> str:
            text = text.rstrip().removesuffix(".")
            return text.replace("«", "“").replace("»", "”").replace('"', "'")

        notice = self.compose(
            "asking", "request", voice, poster, self._pair(np.ASKING_SUBJECTS),
            self._pair(np.ASKING), "small",
            fixed={"rumour": (quoted(rumour.en), quoted(rumour.es))},
        )  # fmt: skip
        notice.tie = "hook"
        notice.truth = self.truth_of(np.HOOK_TRUTHS, {"n": (str(number + 1), str(number + 1))})
        return notice

    def ties(self) -> list[Notice]:
        makers = [self.goal_notice, self.hook_notice]
        if self.rng.random() >= GOAL_CHANCE:
            makers.reverse()
        found = makers[0]()
        if found is None:
            other = makers[1]()
            return [other] if other else []
        second = makers[1]() if self.rng.random() < SECOND_TIE_CHANCE else None
        return [found, second] if second else [found]

    def plain_truth(self, kind: Kind, notice: Notice) -> LocalizedText:
        """What is behind an ordinary notice, for some of them."""
        if self.rng.random() >= TRUTH_CHANCE:
            return LocalizedText()
        target = "f" if re.search(r"\b(her|la)\b", notice.text.en) else "m"
        extra = {"wild"} if "beast" in kind.key else set()
        if kind.pay == "fine" and any("{lcrime}" in t[0] for t in kind.texts):
            extra.add("crime")
        if any("{item}" in text for pair in kind.texts for text in pair):
            extra.add("item")
        if kind.key in WRITTEN:
            extra.add("written")
        if notice.reward:
            extra.add("paid")
        tags = (self.tags - {"wild", "crime"}) | extra
        generic = [
            (p.en, p.es)
            for p in pieces(np.TRUTHS)
            if p.head == kind.category and fits(p, tags) and p.en not in self.used
        ]
        own = [t for t in kind.truths if t[0] not in self.used]
        pool = own if own and (self.rng.random() < 0.5 or not generic) else generic
        if not pool:
            return LocalizedText()
        en, es = self.pick(pool)
        self.used.add(en)
        out = []
        for language, text in zip(LANGUAGES, (en, es), strict=True):
            slots = {
                "town": self.s.name,
                "de_town": town_es("de", self.s.name),
            }
            if "{spot}" in text:
                spot = self.pair(np.SPOTS)
                slots["spot"] = spot.get(language)
            out.append(self.write(text, language, slots, "m", target))
        return LocalizedText(out[0], out[1])

    # -- the board -----------------------------------------------------------------------------

    def wanted(self, count: int, have: Counter) -> list[str]:
        """The categories of the other notices: every one of them at least once."""
        found = [c for c in CATEGORIES if not have[c]][:count]
        have = have + Counter(found)
        while len(found) < count:
            open_ = [c for c in CATEGORIES if have[c] < CATEGORY_MOST[c]]
            category = self.pick(open_, [CATEGORY_WEIGHT[c] for c in open_])
            found.append(category)
            have[category] += 1
        self.rng.shuffle(found)
        return found

    def notice(self, category: str, taken: set[str]) -> Notice | None:
        pool = [
            (k, v)
            for k in kinds()
            if k.category == category and k.key not in taken and fits(k, self.tags)
            for v in [self.voices(k)]
            if v
        ]
        if not pool:
            return None
        # a kind about this place counts for more than one that would hang anywhere
        weights = [
            6 if any("war_now" in g for g in k.need) else 3 if k.need else 1 for k, _ in pool
        ]
        kind, voices = self.pick(pool, weights)
        taken.add(kind.key)
        voice, who = self.pick(voices)
        poster = self.pick(who)
        body = self.pick(kind.texts)
        fixed = {}
        if kind.key in ("escort_sea",):
            fixed = self._destination(sea=True)
        elif "{dest}" in body[0]:
            fixed = self._destination(sea=False)
        notice = self.compose(
            kind.key, category, voice, poster, kind.subject, body, kind.pay, fixed=fixed
        )
        if "dest" in fixed:
            notice.town = fixed["dest"][0]
            notice.route = fixed["way"][0]
        notice.truth = self.plain_truth(kind, notice)
        return notice

    def _destination(self, *, sea: bool) -> dict[str, tuple[str, str]]:
        name, way_en, way_es = self.destination(sea)
        return {"dest": (name, name), "way": (way_en, way_es)}

    def board(self) -> tuple[bool, LocalizedText]:
        """Whether there is a board (a small village may only have word at the well) and where."""
        hamlet = "hamlet" in self.tags
        if hamlet and self.rng.random() < 0.7:
            return False, LocalizedText(
                "There is no board: word is passed at the well",
                "No hay tablón: las noticias corren de boca en boca junto al pozo",
            )
        place = self.fresh(np.PLACES)
        slots: list[dict[str, str]] = [{}, {}]
        if "{tavern}" in place.en or "{de_tavern}" in place.es:
            assert self.s.food is not None
            name = self.pick(self.s.food.taverns).name
            slots = [{"tavern": name.en}, {"de_tavern": with_article_es("de", name.es)}]
        text = LocalizedText(
            *(
                self.write(place.text(lang), lang, slots[i], "m", "m")
                for i, lang in enumerate(LANGUAGES)
            )
        )
        return True, text


def build_notices(s: Settlement) -> NoticeBoard:
    """The board of a finished settlement, after its history."""
    with using_towns_of(s):
        w = _Writer(s)
        written, where = w.board()
        if "theocracy" in w.tags:
            written = True
            where = LocalizedText("On the temple door", "En la puerta del templo")
        count = w.rng.randint(*COUNT[s.settlement_type])
        if "hamlet" in w.tags:
            count = 4
        notices = w.ties()
        taken: set[str] = set()
        for category in w.wanted(count - len(notices), Counter(n.category for n in notices)):
            found = w.notice(category, taken) or w.notice("job", taken) or w.notice("odd", taken)
            if found is not None:
                notices.append(found)
        w.rng.shuffle(notices)
        if "theocracy" in w.tags:
            for n in notices:
                n.seal = LocalizedText(
                    "Posted with the leave of the temple.", "Colgado con licencia del templo."
                )
        return NoticeBoard(written, where, notices)


# -- the sections ------------------------------------------------------------------------------


def notices_master(s: Settlement, language: Language) -> str:
    """What is behind the notices, for the game master; nothing without it."""
    board = s.notices
    if board is None:
        return ""
    lines = [
        f"- {n.title.get(language)}: {n.truth.get(language)}"
        for n in board.items
        if n.truth.get(language)
    ]
    return f"{MASTER_HEADING[language]}:\n" + "\n".join(lines) if lines else ""


def signed_line(n: Notice, language: Language) -> str:
    """Who posted it, the reward and the deadline, on one line."""
    lab = LABELS[language]
    parts = [f"{lab['signed']}: {n.signed.get(language)}"]
    if n.reward_text.get(language):
        parts.append(f"{lab['reward']}: {n.reward_text.get(language)}")
    if n.deadline.get(language):
        parts.append(f"{lab['until']}: {n.deadline.get(language)}")
    if n.place.get(language):
        parts.append(f"{lab['place']}: {n.place.get(language)}")
    return " · ".join(parts)


def text_of(n: Notice, language: Language) -> str:
    seal = n.seal.get(language)
    return f"{n.text.get(language)} {seal}" if seal else n.text.get(language)


def where_line(board: NoticeBoard, language: Language) -> str:
    where = board.where.get(language)
    if not board.written:
        return upper_first(where)
    return f"{LABELS[language]['where']}: {where}"


def notices_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report."""
    board = s.notices
    if board is None:
        return None
    items = tuple(
        Item(n.title.get(language), (text_of(n, language), signed_line(n, language)))
        for n in board.items
    )
    return Section(
        HEADING[language],
        (Items((Item(where_line(board, language)),)), Items(items)),
        "notices",
    )
