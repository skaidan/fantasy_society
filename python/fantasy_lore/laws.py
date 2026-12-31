"""Laws and punishments: the choice, the words and the section.

What is forbidden here, who judges and how, what a crime costs and how it really works. It all
comes from the settlement: its government (the state of an Azgaar world first), its law
enforcement and crime rate, its faith, walls, harbour, factions, festivals and the notes of its
trade. The money is that of the price list. ``docs/LAWS.md`` has the sources and the variables.

Everything random comes from ``derived_rng(seed, "laws")``, after the prices, the trade and the
food.
"""

from __future__ import annotations

import random
import re
from collections.abc import Sequence
from dataclasses import dataclass, replace
from functools import cache

from . import law_court_pieces as cp
from . import law_pieces as lp
from .coins import nice, show_both
from .dice import derived_rng
from .faction_agreement import grammar
from .festivals import Environment, environment
from .i18n import Language, LocalizedText, lower_first, upper_first, with_article_es
from .models import Faction, LawNote, LawRule, Laws, Penalty, Settlement, SettlementType
from .prices import CRIME, WEALTH, price_tags
from .report import Item, Items, Section
from .trade import _article_en

HEADING = {Language.EN: "LAWS AND PUNISHMENTS", Language.ES: "LEYES Y CASTIGOS"}
LABELS = {
    Language.EN: {
        "rules": "What is forbidden here", "justice": "Who judges, and how",
        "penalties": "Fines and sentences", "practice": "How it really works",
    },
    Language.ES: {
        "rules": "Qué está prohibido", "justice": "Quién juzga y cómo",
        "penalties": "Multas y castigos", "practice": "Cómo funciona de verdad",
    },
}  # fmt: skip
SECRET_HEADING = {Language.EN: "WHO IS BOUGHT", Language.ES: "QUIÉN ESTÁ COMPRADO"}
SECRET_NOTE = {
    Language.EN: "and who is bought",
    Language.ES: "y quién está comprado",
}

T = SettlementType
# (least, most) laws and penalties of a settlement, by type
RULES = {
    T.VILLAGE: (3, 4), T.TRADING_POST: (3, 4), T.FORTIFICATION: (3, 5), T.VILLA: (3, 5),
    T.CITY: (4, 6), T.CAPITAL: (4, 6),
}  # fmt: skip
PENALTIES = {
    T.VILLAGE: (4, 6), T.TRADING_POST: (4, 6), T.FORTIFICATION: (4, 6), T.VILLA: (4, 7),
    T.CITY: (5, 8), T.CAPITAL: (6, 8),
}  # fmt: skip
# What the leadership of a place makes of its government
GOVERNMENTS: dict[str, str] = {
    "Monarchy": "crown", "Absolute Monarchy": "crown", "Constitutional Monarchy": "crown",
    "Empire": "crown", "Royal Officer": "crown military",
    "Royal Republic": "republic", "Republic": "republic", "Democracy": "republic",
    "Representative Democracy": "republic", "Elected leader": "republic",
    "Council": "council", "Council of elders": "council", "Local council": "council",
    "Council of Houses": "council", "Oligarchy": "council", "Mixed": "council",
    "Local lord/lady": "lord", "Hereditary ruler": "lord", "Hereditary elder": "lord",
    "Local Noble": "lord", "Elder/Leader": "lord",
    "Theocracy": "theocracy", "Anarcho-syndicalist commune": "anarchy",
    "No leader": "leaderless", "No formal leader": "leaderless", "Autonomous": "leaderless",
    "Criminal/Underworld": "underworld", "Merchant prince": "merchant",
    "Charismatic leader": "charismatic", "Autocracy": "autocracy",
    "Military Commander": "military", "Mercenary Captain": "military",
}  # fmt: skip
STATE_FORMS = {
    "monarchy": "crown", "republic": "republic", "theocracy": "theocracy", "union": "council",
    "anarchy": "anarchy",
}  # fmt: skip
STRONG_ENFORCEMENT = frozenset(
    {"Strong", "Overwhelming", "Overwhelming presence", "Well-equipped guard", "Elite guard",
     "Army garrison", "Extensive guard", "Overwhelming military presence"}
)  # fmt: skip
GOVERNMENT_TOKENS = frozenset(
    {"crown", "lord", "council", "republic", "theocracy", "anarchy", "leaderless", "underworld",
     "merchant", "charismatic", "autocracy", "military"}
)  # fmt: skip
# Days of work a fine is worth, by severity (capital crimes are not paid)
FINE_DAYS = {1: (1, 3), 2: (5, 12), 3: (30, 70)}
# Crimes whose fine is the price of a beast, and how many of them
BEASTS = {"horse": ("horse", (1.0, 1.5, 2.0)), "cattle": ("mule", (2.0, 3.0))}
FINE_CAP = 2.5  # no fine is worth more than this many horses
DEFAULT_WAGE, DEFAULT_HORSE = 20, 7500


