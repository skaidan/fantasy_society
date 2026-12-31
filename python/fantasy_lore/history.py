"""A short history: the founding, what happened since and how it is remembered.

When and why the place was founded and by whom, three to five events since and one or two lines
on how people remember them; what really happened is for the game master. In an Azgaar world the
events of its Chronicle that touch the burg (``world.history``) come first, told as the town
remembers them; the rest is invented to fit the place. ``docs/HISTORY.md`` has the design.

Everything random comes from ``derived_rng(seed, "history")``, after the laws, one of which may
then point at an event of the history.
"""

from __future__ import annotations

import random
import re
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from functools import cache

from . import history_pieces as hp
from . import history_world_pieces as wp
from .dice import derived_rng
from .faction_agreement import agreed
from .festivals import Environment, environment
from .i18n import (
    LANGUAGES,
    Language,
    LocalizedText,
    contract_es,
    euphony_es,
    join_list,
    lower_first,
    town_es,
    upper_first,
    with_article_es,
)
from .laws import law_tags
from .laws import laws as law_pieces
from .models import History, HistoryEntry, Settlement, SettlementType
from .names import generate_name
from .report import Item, Items, Section
from .society_names import FEMININE, MASCULINE, SURNAMES
from .trade import _article_en
from .world_history import WorldEvent
from .world_info import using_towns_of

HEADING = {Language.EN: "A SHORT HISTORY", Language.ES: "BREVE HISTORIA"}
LABELS = {
    Language.EN: {
        "founding": "The founding", "since": "Since then", "memory": "How it is remembered",
    },
    Language.ES: {
        "founding": "La fundación", "since": "Desde entonces", "memory": "Cómo se recuerda",
    },
}  # fmt: skip
SECRET_HEADING = {Language.EN: "WHAT REALLY HAPPENED", Language.ES: "LO QUE PASÓ DE VERDAD"}
SECRET_NOTE = {Language.EN: "and what really happened", Language.ES: "y lo que pasó de verdad"}

# The bands of the age of a place and the years since its founding (least, most)
AGES = {
    "young": (8, 45), "settled": (60, 160), "long": (170, 380), "ancient": (420, 950),
    "unknown": (150, 600),
}  # fmt: skip
BANDS = {
    "Recent": "young", "Young": "young", "Founded": "young", "Established": "settled",
    "Settled": "settled", "Mature": "settled", "Long-lived": "long", "Old": "long",
    "Historic": "long", "Ancient": "ancient", "Unknown": "unknown",
}  # fmt: skip
MAX_EVENTS = 5
FIRST_CHANCE = 0.6  # the founding has a second line
GRUDGE_CHANCE = 0.55  # the memory has a second line
TRUTH_CHANCE = 0.6
# The festivals that can keep the memory of a theme, by key
FEASTS: dict[str, tuple[str, ...]] = {
    "founding": ("founders_day",),
    "fire": ("ember_bonfires", "lamps_down"),
    "flood": ("flood_watch", "drowned_names", "bridge_feast"),
    "plague": ("names_dead", "vigil_long", "hush_day"),
    "famine": ("harvest_last_sheaf", "bread_share"),
    "loss": ("names_dead", "vigil_long", "avalanche_vigil", "cairn_day", "mine_lost"),
    "war": ("fallen_remembered", "old_banner", "muster_day", "names_dead"),
    "siege": ("gate_locked", "fallen_remembered", "old_banner"),
    "wall": ("gate_locked", "tower_open"),
    "faith": ("holy_feast", "bells_all", "pilgrims_welcome", "grove_night"),
    "market": ("market_great", "caravan_return", "true_measures"),
    "water": ("wells_blessing", "water_day"),
    "mine": ("mine_lost", "ore_first"),
    "sea": ("drowned_names", "boats_blessing", "light_house"),
    "bridge": ("bridge_feast",),
    "harbour": ("boats_blessing", "light_house"),
    "work": ("ore_first",),
    "road": ("road_blessing",),
    "guild": ("guild_patron", "open_workshops", "apprentices_day"),
    "court": ("open_council", "petitions_day", "ruler_round"),
    "homage": ("old_banner", "ruler_round"),
}
# The themes of the laws that an event of a theme can explain
LAW_THEMES: dict[str, tuple[str, ...]] = {
    "fire": ("fire",), "flood": ("water",), "water": ("water",), "war": ("war", "blade"),
    "siege": ("war", "walls"), "wall": ("walls",), "faith": ("faith",), "plague": ("dead", "water"),
    "market": ("market",), "guild": ("guild", "craft"), "court": ("court",), "homage": ("court", "dues"),
    "sea": ("sea", "quay"), "harbour": ("sea", "quay"), "mine": ("land",), "famine": ("land",), "bridge": ("dues",),
    "road": ("dues", "guests"), "loss": ("dead",),
}  # fmt: skip
_QUOTES = {Language.EN: ('"', '"'), Language.ES: ("«", "»")}
_SLOT = re.compile(r"\{([A-Za-z_]+)\}")


