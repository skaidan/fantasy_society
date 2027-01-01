"""The faith of a settlement: its gods, tenets, holy days, clergy and neighbours.

Its name and deity come from the world when there is one (the form and type of the Azgaar
religion drive the choices; its note is never read), otherwise from patterns that fit the size and
the land. The holy days sit on the festivals of the sheet, the clergy are the people of the sheet,
and the forbidden thing and the game master's ties point at its laws, notices, legends and
factions. ``docs/FAITH.md`` has the design; the texts are in ``faith.pieces``, ``faith.clergy``
and ``faith.minor``. All of it is original.

Everything random comes from ``derived_rng(seed, "faith:<type>")``, after the weather.
"""

from __future__ import annotations

import random
import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from ..dice import derived_rng
from ..festivals import SEASONS, environment
from ..i18n import (
    Language,
    LocalizedText,
    contract_es,
    district_name,
    euphony_es,
    town_es,
    upper_first,
    with_article_es,
)
from ..laws.build import law_tags, laws
from ..models import Faction, Faith, HolyDay, Person, Settlement, SettlementType
from ..report import Fields, Item, Items, Section
from ..world import using_towns_of, world_towns
from . import clergy as cl
from . import minor as mi
from . import pieces as fp

HEADING = {Language.EN: "FAITH", Language.ES: "LA FE"}

MASTER_HEADING = {Language.EN: "SECRETS OF THE FAITH", Language.ES: "SECRETOS DE LA FE"}

MASTER_NOTE = {
    Language.EN: "and what the faith keeps quiet",
    Language.ES: "y lo que calla la fe",
}

LABELS = {
    Language.EN: {
        "faith": "The faith here", "worshipped": "Worshipped", "about": "What it is about",
        "tenets": "Tenets", "forbids": "Forbidden", "days": "Holy days", "clergy": "Clergy",
        "people": "Faith and people", "others": "Other faiths", "secret": "Secret",
        "hook": "Hook",
    },
    Language.ES: {
        "faith": "La fe del lugar", "worshipped": "A quién se venera", "about": "De qué va",
        "tenets": "Preceptos", "forbids": "Lo prohibido", "days": "Días santos",
        "clergy": "Clero", "people": "La fe y la gente", "others": "Otras creencias",
        "secret": "Secreto", "hook": "Gancho",
    },
}  # fmt: skip

T = SettlementType

TENET_COUNT = {T.VILLAGE: (3, 4), T.TRADING_POST: (3, 4), T.FORTIFICATION: (3, 4),
               T.VILLA: (3, 4), T.CITY: (4, 5), T.CAPITAL: (4, 5)}  # fmt: skip
DAY_COUNT = {T.VILLAGE: (2, 3), T.TRADING_POST: (2, 3), T.FORTIFICATION: (2, 3),
             T.VILLA: (2, 3), T.CITY: (3, 4), T.CAPITAL: (3, 4)}  # fmt: skip
OTHER_COUNT = {T.VILLAGE: (0, 1), T.TRADING_POST: (1, 2), T.FORTIFICATION: (0, 1),
               T.VILLA: (0, 1), T.CITY: (1, 2), T.CAPITAL: (1, 2)}  # fmt: skip

# Festivals that are already religious: a holy day goes to them first
HOLY_FESTIVALS = ("holy_feast", "pilgrims_welcome", "grove_night", "bells_all", "elder_tree")

# The faction kinds that are about the faith
FAITH_FACTIONS = ("temple", "pilgrims", "followers", "cult", "heretics", "relic_dealers")

# Azgaar's words for the form of a religion, and the shape each one takes here
WORLD_SHAPES = {
    "monotheism": "one", "polytheism": "pantheon", "dualism": "dual", "ancestor worship":
    "ancestors", "shamanism": "spirits", "animism": "spirits", "totemism": "spirits",
    "nature worship": "spirits", "pantheism": "spirits", "non-theism": "teaching",
}  # fmt: skip

SHAPES = ("one", "pantheon", "dual", "ancestors", "spirits", "saint", "teaching")