@dataclass(frozen=True)
class Piece:
    """One line of a table: the conditions (groups of which all must hold), the text in both
    languages and, for a law, its theme and the key of the trade note that tells it."""

    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str
    head: tuple[str, ...] = ()  # theme of a law or reason, severity and tags of a crime
    note: str = ""
    reasons: tuple[tuple[str, str], ...] = ()  # of a law: its own, (English, Spanish)

    @property
    def key(self) -> str:
        return self.note or re.sub(r"[^a-z0-9]+", "_", self.en.lower()).strip("_")[:48]


def _conditions(tokens: Sequence[str]) -> tuple[tuple[tuple[str, ...], ...], tuple[str, ...]]:
    need = tuple(tuple(t.split("|")) for t in tokens if t != "-" and not t.startswith("!"))
    return need, tuple(t[1:] for t in tokens if t.startswith("!"))


@cache
def parse(block: str, heads: int = 0) -> tuple[Piece, ...]:
    """The pieces of a table. ``heads`` words before the conditions are kept apart."""
    found: list[Piece] = []
    for line in block.strip().splitlines():
        if not line or line.startswith("#"):
            continue
        if line.startswith("+ "):
            en, es = (part.strip() for part in line[2:].split(" || "))
            found[-1] = replace(found[-1], reasons=(*found[-1].reasons, (en, es)))
            continue
        first, en, es = (part.strip() for part in line.split(" || "))
        words = first.split()
        head, rest = words[:heads], words[heads:]
        note = ""
        if rest and rest[0].startswith("="):
            note, rest = rest[0][1:], rest[1:]
        need, avoid = _conditions(rest)
        found.append(Piece(need, avoid, en, es, tuple(head), note))
    return tuple(found)


def laws() -> tuple[Piece, ...]:
    return parse(lp.LAWS, 1)


def crimes() -> tuple[Piece, ...]:
    return parse(cp.CRIMES, 2)


def punishments() -> tuple[Piece, ...]:
    """Head: the severity; a second number (a punishment for two) is one of the conditions."""
    found = []
    for p in parse(cp.PUNISHMENTS, 1):
        levels = list(p.head)
        need = list(p.need)
        while need and need[0][0].isdigit():
            levels.append(need.pop(0)[0])
        found.append(Piece(tuple(need), p.avoid, p.en, p.es, tuple(levels)))
    return tuple(found)


def law_tags(s: Settlement) -> frozenset[str]:
    """Everything true of the place that a piece may ask for."""
    env = environment(s)
    return _tags(s, env)