@dataclass(frozen=True)
class Kind:
    """One kind of invented event."""

    key: str
    theme: str
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    text: tuple[str, str]
    ref: tuple[str, str]


@dataclass(frozen=True)
class Line:
    """A piece with a head (a number of the founder, a case, themes) and its two texts."""

    head: tuple[str, ...]
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str

    def text(self, language: Language) -> str:
        return self.en if language is Language.EN else self.es


def _conditions(tokens: Sequence[str]) -> tuple[tuple[tuple[str, ...], ...], tuple[str, ...]]:
    need = tuple(tuple(t.split("|")) for t in tokens if t != "-" and not t.startswith("!"))
    return need, tuple(t[1:] for t in tokens if t.startswith("!"))


def _rows(block: str) -> list[list[str]]:
    return [
        [part.strip() for part in line.split(" || ")]
        for line in block.strip().splitlines()
        if line and not line.startswith("#")
    ]


@cache
def lines(block: str, heads: int = 0) -> tuple[Line, ...]:
    """The pieces of a table; ``heads`` words before the conditions are kept apart."""
    found = []
    for first, en, es in _rows(block):
        words = first.split()
        need, avoid = _conditions(words[heads:])
        found.append(Line(tuple(words[:heads]), need, avoid, en, es))
    return tuple(found)


@cache
def kinds() -> tuple[Kind, ...]:
    found = []
    for first, en, es, ref_en, ref_es in _rows(hp.EVENTS):
        key, theme, *conditions = first.split()
        need, avoid = _conditions(conditions)
        found.append(Kind(key, theme, need, avoid, (en, es), (ref_en, ref_es)))
    return tuple(found)


def fits(piece: Kind | Line, tags: frozenset[str] | set[str]) -> bool:
    """Whether a piece fits a place with these tags."""
    return all(any(t in tags for t in group) for group in piece.need) and not any(
        t in tags for t in piece.avoid
    )


def tags_of(s: Settlement) -> frozenset[str]:
    """Everything true of the place that a piece may ask for: the tags of the laws, walls that
    the world or the map tells of, and ``young`` or ``old``."""
    tags = set(law_tags(s))
    if s.map is not None and s.map.features.get("walls"):
        tags.add("walls")
    if s.world is not None and "walls" in s.world.features:
        tags.add("walls")
    band = BANDS.get(s.age.label, "settled")
    if band == "young":
        tags.add("young")
    elif band in ("long", "ancient"):
        tags.add("old")
    return frozenset(tags)


@dataclass
class _Told:
    """An event before it is written: how long ago, its theme, its line and its name."""

    key: str
    theme: str
    ago: int
    text: tuple[str, str]
    ref: tuple[str, str]
    world: bool = False
    foes: tuple[str, ...] = ()