# Weights of the shapes of an invented faith, by the kind of place
SHAPE_WEIGHTS = {
    "village": (2, 2, 1, 4, 4, 3, 1),
    "post": (3, 3, 2, 1, 2, 3, 1),
    "villa": (3, 3, 2, 2, 1, 2, 2),
    "city": (4, 4, 2, 1, 1, 2, 2),
    "capital": (4, 5, 2, 1, 0, 2, 2),
    "fort": (4, 2, 1, 2, 0, 4, 1),
    "underground": (2, 1, 1, 4, 5, 1, 1),
}

FORM_WEIGHTS = {
    "village": (6, 3, 1, 1),
    "post": (4, 5, 1, 1),
    "villa": (3, 6, 1, 1),
    "city": (1, 1, 0, 0),
    "capital": (0, 1, 0, 0),
    "fort": (3, 7, 0, 0),
}
FORMS = ("folk", "organized", "cult", "heresy")

MOODS = ("devout", "lukewarm", "split", "resentful", "rival", "court")

# The pieces of an invented name of a god
STARTS = ("Va", "Ol", "Se", "Ith", "Cae", "Do", "Ne", "Ul", "Ysa", "Ber", "Tal", "Ama", "Ori",
          "Lu", "Eth", "Sab", "Mor", "Aun")  # fmt: skip
ENDS = ("reth", "wen", "mir", "dra", "ssa", "lun", "vane", "orn", "iel", "una", "dash", "mora",
        "veth", "rin")  # fmt: skip

_SLOT = re.compile(r"\{([a-z_0-9]+)\}")


@dataclass(frozen=True)
class Row:
    head: str  # the mood or the kind of practice
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str


@cache
def rows(block: str, headed: bool = False) -> tuple[Row, ...]:
    """The rows of a block; ``headed`` when a word stands before the conditions."""
    found = []
    for line in block.strip().splitlines():
        first, en, es = (part.strip() for part in line.split(" || "))
        tokens = first.split()
        head = tokens.pop(0) if headed else ""
        need = tuple(tuple(t.split("|")) for t in tokens if t != "-" and not t.startswith("!"))
        avoid = tuple(t[1:] for t in tokens if t.startswith("!"))
        found.append(Row(head, need, avoid, en, es))
    return tuple(found)


def fits(row: Row, tags: set[str] | frozenset[str]) -> bool:
    return all(any(t in tags for t in group) for group in row.need) and not any(
        t in tags for t in row.avoid
    )


def _fill(template: str, slots: dict[str, str]) -> str:
    return _SLOT.sub(lambda m: slots[m.group(1)], template)


def _lower_article(name: str) -> str:
    """The article of a name mid-sentence ("the Old Stones", "las Piedras Viejas")."""
    article, space, rest = name.partition(" ")
    if article in ("The", "El", "La", "Los", "Las") and space:
        return f"{article.lower()} {rest}"
    return name


def _size(s: Settlement) -> str:
    return {T.VILLAGE: "village", T.TRADING_POST: "post", T.VILLA: "villa", T.CITY: "city",
            T.CAPITAL: "capital", T.FORTIFICATION: "fort"}[s.settlement_type]  # fmt: skip


def clergy_of(s: Settlement) -> list[Person]:
    """The people of the sheet who serve the faith: whoever leads worship and, in a theocracy,
    a ruler who is a priest."""
    theocracy = s.leadership.label == "Theocracy"
    return [p for p in s.society.people if p.role == "worship" or (theocracy and p.role == "ruler")]