def _tags(s: Settlement, env: Environment) -> frozenset[str]:
    tags = set(price_tags(s))
    tags.update(f"fac:{kind}" for kind in env.factions)
    # the government: the form of the state of a world first, then the leadership of the place
    tags -= {"theocracy", "monarchy", "republic", "council"}
    gov = set(GOVERNMENTS.get(s.leadership.label, "").split())
    world = s.world
    form = ""
    if world is not None and world.state is not None and world.state.form:
        form = STATE_FORMS.get(world.state.form.strip().lower(), "")
    if form == "anarchy" or "anarchy" in gov:
        gov = {"anarchy"}
    elif form:
        # the state's form rules out a sovereign of another kind
        gov -= {
            "crown": {"republic"},
            "republic": {"crown"},
            "theocracy": {"crown", "republic"},
        }.get(form, set())
        gov.add(form)
    tags |= gov
    if s.settlement_type is T.FORTIFICATION:
        tags.update(("fort", "war", "walls"))
    if tags & {"coast", "port", "island"}:
        tags.add("harbour")
    enforcement = s.law_enforcement.label
    if enforcement == "None":
        tags.add("noenf")
    else:
        tags.add("watch")  # a fortification has its garrison
        if enforcement in STRONG_ENFORCEMENT or s.settlement_type is T.FORTIFICATION:
            tags.add("strong")
    if enforcement == "Sheriff":
        tags.add("sheriff")
    crime = CRIME.get(s.crime_rate.label, 1.0)
    if crime != 1.0:
        tags.add("lawless" if crime > 1.0 else "quiet")
    wealth = WEALTH.get(s.wealth.label, 1.0)
    if wealth >= 1.15 or any(d.character == "Rich" for d in s.districts):
        tags.add("rich")
    if wealth <= 0.9 or any(d.character == "Poor" for d in s.districts):
        tags.add("poor")
    if "noble" in env.factions or any(f.standing == "noble" for f in s.society.families):
        tags.add("noble")
    if s.festivals:
        tags.add("fest")
    if env.deity:
        tags.add("deity")
    if "grove" in env.tags:
        tags.add("grove")
    if "law" in env.people:
        tags.add("lawman")
    if any(not f.public for f in s.society.factions):
        tags.add("hid")
    return frozenset(tags)


def fits(piece: Piece, tags: frozenset[str] | set[str]) -> bool:
    return all(any(t in tags for t in group) for group in piece.need) and not any(
        t in tags for t in piece.avoid
    )


def _kinds_of(piece: Piece) -> list[str]:
    """The kinds of faction a piece asks for, in the order it asks."""
    return [t[4:] for group in piece.need for t in group if t.startswith("fac:")]


class _Judge:
    """The stream of the section, what the place is and who can be named."""

    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.env = environment(s)
        self.tags = _tags(s, self.env)
        self.rng: random.Random = derived_rng(s.seed if s.seed is not None else 0, "laws")
        self.feast = self.rng.choice(s.festivals).name if s.festivals else None
        prices = {p.key: p.copper for p in s.prices.items} if s.prices is not None else {}
        self.prices = prices
        self.wage = prices.get("hand", DEFAULT_WAGE)
        self.horse = prices.get("horse", DEFAULT_HORSE)

    def pick(self, pool: Sequence[Piece], weights: Sequence[float] | None = None) -> Piece:
        return self.rng.choices(pool, weights)[0]

    def weight(self, p: Piece) -> int:
        tokens = {t for group in p.need for t in group}
        return 6 if tokens & GOVERNMENT_TOKENS & self.tags else 3 if tokens else 1

    def weighted(self, pool: Sequence[Piece]) -> Piece:
        """A piece of the pool; one that is about this place counts for more, and one about its
        government or its faction much more."""
        return self.pick(pool, [self.weight(p) for p in pool])

    def marks(self, faction: Faction | None) -> tuple[dict[str, str], dict[str, str]]:
        en: dict[str, str] = {}
        es: dict[str, str] = {}
        if faction is not None:
            name_en, name_es = _article_en(faction.name.en), faction.name.es
            en.update(fac=name_en, Fac=upper_first(name_en))
            es.update(
                fac=name_es,
                Fac=upper_first(name_es),
                de_fac=with_article_es("de", name_es),
                a_fac=with_article_es("a", name_es),
                g=grammar(name_es),
            )
        if self.feast is not None:
            day_en, day_es = self.feast.en, self.feast.es
            day_en = "the " + day_en[4:] if day_en.startswith("The ") else day_en
            whole = day_en.startswith(("the Day", "the Night", "the Eve"))
            en.update(feast=day_en, day=day_en if whole else f"the day of {day_en}")
            article, _, rest = day_es.partition(" ")
            if rest.startswith(("Día", "Noche", "Víspera")):
                es.update(day=f"{article.lower()} {rest}")
            else:
                es.update(day=f"el día {with_article_es('de', day_es)}")
            es.update(feast=lower_first(day_es), a_feast=with_article_es("a", lower_first(day_es)))
        if self.env.deity:
            en["deity"] = es["deity"] = self.env.deity
        return en, es

    def say(self, piece: Piece, faction: Faction | None = None, judge: str = "") -> LocalizedText:
        en, es = self.marks(faction)
        en["judge"] = es["judge"] = judge
        return LocalizedText(upper_first(piece.en.format(**en)), upper_first(piece.es.format(**es)))

    def public_faction(self, piece: Piece) -> Faction | None:
        """The public faction a piece is about, if the place has one of a kind it asks for."""
        for kind in _kinds_of(piece):
            if kind in self.env.factions:
                return self.env.factions[kind][0]
        return None