class _Teller:
    """The stream of the section, what the place is and how a text is written."""

    def __init__(self, s: Settlement) -> None:
        self.s = s
        self.env: Environment = environment(s)
        self.tags = tags_of(s)
        self.rng: random.Random = derived_rng(s.seed if s.seed is not None else 0, "history")
        world = s.world
        self.calendar = world.calendar if world is not None else None
        self.events = world.history if world is not None else ()
        self.present = self.calendar.year if self.calendar is not None else None
        # without a calendar the Chronicle's newest year is some years before the present
        self.now = self.present
        if self.now is None and self.events:
            self.now = max(e.end or e.year for e in self.events) + self.rng.randint(1, 20)
        families = sorted(f.surname for f in s.society.families)
        self.family = self.rng.choice(families or list(SURNAMES))

    # -- words ---------------------------------------------------------------------------------

    def slots(self, language: Language) -> dict[str, str]:
        s = self.s
        out = {"town": s.name, "family": self.family}
        if self.env.deity:
            out["deity"] = self.env.deity
        if language is Language.ES:
            out.update(de_town=town_es("de", s.name), a_town=town_es("a", s.name))
        public = [f for f in s.society.factions if f.public]
        if public:
            faction = sorted(public, key=lambda f: (-f.influence, f.id))[0]
            name = faction.name.get(language)
            if language is Language.EN:
                out["fac"] = upper_first(_article_en(name))
            else:
                out.update(
                    fac=name,
                    de_fac=with_article_es("de", name),
                    a_fac=with_article_es("a", name),
                )
        return out

    def write(self, text: str, language: Language, **more: str) -> str:
        slots = {**self.slots(language), **more}
        text = _SLOT.sub(lambda m: slots.get(m.group(1), m.group(0)), text)
        if language is Language.ES:
            text = euphony_es(contract_es(text))
        return upper_first(text)

    def both(self, en: str, es: str) -> LocalizedText:
        return LocalizedText(self.write(en, Language.EN), self.write(es, Language.ES))

    def year_words(self, year: int, language: Language) -> str:
        """ "412 of the Orrun Era" / "412 de la Era de Orrun"; a year before the era says so."""
        era = self.calendar.era if self.calendar is not None else None
        before = year <= 0
        number = 1 - year if before else year
        if era is None:
            if not before:
                return f"{number}"
            return f"{number} " + (
                "before the era" if language is Language.EN else "antes de la era"
            )
        name, _, kind = era.rpartition(" ")
        if language is Language.EN:
            return f"{number} {'before' if before else 'of'} the {era}"
        if name and kind in ("Era", "Age"):
            full = f"la {'Era' if kind == 'Era' else 'Edad'} de {name}"
        else:
            full = f"la era «{era}»"
        return f"{number} {'antes de' if before else 'de'} {full}"

    def when(self, ago: int, language: Language, *, inside: bool = False) -> str:
        """When something happened, ``ago`` years ago: at the head of a line, or ``inside`` one."""
        en = language is Language.EN
        if self.present is not None:
            year = self.year_words(self.present - ago, language)
            if inside:
                return f"in the year {year}" if en else f"en el año {year}"
            return f"Year {year}" if en else f"Año {year}"
        if ago <= 1:
            words = ("this year", "este año") if ago == 0 else ("last year", "el año pasado")
            word = words[0] if en else words[1]
            return word if inside else upper_first(word)
        if inside:
            return f"{ago} years ago" if en else f"hace {ago} años"
        return f"{ago} years ago" if en else f"Hace {ago} años"

    def founded(self, ago: int, year_only: bool, language: Language) -> str:
        en = language is Language.EN
        if year_only:
            year = self.year_words(self.present - ago, language)  # type: ignore[operator]
            text = f"In the year {year}" if en else f"En el año {year}"
        else:
            text = f"Some {ago} years ago" if en else f"Hace unos {ago} años"
        if BANDS.get(self.s.age.label) == "unknown":
            head = "Nobody can say for certain, but " if en else "Nadie lo sabe con certeza, pero "
            text = head + text[0].lower() + text[1:]
        return text

    # -- the founding --------------------------------------------------------------------------

    def founder(self) -> tuple[str, tuple[str, str]]:
        """The grammar of the founder and the founder in both languages."""
        pool = [p for p in lines(hp.FOUNDERS, 1) if fits(p, self.tags)]
        line = self.rng.choice(pool)
        number = line.head[0]
        given = self.rng.choice(FEMININE if number.startswith("f") else MASCULINE)
        name = f"{given} {self.rng.choice(SURNAMES)}"
        if "{name}" not in line.en:
            name = ""
        texts = tuple(
            t.replace("{name}", name).replace("{family}", self.family) for t in (line.en, line.es)
        )
        return number, texts  # type: ignore[return-value]

    def founding(self, ago: int) -> LocalizedText:
        number, founder = self.founder()
        pool = [p for p in lines(hp.REASONS) if fits(p, self.tags)]
        # a reason about this land counts for more than one that would fit anywhere
        reason = self.rng.choices(pool, [4 if p.need else 1 for p in pool])[0]
        second = None
        if self.rng.random() < FIRST_CHANCE:
            firsts = [p for p in lines(hp.FIRSTS) if fits(p, self.tags)]
            second = self.rng.choice(firsts)
        out = {}
        for language, who in zip(LANGUAGES, founder, strict=True):
            verb = agreed(reason.text(language), {"f": number})
            text = f"{self.founded(ago, self.present is not None, language)}, {who} {verb}."
            if second is not None:
                text += " " + second.text(language)
            out[language] = self.write(text, language)
        return LocalizedText(out[Language.EN], out[Language.ES])

    # -- the Chronicle's events ----------------------------------------------------------------

    def world_events(self, founded: int) -> list[_Told]:
        """The events of the Chronicle since the founding, at most five, told from the town."""
        if self.now is None:
            return []
        here = [e for e in self.events if 0 <= self.now - e.year < founded]

        def rank(e: WorldEvent) -> tuple[bool, bool, int]:
            lasting = e.type in ("war", "alliance", "vassalage")
            return (not (lasting and e.end is None), e.type not in ("war", "vassalage"), -e.year)

        used: set[str] = set()
        return [self.told(e, used) for e in sorted(here, key=rank)[:MAX_EVENTS]]

    def _line(self, case: str, used: set[str]) -> Line:
        pool = [p for p in lines(wp.WORLD_LINES, 1) if p.head[0] == case and fits(p, self.tags)]
        fresh = [p for p in pool if p.en not in used] or pool
        line = self.rng.choice(fresh)
        used.add(line.en)
        return line

    def _case(self, e: WorldEvent) -> str:
        if not e.states:
            return "other"
        ongoing = e.end is None
        if e.type == "war" and e.role in ("attacker", "defender"):
            if ongoing:
                return "war_ongoing"
            if "campaign" in e.name.lower() and self.rng.random() < 0.6:
                return "campaign"
            if e.allies and self.rng.random() < 0.3:
                return "war_allies"
            return f"war_{e.role}"
        if e.type == "battle":
            return "battle_own" if e.role in ("attacker", "defender") else "battle_near"
        if e.type == "vassalage" and e.role in ("vassal", "suzerain"):
            return f"vassal_{e.role}"
        if e.type == "alliance" and e.role == "ally":
            return "ally"
        if e.type == "custom" and e.role in ("first", "other"):
            if "capital" in e.tags:
                return "capital"
            for tag in ("independence", "cession", "annexation"):
                if tag in e.tags:
                    return f"{tag}_{e.role}"
        return "other"

    def told(self, e: WorldEvent, used: set[str]) -> _Told:
        case = self._case(e)
        line = self._line(case, used)
        state = self.s.world.state.name if self.s.world and self.s.world.state else ""
        if not state and "{" in line.en and "state}" in line.en:
            case, line = "other", self._line("other", used)
        ago = self.now - e.year  # type: ignore[operator]
        texts, refs = [], []
        over = None
        if e.end is not None and e.end >= e.year and e.type in ("war", "vassalage", "alliance"):
            over = self.now - e.end  # type: ignore[operator]
        peace: Callable[[Language], str] | None = None
        if over is not None and over >= 0 and e.role is not None:
            if e.type == "war":
                peace = self.rng.choice(lines(wp.PEACE)).text
            else:
                ends = {
                    Language.EN: "The bond was broken {end}.",
                    Language.ES: "El vínculo se rompió {end}.",
                }
                peace = ends.__getitem__
        for language in LANGUAGES:
            opening, closing = _QUOTES[language]
            foe = join_list(list(e.states), language)
            more = {
                "name": f"{opening}{e.name}{closing}",
                "foe": foe,
                "state": state,
                "allies": join_list(list(e.allies), language),
            }
            if language is Language.ES:
                more.update(
                    a_foe=with_article_es("a", foe),
                    de_foe=with_article_es("de", foe),
                    a_state=with_article_es("a", state),
                    de_state=with_article_es("de", state),
                )
            text = self.write(line.text(language), language, **more)
            if peace is not None and over is not None:
                if over == ago:
                    end = "that same year" if language is Language.EN else "ese mismo año"
                else:
                    end = self.when(over, language, inside=True)
                text += " " + upper_first(peace(language).format(end=end))
            texts.append(text)
            refs.append(self.write_ref(e, language, more))
        themes = {"war": "war", "battle": "war", "vassalage": "homage", "alliance": "ally"}
        theme = themes.get(e.type, "court")
        foes = e.states if e.type in ("war", "battle") and e.role else ()
        return _Told(
            f"world_{case}", theme, ago, (texts[0], texts[1]), (refs[0], refs[1]), True, foes
        )

    def write_ref(self, e: WorldEvent, language: Language, more: dict[str, str]) -> str:
        """The event as something that can be named: "the war with Alder"."""
        foe, name = more["foe"], more["name"]
        en = language is Language.EN
        if foe and e.type == "war":
            return f"the war with {foe}" if en else f"la guerra contra {foe}"
        if e.type == "battle":
            return f"the fight called {name}" if en else f"la batalla que llaman {name}"
        if foe and e.type == "vassalage":
            if e.role == "vassal":
                return f"the homage to {foe}" if en else f"el vasallaje {more['a_foe']}"
            return f"the homage of {foe}" if en else f"el vasallaje {more['de_foe']}"
        if foe and e.type == "alliance":
            return f"the alliance with {foe}" if en else f"la alianza con {foe}"
        return f"what they call {name}" if en else f"lo que llaman {name}"

    # -- the invented events -------------------------------------------------------------------

    def invented(self, count: int, founded: int, world: list[_Told]) -> list[_Told]:
        """``count`` events that fit the place, no two of a theme, in years the Chronicle does
        not take."""
        tags = self.tags
        pool = [k for k in kinds() if fits(k, tags)]
        if any(t.theme == "war" for t in world):
            # the wars of the world are the wars the town remembers
            pool = [k for k in pool if k.theme not in ("war", "siege")]
        chosen: list[Kind] = []
        while pool and len(chosen) < count:
            themes = {k.theme for k in chosen}
            fresh = [k for k in pool if k.theme not in themes] or pool
            kind = self.rng.choices(fresh, [3 if k.need else 1 for k in fresh])[0]
            chosen.append(kind)
            pool.remove(kind)
        taken = {t.ago for t in world}
        free = [a for a in range(1, founded) if a not in taken]
        agos = sorted(self.rng.sample(free, min(len(chosen), len(free))), reverse=True)
        chosen = chosen[: len(agos)]
        # a wall is raised before it is besieged
        walls = [i for i, k in enumerate(chosen) if k.key == "new_wall"]
        sieges = [i for i, k in enumerate(chosen) if k.theme == "siege"]
        if walls and sieges and walls[0] > min(sieges):
            first = min(sieges)
            chosen[first], chosen[walls[0]] = chosen[walls[0]], chosen[first]
        out = []
        for kind, ago in zip(chosen, agos, strict=True):
            texts = (
                self.write(kind.text[0], Language.EN),
                self.write(kind.text[1], Language.ES),
            )
            refs = (
                lower_first(self.write(kind.ref[0], Language.EN)),
                lower_first(self.write(kind.ref[1], Language.ES)),
            )
            out.append(_Told(kind.key, kind.theme, ago, texts, refs))
        return out

    # -- how it is remembered ------------------------------------------------------------------

    def feast(self, theme: str) -> LocalizedText | None:
        """A festival of the place that can keep the memory of ``theme``."""
        keys = FEASTS.get(theme, ())
        found = [f.name for f in self.s.festivals if f.key in keys]
        return self.rng.choice(found) if found else None

    def remember(self, told: list[_Told]) -> tuple[LocalizedText, str]:
        """The first line of the memory, and the theme it is about."""
        wars = [t for t in told if t.world and t.theme == "war"]
        with_feast = [
            t for t in told if any(f.key in FEASTS.get(t.theme, ()) for f in self.s.festivals)
        ]
        roll = self.rng.random()
        if wars and roll < 0.6:
            subject = self.rng.choice(wars)
        elif with_feast and roll < 0.85:
            subject = self.rng.choice(with_feast)
        elif told:
            subject = self.rng.choice(told)
        else:
            subject = _Told("founding", "founding", 0, ("", ""), ("the founding", "la fundación"))
        feast = self.feast(subject.theme)
        tags = set(self.tags) - {"fest"}
        if feast is not None:
            tags.add("fest")
        pool = [
            p
            for p in lines(hp.MEMORIES, 1)
            if fits(p, tags) and (p.head[0] == "*" or subject.theme in p.head[0].split("|"))
        ]
        line = self.rng.choices(
            pool, [4 if "fest" in p.es + p.en or "feast}" in p.es else 1 for p in pool]
        )[0]
        out = []
        for i, language in enumerate(LANGUAGES):
            ref = subject.ref[i]
            more = {"ref": ref, "Ref": upper_first(ref)}
            if language is Language.ES:
                more.update(
                    a_ref=with_article_es("a", ref),
                    de_ref=with_article_es("de", ref),
                    De_ref=upper_first(with_article_es("de", ref)),
                )
            if feast is not None:
                day = feast.get(language)
                day = day[:1].lower() + day[1:]
                more["feast"] = day
                if language is Language.ES:
                    more.update(
                        a_feast=with_article_es("a", day), de_feast=with_article_es("de", day)
                    )
            out.append(self.write(line.text(language), language, **more))
        return LocalizedText(out[0], out[1]), subject.theme

    def grudge(self, told: list[_Told]) -> LocalizedText:
        """A grudge against a state of the other side of a war, else against a town nearby."""
        foes = sorted({f for t in told for f in t.foes})
        if foes:
            foe = self.rng.choice(foes)
            line = self.rng.choice(lines(hp.STATE_GRUDGES))
            return self.both(line.en.replace("{foe}", foe), line.es.replace("{foe}", foe))
        world = self.s.world
        near = [n.name for n in world.nearby if n.name != self.s.name] if world else []
        if near:
            rival = self.rng.choice(near)
        else:
            seed = (self.s.seed or 0) + 7919
            rival = generate_name(SettlementType.VILLAGE, self.s.location.label, seed)
        pool = [p for p in lines(hp.GRUDGES) if fits(p, self.tags)]
        line = self.rng.choice(pool)
        return self.both(line.en.replace("{rival}", rival), line.es.replace("{rival}", rival))

    def truth(self, told: list[_Told]) -> LocalizedText:
        """What really happened, about the founding or an invented event."""
        if self.rng.random() >= TRUTH_CHANCE:
            return LocalizedText()
        subjects = [t for t in told if not t.world]
        pool: list[tuple[Line, _Told | None]] = []
        for p in lines(hp.TRUTHS, 1):
            if not fits(p, self.tags):
                continue
            themes = p.head[0].split("|")
            if "founding" in themes:
                pool.append((p, None))
            pool.extend((p, t) for t in subjects if t.theme in themes)
        line, subject = self.rng.choice(pool)
        out = []
        for i, language in enumerate(LANGUAGES):
            text = self.write(line.text(language), language)
            if subject is not None:
                head = "About" if language is Language.EN else "Sobre"
                text = f"{head} {subject.ref[i]}: {text[0].lower()}{text[1:]}"
            out.append(text)
        return LocalizedText(out[0], out[1])

    # -- the laws ------------------------------------------------------------------------------

    def link_law(self, told: list[_Told]) -> None:
        """Make the reason of one law point at an event of the history, when one fits."""
        if self.s.laws is None:
            return
        themes = {p.key: p.head[0] for p in law_pieces()}
        fitting = [
            (rule, event)
            for rule in self.s.laws.rules
            for event in told
            if themes.get(rule.key) in LAW_THEMES.get(event.theme, ())
        ]
        if not fitting:
            return
        rule, event = self.rng.choice(fitting)
        line = self.rng.choice(lines(hp.LAW_LINKS))
        why = []
        for i, language in enumerate(LANGUAGES):
            ref = event.ref[i]
            more = {"ref": ref}
            if language is Language.ES:
                more["de_ref"] = with_article_es("de", ref)
            why.append(
                f"{rule.why.get(language)} {self.write(line.text(language), language, **more)}"
            )
        rule.why = LocalizedText(why[0], why[1])