class _Writer:
    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.rng: random.Random = derived_rng(
            s.seed if s.seed is not None else 0, f"faith:{s.settlement_type.value}"
        )
        env = environment(s)
        self.env = env
        self.clergy = clergy_of(s)
        self.size = _size(s)
        tags = set(env.tags) | set(law_tags(s))
        tags.add(self.size)
        if not s.worship_places:
            tags.add("home")
        if self.clergy:
            tags.add("clergy")
        self.used: set[str] = set()
        religion = s.world.religion if s.world is not None else None
        self.religion = religion
        self.form = self._form()
        self.shape = self._shape(tags)
        self.tags = frozenset(tags | {self.form, self.shape})
        gods: list[str] = []
        while len(gods) < 3:
            god = self.rng.choice(STARTS) + self.rng.choice(ENDS)
            if god not in gods:
                gods.append(god)
        self.gods = gods

    # -- choosing ------------------------------------------------------------------------------

    def _form(self) -> str:
        if self.religion is not None:
            kind = (self.religion.type or "").strip().lower()
            if kind in FORMS:
                return kind
        return self.rng.choices(FORMS, FORM_WEIGHTS[self.size])[0]

    def _shape(self, tags: set[str]) -> str:
        if self.religion is not None:
            form = (self.religion.form or "").strip().lower()
            if form in WORLD_SHAPES:
                return WORLD_SHAPES[form]
        key = "underground" if "underground" in tags else self.size
        return self.rng.choices(SHAPES, SHAPE_WEIGHTS[key])[0]

    def pick(self, pool: Sequence[Row], weight: int = 3) -> Row:
        """A row that fits and was not used; one made for this place counts for more."""
        found = [r for r in pool if fits(r, self.tags) and r.en not in self.used]
        row = self.rng.choices(found, [weight if r.need else 1 for r in found])[0]
        self.used.add(row.en)
        return row

    def count(self, table: dict[SettlementType, tuple[int, int]]) -> int:
        return self.rng.randint(*table[self.s.settlement_type])

    def text(
        self, en: str, es: str, slots: dict[str, tuple[str, str]] | None = None
    ) -> LocalizedText:
        name = self.s.name
        found = [
            {"town": name, "de_town": f"of {name}"},
            {"town": name, "de_town": town_es("de", name)},
        ]
        for slot, pair in (slots or {}).items():
            for i in (0, 1):
                found[i][slot] = pair[i]
        a, b = (_fill(t, d) for t, d in zip((en, es), found, strict=True))
        return LocalizedText(upper_first(a), upper_first(euphony_es(contract_es(b))))

    def say(self, row: Row, slots: dict[str, tuple[str, str]] | None = None) -> LocalizedText:
        return self.text(row.en, row.es, slots)

    # -- the parts -----------------------------------------------------------------------------

    def name(self) -> LocalizedText:
        if self.religion is not None:
            return LocalizedText(self.religion.name, self.religion.name)
        row = self.pick(rows(fp.NAMES), 2)
        god = self.gods[0]
        return self.say(row, {"god": (god, god)})

    def worshipped(self) -> LocalizedText:
        epithet = self.pick(rows(fp.EPITHETS))
        slots = {k: (g, g) for k, g in zip(("god", "god2", "god3"), self.gods, strict=True)}
        slots["e"] = (epithet.en, epithet.en)
        slots["es"] = (epithet.es, epithet.es)
        deity = self.religion.deity if self.religion is not None else None
        if deity:
            slots["deity"] = (deity, deity)
            return self.say(self.pick(rows(fp.WORSHIPPED_WORLD)), slots)
        return self.say(self.pick(rows(fp.WORSHIPPED)), slots)

    def tenets(self) -> list[LocalizedText]:
        pool = rows(fp.TENETS)
        chosen = []
        # a soldier's faith and a faith under the ground each say so at least once
        for tag in ("fort", "underground"):
            if tag in self.tags:
                chosen.append(self.pick([r for r in pool if any(tag in g for g in r.need)]))
        while len(chosen) < self.count(TENET_COUNT):
            chosen.append(self.pick(pool, 2))
        self.rng.shuffle(chosen)
        return [self.say(r) for r in chosen]

    def forbids(self) -> tuple[LocalizedText, str]:
        """A law of the faith on the sheet told as the faith's own, or else a ban of its own."""
        laws = self.s.laws
        keys = faith_law_keys()
        found = [r for r in laws.rules if r.key in keys] if laws is not None else []
        if found:
            rule = self.rng.choice(found)
            return (
                LocalizedText(
                    f"The faith and the law agree here: “{rule.law.en}”",
                    f"Aquí la fe y la ley van de la mano: «{rule.law.es}»",
                ),
                rule.key,
            )
        return self.say(self.pick(rows(fp.FORBIDS))), ""

    def dish(self) -> tuple[str, str] | None:
        food = self.s.food
        if food is None:
            return None
        pool = [d for d in food.dishes if d.kind == "festival"] or food.dishes
        if not pool:
            return None
        name = self.rng.choice(pool).name
        towns = (self.s.name, *world_towns(self.s.world))
        en, es = (t if t.startswith(towns) else t[:1].lower() + t[1:] for t in (name.en, name.es))
        return en, es

    def season_name(self, season: str, language: Language) -> str:
        weather = self.s.weather
        assert weather is not None
        title = next(e.title for e in weather.seasons if e.season == season)
        return title.get(language).lower()

    def holy_days(self) -> list[HolyDay]:
        wanted = self.count(DAY_COUNT)
        festivals = sorted(
            self.s.festivals, key=lambda f: (f.key not in HOLY_FESTIVALS, self.rng.random())
        )
        seasons = list(SEASONS)
        self.rng.shuffle(seasons)
        # the religious festivals first, then any festival of a season, then days of their own
        days: list[tuple[str, LocalizedText, str]] = []
        for f in festivals:
            holy = f.key in HOLY_FESTIVALS
            if f.season in seasons and len(days) < wanted and (holy or self.rng.random() < 0.75):
                days.append((f.season, f.name, f.key))
                seasons.remove(f.season)
        while len(days) < wanted:
            row = self.pick(rows(fp.DAY_NAMES), 2)
            days.append((seasons.pop(), self.say(row), ""))
        days.sort(key=lambda d: SEASONS.index(d[0]))
        pool = rows(fp.PRACTICES, True)
        found = []
        kinds: set[str] = set()
        dished = False
        for season, name, key in days:
            practice = self.pick([r for r in pool if r.head not in kinds], 2)
            kinds.add(practice.head)
            text = self.say(practice)
            if not dished and (dish := self.dish()) is not None:
                if practice.head == "fast":
                    extra = self.text(
                        "The fast is broken with {x}.", "El ayuno se rompe con {x}.", {"x": dish}
                    )
                else:
                    extra = self.text(
                        "Afterwards there is {x} on the table.",
                        "Después, a la mesa: {x}.",
                        {"x": dish},
                    )
                dished = True
                text = LocalizedText(f"{text.en} {extra.en}", f"{text.es} {extra.es}")
            when = LocalizedText(
                self.season_name(season, Language.EN), self.season_name(season, Language.ES)
            )
            found.append(HolyDay(name=name, season=season, when=when, text=text, festival=key))
        return found

    def clergy_text(self) -> LocalizedText:
        parts = [self.say(self.pick(rows(cl.ORDER)))]
        if self.clergy and "home" not in self.tags:
            en = ", ".join(f"{p.name} ({p.profession.en})" for p in self.clergy)
            es = ", ".join(f"{p.name} ({p.profession.es})" for p in self.clergy)
            serve = "Sirve aquí: {x}." if len(self.clergy) == 1 else "Sirven aquí: {x}."
            parts.append(self.text("Serving here: {x}.", serve, {"x": (en, es)}))
        parts.append(self.say(self.pick(rows(cl.WEAR))))
        parts.append(self.say(self.pick(rows(cl.PAY))))
        return LocalizedText(" ".join(p.en for p in parts), " ".join(p.es for p in parts))

    def public_faction(self, kinds: Sequence[str]) -> Faction | None:
        for kind in kinds:
            if kind in self.env.factions:
                return self.env.factions[kind][0]
        return None

    def mood(self) -> str:
        t = self.tags
        weights = dict(zip(MOODS, (4, 3, 2, 1, 1, 1), strict=True))
        if "poor" in t:
            weights["resentful"] += 3
        if "rich" in t:
            weights["lukewarm"] += 2
        if "lawless" in t:
            weights["split"] += 2
        if "theocracy" in t:
            weights["court"] += 8
        if self.public_faction(("temple",)) is not None:
            weights["devout"] += 2
            weights["court"] += 1
        if self.public_faction(("cult", "heretics")) is not None or self.form in ("cult", "heresy"):
            weights["rival"] += 4
        # only a mood with a main line and two signs that fit the place
        found = [
            m
            for m in MOODS
            if any(r.head == m and fits(r, t) for r in rows(cl.MOODS, True))
            and sum(r.head == m and fits(r, t) for r in rows(cl.SIGNS, True)) >= 2
        ]
        return self.rng.choices(found, [weights[m] for m in found])[0]

    def others(self) -> list[LocalizedText]:
        s = self.s
        low, high = OTHER_COUNT[s.settlement_type]
        shrines = [p.name for p in s.around if p.category == "shrine"]
        districts = [
            (district_name(d, Language.EN), district_name(d, Language.ES)) for d in s.districts
        ]
        places: list[tuple[str, str]] = [
            ("in the back room of a private house", "en la trastienda de una casa particular"),
            ("in a barn lent for the evening", "en un granero prestado por una tarde"),
        ]
        if "underground" in self.tags:
            places[1] = ("in a disused storeroom", "en una despensa abandonada")
        if shrines:
            name = self.rng.choice(shrines)
            places.insert(0, (f"at {_lower_article(name.en)}", f"en {_lower_article(name.es)}"))
        if districts:
            en, es = self.rng.choice(districts)
            places.insert(0, (f"in the district of {en}", f"en el distrito de {es}"))
        found = []
        for i in range(self.rng.randint(low, high)):
            row = self.pick(rows(mi.MINOR))
            where = places[i % len(places)]
            meet = self.text("They meet {x}.", "Se reúnen {x}.", {"x": where})
            line = self.say(row)
            found.append(LocalizedText(f"{line.en} {meet.en}", f"{line.es} {meet.es}"))
        return found

    def tie(self) -> LocalizedText | None:
        """A sentence that ties the hook to a notice, a legend or a faction of the sheet."""
        s = self.s
        options: list[tuple[tuple[tuple[str, str], ...], dict[str, tuple[str, str]]]] = []
        if s.notices is not None and s.notices.items:
            title = self.rng.choice(s.notices.items).title
            options.append((mi.TIE_NOTICE, {"title": (title.en, title.es)}))
        if s.legends:
            place = s.notable_places[self.rng.choice(s.legends).place].name
            en, es = _lower_article(place.en), _lower_article(place.es)
            slots = {"place": (en, es), "de_place": ("", with_article_es("de", es))}
            options.append((mi.TIE_LEGEND, slots))
        factions = [f for f in s.society.factions if f.kind in FAITH_FACTIONS] or s.society.factions
        if factions:
            name = self.rng.choice(factions).name
            options.append(
                (mi.TIE_FACTION, {"faction": (_lower_article(name.en), _lower_article(name.es))})
            )
        if not options:
            return None
        pool, slots = self.rng.choice(options)
        return self.text(*self.rng.choice(pool), slots)

    def master(self) -> tuple[LocalizedText, LocalizedText]:
        slots = {}
        if self.clergy:
            name = self.rng.choice(self.clergy).name
            slots["priest"] = (name, name)
        secret = self.say(self.pick(rows(mi.SECRETS), 2), slots)
        hook = self.say(self.pick(rows(mi.HOOKS), 2), slots)
        tie = self.tie()
        if tie is not None:
            hook = LocalizedText(f"{hook.en} {tie.en}", f"{hook.es} {tie.es}")
        return secret, hook

    # -- the whole -----------------------------------------------------------------------------

    def build(self) -> Faith:
        name = self.name()
        form, shape = fp.FORM_NAMES[self.form], fp.SHAPE_NAMES[self.shape]
        kind = LocalizedText(f"{form[0]} {shape[0]}", f"{form[1]} {shape[1]}")
        worshipped = self.worshipped()
        about = self.say(self.pick(rows(fp.ABOUT)))
        tenets = self.tenets()
        forbids, law = self.forbids()
        days = self.holy_days()
        clergy_text = self.clergy_text()
        mood = self.mood()
        relations = self.say(self.pick([r for r in rows(cl.MOODS, True) if r.head == mood]))
        signs = [r for r in rows(cl.SIGNS, True) if r.head == mood]
        found = [self.say(self.pick(signs)) for _ in range(self.rng.randint(1, 2))]
        faction = self.public_faction(("temple",))
        if faction is not None:
            en, es = _lower_article(faction.name.en), _lower_article(faction.name.es)
            found.append(
                self.text(
                    "In public, the faith has a champion: {x}.",
                    "En público, la fe tiene quien la defienda: {x}.",
                    {"x": (en, es)},
                )
            )
        others = self.others()
        secret, hook = self.master()
        return Faith(
            name=name,
            form=self.form,
            shape=self.shape,
            kind=kind,
            worshipped=worshipped,
            about=about,
            tenets=tenets,
            forbids=forbids,
            law=law,
            holy_days=days,
            clergy=[p.id for p in self.clergy],
            clergy_text=clergy_text,
            mood=mood,
            relations=relations,
            signs=found,
            others=others,
            secret=secret,
            hook=hook,
        )