# -- what is forbidden ----------------------------------------------------------------------------


def _rules(j: _Judge) -> list[LawRule]:
    s = j.s
    count = j.rng.randint(*RULES[s.settlement_type])
    notes = [n.text.en for n in s.trade.notes if not n.secret] if s.trade is not None else []
    told = [key for start, key in lp.NOTE_LAWS.items() if any(start in n for n in notes)]
    by_note = {p.note: p for p in laws() if p.note}
    chosen = [by_note[key] for key in told]
    pool = [p for p in laws() if fits(p, j.tags) and p not in chosen]
    while len(chosen) < count and pool:
        themes = {p.head[0] for p in chosen}
        fresh = [p for p in pool if p.head[0] not in themes] or pool
        law = j.weighted(fresh)
        chosen.append(law)
        pool.remove(law)
    j.rng.shuffle(chosen)
    found: list[LawRule] = []
    for law in chosen:
        faction = j.public_faction(law)
        en, es = j.rng.choice(law.reasons)
        why = Piece((), (), en, es)
        found.append(LawRule(law.key, j.say(law, faction), j.say(why, faction)))
    return found


# -- who judges -----------------------------------------------------------------------------------


def _justice(j: _Judge) -> list[LocalizedText]:
    main = [p for p in parse(cp.COURTS) if fits(p, j.tags)]
    found = [j.say(j.weighted(main))]
    found.append(j.say(j.weighted([p for p in parse(cp.EVIDENCE) if fits(p, j.tags)])))
    extra = [p for p in parse(cp.EXTRA_COURTS) if fits(p, j.tags)]
    if extra and j.rng.random() < 0.5:
        second = j.weighted(extra)
        found.append(j.say(second, j.public_faction(second)))
    return found


# -- the sentences --------------------------------------------------------------------------------


def _fine(j: _Judge, severity: int, tags: tuple[str, ...]) -> int:
    for beast, (item, times) in BEASTS.items():
        if beast in tags:
            base = j.prices.get(item, j.horse)
            return nice(min(base * j.rng.choice(times), j.horse * FINE_CAP))
    days = j.rng.randint(*FINE_DAYS[min(severity, 3)])
    factor = (1.25 if "rich" in j.tags else 1.0) * (1.2 if "lawless" in j.tags else 1.0)
    return nice(min(j.wage * days * factor, j.horse * FINE_CAP))


def _crime_tags(crime: Piece) -> tuple[str, ...]:
    """The tags of a crime, plus the beast that sets its fine."""
    tags = crime.head[1].split(",")
    if "horse" in crime.en.lower():
        tags.append("horse")
    if "cattle" in crime.en.lower():
        tags.append("cattle")
    return tuple(tags)


def _crimes(j: _Judge) -> list[Piece]:
    count = j.rng.randint(*PENALTIES[j.s.settlement_type])
    pool = [p for p in crimes() if fits(p, j.tags)]
    chosen: list[Piece] = []

    def take(options: list[Piece]) -> None:
        options = [p for p in options if p not in chosen]
        if options and len(chosen) < count:
            chosen.append(j.weighted(options))

    take([p for p in pool if "theft" in _crime_tags(p)])
    take([p for p in pool if p.head[0] == "4"])
    take([p for p in pool if "violence" in _crime_tags(p) and p.head[0] != "4"])
    while len(chosen) < count and len(chosen) < len(pool):
        # one worst crime is enough: the rest are what happens every week
        take([p for p in pool if p.head[0] != "4"] or pool)
    return sorted(chosen, key=lambda p: (p.head[0], crimes().index(p)))