def build_history(s: Settlement) -> History:
    """The history of a finished settlement, after its laws (one of which may point at it)."""
    with using_towns_of(s):
        t = _Teller(s)
        band = BANDS.get(s.age.label, "settled")
        founded = t.rng.randint(*AGES[band])
        world = t.world_events(founded)
        wanted = 3 if band == "young" else t.rng.randint(3, MAX_EVENTS)
        told = world + t.invented(max(0, wanted - len(world)), founded, world)
        told.sort(key=lambda e: -e.ago)
        founding = t.founding(founded)
        events = [
            HistoryEntry(
                key=e.key,
                ago=e.ago,
                year=t.present - e.ago if t.present is not None else None,
                when=LocalizedText(t.when(e.ago, Language.EN), t.when(e.ago, Language.ES)),
                text=LocalizedText(*e.text),
                world=e.world,
            )
            for e in told
        ]
        first, _ = t.remember(told)
        memory = [first]
        if t.rng.random() < GRUDGE_CHANCE:
            memory.append(t.grudge(told))
        truth = t.truth(told)
        t.link_law(told)
        year = t.present - founded if t.present is not None else None
        return History(founded, year, founding, events, memory, truth)


# -- the sections ---------------------------------------------------------------------------------


def history_master(s: Settlement, language: Language) -> str:
    """What really happened, for the game master; nothing without a secret."""
    history = s.history
    if history is None or not history.truth.get(language):
        return ""
    return f"{SECRET_HEADING[language]}:\n- {history.truth.get(language)}"


def history_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report."""
    history = s.history
    if history is None:
        return None
    lab = LABELS[language]
    founding = (Item(history.founding.get(language)),)
    events = tuple(Item(f"{e.when.get(language)}: {e.text.get(language)}") for e in history.events)
    memory = tuple(Item(m.get(language)) for m in history.memory)
    return Section(
        HEADING[language],
        (
            Items(founding, lab["founding"], "colon"),
            Items(events, lab["since"], "colon"),
            Items(memory, lab["memory"], "colon"),
        ),
    )