@cache
def faith_law_keys() -> frozenset[str]:
    """The keys of the laws that are about the faith."""
    return frozenset(p.key for p in laws() if p.head[0] == "faith")


def build_faith(s: Settlement) -> Faith:
    """The faith of a finished settlement, after its weather."""
    with using_towns_of(s):
        return _Writer(s).build()


# -- the sections ------------------------------------------------------------------------------


def faith_blocks(s: Settlement, language: Language) -> list[tuple[str, tuple[str, ...]]]:
    """The public parts of the section as (label, lines): what every export writes."""
    faith = s.faith
    assert faith is not None
    lab = LABELS[language]

    def get(text: LocalizedText) -> str:
        return text.get(language)

    name = get(faith.name)
    head = f"{name}. {get(faith.kind)}."
    days = tuple(f"{get(d.name)} ({get(d.when)}): {get(d.text)}" for d in faith.holy_days)
    found = [
        (lab["faith"], (head,)),
        (lab["worshipped"], (get(faith.worshipped),)),
        (lab["about"], (get(faith.about),)),
        (lab["tenets"], tuple(get(t) for t in faith.tenets)),
        (lab["forbids"], (get(faith.forbids),)),
        (lab["days"], days),
        (lab["clergy"], (get(faith.clergy_text),)),
        (lab["people"], (" ".join(get(t) for t in (faith.relations, *faith.signs)),)),
    ]
    if faith.others:
        found.append((lab["others"], tuple(get(t) for t in faith.others)))
    return found


def faith_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report; what is for the game master is not here."""
    if s.faith is None:
        return None
    lab = LABELS[language]
    listed = (lab["tenets"], lab["days"], lab["others"])
    blocks: list[Fields | Items] = []
    rows_: list[tuple[str, str]] = []
    for label, lines in faith_blocks(s, language):
        if label in listed:
            if rows_:
                blocks.append(Fields(tuple(rows_), "plain4"))
                rows_ = []
            blocks.append(Items(tuple(Item(x) for x in lines), label, "colon"))
        else:
            rows_.append((label, lines[0]))
    if rows_:
        blocks.append(Fields(tuple(rows_), "plain4"))
    return Section(HEADING[language], tuple(blocks))


def master_lines(s: Settlement, language: Language) -> tuple[str, ...]:
    """The secret and the hook, for the game master."""
    faith = s.faith
    if faith is None:
        return ()
    lab = LABELS[language]
    return (
        f"{lab['secret']}: {faith.secret.get(language)}",
        f"{lab['hook']}: {faith.hook.get(language)}",
    )


def faith_master(s: Settlement, language: Language) -> str:
    found = [f"- {line}" for line in master_lines(s, language)]
    return f"{MASTER_HEADING[language]}:\n" + "\n".join(found) if found else ""