def _penalties(j: _Judge) -> list[Penalty]:
    found = []
    used: set[str] = set()
    for crime in _crimes(j):
        severity, tags = int(crime.head[0]), _crime_tags(crime)
        have = j.tags | {f"crime:{t}" for t in tags}
        pool = [p for p in punishments() if crime.head[0] in p.head and fits(p, have)]
        if "horse" in tags or "cattle" in tags:
            # a beast is paid for to its owner, not to a temple
            pool = [p for p in pool if "{fine}" in p.en and "temple" not in p.en]
        fresh = [p for p in pool if p.en not in used] or pool
        # the gallows is the usual end of the worst crimes where there is one
        sentence = j.pick(fresh, [j.weight(p) * (5 if "gallows" in p.en else 1) for p in fresh])
        used.add(sentence.en)
        fine = _fine(j, severity, tags) if "{fine}" in sentence.en else 0
        money = LocalizedText()
        if fine and j.s.prices is not None:
            money = show_both(fine, j.s.prices.currency)
        text = LocalizedText(sentence.en.format(fine=money.en), sentence.es.format(fine=money.es))
        found.append(Penalty(LocalizedText(crime.en, crime.es), text, severity, fine))
    return found


# -- how it really works --------------------------------------------------------------------------


def _practice(j: _Judge) -> list[LawNote]:
    public = [p for p in parse(cp.PRACTICE) if fits(p, j.tags)]
    first = j.weighted(public)
    found = [LawNote(j.say(first))]
    if j.rng.random() < 0.35:
        found.append(LawNote(j.say(j.weighted([p for p in public if p != first]))))
    factions = sorted(j.s.society.factions, key=lambda f: (-f.influence, f.id))
    secret_tags = set(j.tags) | {f"fac:{f.kind}" for f in factions}
    secrets = [p for p in parse(cp.SECRET_PRACTICE) if fits(p, secret_tags)]
    shady = secret_tags & {"lawless", "hid", "fac:criminal", "fac:smugglers"}
    if secrets and (shady or j.rng.random() < 0.3):
        line = j.weighted(secrets)
        kinds = _kinds_of(line)
        if ("hid",) in line.need:
            faction: Faction | None = next(f for f in factions if not f.public)
        else:
            faction = next((f for f in factions if f.kind in kinds), None)
        judge = ""
        if "{judge}" in line.en:
            judge = j.env.people["law"][0].name
        found.append(LawNote(j.say(line, faction, judge), True))
    return found


def build_laws(s: Settlement) -> Laws:
    """The laws of a finished settlement, after its prices and trade."""
    j = _Judge(s)
    return Laws(_rules(j), _justice(j), _penalties(j), _practice(j))


# -- the sections ---------------------------------------------------------------------------------


def laws_master(s: Settlement, language: Language) -> str:
    """Who is bought, for the game master; nothing without it."""
    notes = s.laws.practice if s.laws is not None else []
    lines = [f"- {n.text.get(language)}" for n in notes if n.secret]
    return f"{SECRET_HEADING[language]}:\n" + "\n".join(lines) if lines else ""


def laws_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report; the secrets are told to the game master only."""
    code = s.laws
    if code is None:
        return None
    lab = LABELS[language]
    rules = tuple(Item(r.law.get(language), (r.why.get(language),)) for r in code.rules)
    justice = tuple(Item(x.get(language)) for x in code.justice)
    penalties = tuple(
        Item(f"{p.crime.get(language)}: {p.sentence.get(language)}.") for p in code.penalties
    )
    practice = tuple(Item(n.text.get(language)) for n in code.practice if not n.secret)
    return Section(
        HEADING[language],
        (
            Items(rules, lab["rules"], "colon"),
            Items(justice, lab["justice"], "colon"),
            Items(penalties, lab["penalties"], "colon"),
            Items(practice, lab["practice"], "colon"),
        ),
    )
