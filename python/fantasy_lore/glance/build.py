"""People at a glance: a look, a voice and a habit for every living named person.

Key characters, the other members of their families and, with a census, every resident get the
three traits once, after all of them exist; a person listed in several places carries the same
``Glance``. Each person draws from a random stream of their own (seed and identity) and never
repeats a look, a voice or a habit already given in the settlement: when the plain voices or habits
run out (a village census) a second part is added. The dead (founders, people of legends and of
the history) get none. The pieces are in ``glance.pieces``; see docs/PEOPLE_AT_A_GLANCE.md.

A habit that betrays a secret is kept with a harmless one for the players' copy.
"""

import random
import re
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from functools import cache

from ..dice import derived_rng
from ..festivals import environment
from ..i18n import LANGUAGES, Language, LocalizedText
from ..models import Family, Glance, Settlement
from . import pieces as gp

LABELS = {Language.EN: ("Look", "Voice", "Habit"), Language.ES: ("Aspecto", "Voz", "Manía")}

QUOTES = {Language.EN: ("“", "”"), Language.ES: ("«", "»")}

SAYING_CHANCE = 1 / 3

TELL_CHANCE = 0.3  # of an adult key character, who always has a secret

FITTING_WEIGHT = 3  # a piece that speaks of the person counts more than one that fits anybody

TRIES = 40  # draws of a voice or a habit before a second part is added

# The words of an occupation that say which trade it is (English, either gender)
TRADES: dict[str, str] = {
    "smith": r"smith|farrier|armorer|founder|pewterer",
    "baker": r"baker|pastry|miller|oven",
    "priest": r"priest|abbot|bishop|deacon|chaplain|acolyte|canon|cantor|druid|hierophant|pontiff|prelate|preacher|preceptor|prior|sacristan|sexton|shrine|altar|sacred|cult|rites|dean|novice|hermit|officiant|oracle|infirmarian|lay reader|grove|old stones|old ways",
    "guard": r"guard|watch|captain|sergeant|lieutenant|marshal|constable|sheriff|warden|garrison|commander|soldier|sellsword|mercenary|militia|scout|campaigner|veteran|ensign|squire|knight|officer|castellan",
    "scholar": r"scribe|clerk|librarian|archivist|scholar|astronomer|copyist|notary|cataloguer|lorekeeper|philosopher|illuminator|ledger|chancellor|bookbinder|parchment",
    "sailor": r"sailor|fish|ferry|barge|oarsman|boat|harbour|net |eel|beacon|beachcomber|shellfish",
    "farmer": r"farm|plough|shepherd|herd|orchard|gardener|reaper|thresher|hay|grower|keeper of pigs|pig|goose|poultry|goat|cow|bee|dairy|vintner",
    "healer": r"healer|physician|surgeon|midwife|apothecary|herbalist|herb |bonesetter|poultice|leech",
    "trader": r"merchant|trader|dealer|peddler|broker|seller|grocer|banker|moneylender|money changer|pawnbroker|factor|magnate|baron|usurer|storekeeper|stallholder|caravan|salt",
    "innkeep": r"innkeeper|tavern|alehouse|landlord|hosteler|lodging|brewer|distiller|cellar|cook|kitchen|ostler",
    "craft": r"carpenter|joiner|cooper|turner|potter|weaver|tailor|dyer|tanner|cobbler|bootmaker|mason|glass|glazer|glazier|maker|wright|carver|cutter|roper|saddler|leather|furrier|clothier|fuller|spinner|painter|sculptor|artificer|inventor|thatcher|tiler|plasterer|bowyer|fletcher|jeweler|goldsmith|setter|sawyer|butcher|sausage",
    "miner": r"miner|quarrier|ore |smelter|guano",
    "mage": r"mage|wizard|alchemist|enchanter|arcane|charm",
    "hunter": r"hunter|trapper|tracker|forester|forager|woodcutter|charcoal|pathfinder|guide",
    "performer": r"singer|artist|orator|bell ringer|newsmonger",
    "servant": r"servant|scullion|page|errand|labourer|water carrier|water fetcher|launderer|sweep|ragpicker|rat catcher|steward",
    "thief": r"thief|thieves|smuggler|fence|fixer|gang|crime|den keeper|beggar|go-between|information",
}

_TRADES = {name: re.compile(rf"\b(?:{words})") for name, words in TRADES.items()}

_MARK = re.compile(r"\{([^|{}]*)\|([^|{}]*)\}")

RICH_STANDING = ("noble", "merchant")

LIFE_CULTURES = ("naval", "nomadic", "highland", "river", "hunting", "lake")


@dataclass(frozen=True)
class Piece:
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str
    takes: frozenset[str] = frozenset()  # what a piece of a look occupies

    def fits(self, tags: frozenset[str]) -> bool:
        return all(any(t in tags for t in group) for group in self.need) and not any(
            t in tags for t in self.avoid
        )


@cache
def pieces(name: str) -> tuple[Piece, ...]:
    """The pieces of a block of ``glance.pieces``."""
    found = []
    for line in getattr(gp, name).strip().splitlines():
        head, _, body = line.removeprefix("- ").rpartition("## ")
        head = head.strip()
        en, es = body.split(" || ")
        tokens = [t.strip() for t in head.split(",") if t.strip()]
        takes = frozenset(t[1:] for t in tokens if t.startswith("@"))
        tokens = [t for t in tokens if not t.startswith("@")]
        need = tuple(tuple(t.split("|")) for t in tokens if not t.startswith("!"))
        avoid = tuple(t[1:] for t in tokens if t.startswith("!"))
        found.append(Piece(need, avoid, en, es, takes))
    return tuple(found)


def climate_tags(s: Settlement) -> set[str]:
    """``cold`` and ``hot`` (by the temperature of an Azgaar cell, else by the land) and the way
    of life of the culture."""
    tags: set[str] = set()
    land = environment(s).tags
    world = s.world
    if world is not None and world.temperature is not None:
        if world.temperature <= 5:
            tags.add("cold")
        elif world.temperature >= 22:
            tags.add("hot")
    elif land & {"cold", "tundra", "mountain", "snow"}:
        tags.add("cold")
    elif land & {"desert", "hot"}:
        tags.add("hot")
    if land & {"coast", "port", "island"}:
        tags.add("naval")
    if world is not None and world.culture_type:
        kind = world.culture_type.strip().lower()
        if kind in LIFE_CULTURES:
            tags.add(kind)
    return tags


@dataclass(frozen=True)
class Who:
    """What a piece may ask about a person."""

    key: str  # what tells the person from everybody else in the settlement
    gender: str
    age: int
    standing: str
    role: str = ""
    occupation: str = ""  # English
    district: str = ""  # Rich, Moderate or Poor


def person_tags(who: Who, climate: set[str]) -> frozenset[str]:
    age = who.age
    tags = set(climate)
    tags.add(who.gender)
    if age < 3:
        tags.add("baby")
    elif age < 12:
        tags.add("child")
    else:
        tags.add("youth" if age < 18 else "old" if age >= 60 else "adult")
    if age >= 18:
        tags.add("grown")
    if age >= 40:
        tags.add("mid")
    if who.standing == "noble":
        tags.add("noble")
    # rulers and nobles are of means whatever their district; nobody is both rich and poor
    ruler = who.role == "ruler"
    if (
        ruler
        or who.standing in RICH_STANDING
        or (who.standing != "poor" and who.district == "Rich")
    ):
        tags.add("rich")
    elif who.standing == "poor":
        tags.add("poor")
    if age >= 12:
        if who.role:
            tags.add(f"role_{who.role}")
        if who.role == "worship":
            tags.add("priest")
        word = who.occupation.lower()
        tags.update(name for name, pattern in _TRADES.items() if pattern.search(word))
    return frozenset(tags)


def _agree(text: str, gender: str) -> str:
    return _MARK.sub(lambda m: m.group(2) if gender == "f" else m.group(1), text)


def _text(piece_list: Sequence[Piece], gender: str, joint: str = " ") -> LocalizedText:
    out = {
        language: joint.join(
            _agree(p.en if language is Language.EN else p.es, gender) for p in piece_list
        )
        for language in LANGUAGES
    }
    return LocalizedText(out[Language.EN], out[Language.ES])


class _Giver:
    def __init__(self, s: Settlement) -> None:
        self.seed = s.seed if s.seed is not None else 0
        self.climate = climate_tags(s)
        self.used: Counter[str] = Counter()  # how often each English piece and text was given

    def pool(self, names: Iterable[str], tags: frozenset[str]) -> list[Piece]:
        return [p for name in names for p in pieces(name) if p.fits(tags)]

    def pick(self, rng: random.Random, pool: Sequence[Piece]) -> Piece:
        least = min(self.used[p.en] for p in pool)
        fresh = [p for p in pool if self.used[p.en] == least]
        weights = [FITTING_WEIGHT if p.need else 1 for p in fresh]
        return rng.choices(fresh, weights)[0]

    def look(self, rng: random.Random, group: str, tags: frozenset[str], g: str) -> LocalizedText:
        """Build, face or hair; the clothes; a mark or what they carry."""
        if group:
            slots = [(f"{group}BODY",), (f"{group}CLOTHES",), (f"{group}CARRIED",)]
        else:
            body = rng.choice(("BUILD", "FACE", "HAIR"))
            extra = rng.choice(("MARK", "CARRIED"))
            slots = [(body,), ("CLOTHES",), (extra,)]
        pools = [self.pool(names, tags) for names in slots]
        for attempt in range(2 * TRIES):
            chosen: list[Piece] = []
            taken: set[str] = set()
            for pool in pools:
                free = [p for p in pool if not p.takes & taken]
                # if the least used pieces only make looks already given, any that fits will do
                piece = self.pick(rng, free) if attempt < TRIES else rng.choice(free)
                chosen.append(piece)
                taken |= piece.takes
            made = _text(chosen, g, ", ")
            if made.en not in self.used:
                break
        self.used.update([*(p.en for p in chosen), made.en])
        return made

    def phrase(
        self, rng: random.Random, names: tuple[str, ...], tails: str, tags: frozenset[str], g: str
    ) -> LocalizedText:
        """A voice or a habit nobody else has: a plain one while there are any, then one with a
        second part."""
        pool = self.pool(names, tags)
        fresh = [p for p in pool if p.en not in self.used]
        if fresh:
            chosen = [self.pick(rng, fresh)]
        else:
            seconds = pieces(tails)
            for _ in range(TRIES):
                chosen = [rng.choice(pool), rng.choice(seconds)]
                if _text(chosen, g).en not in self.used:
                    break
        made = _text(chosen, g)
        self.used.update({made.en, chosen[0].en})
        return made

    def say(
        self, rng: random.Random, voice: LocalizedText, tags: frozenset[str], g: str
    ) -> LocalizedText:
        """``voice`` with a sample line nobody else says; as it is when none is left."""
        pool = [p for p in self.pool(("SAYINGS",), tags) if not self.used[p.en]]
        if not pool:
            return voice
        line = _text([self.pick(rng, pool)], g)
        self.used[line.en] += 1
        out = {}
        for language in LANGUAGES:
            opening, closing = QUOTES[language]
            out[language] = f"{voice.get(language)}: {opening}{line.get(language)}{closing}"
        return LocalizedText(out[Language.EN], out[Language.ES])

    def glance(self, who: Who, *, key: bool = False, hides: bool = False) -> Glance:
        rng = derived_rng(self.seed, f"glance:{who.key}")
        tags = person_tags(who, self.climate)
        g = who.gender
        group = "BABY_" if "baby" in tags else "CHILD_" if "child" in tags else ""
        look = self.look(rng, group, tags, g)
        tails = "VOICE_TAILS"
        voice = self.phrase(rng, (f"{group}VOICE",), tails, tags, g)
        tone = voice
        if key and rng.random() < SAYING_CHANCE:
            voice = self.say(rng, voice, tags, g)
        habit = self.phrase(rng, (f"{group}HABIT",), "HABIT_TAILS", tags, g)
        plain = LocalizedText()
        if hides and "grown" in tags and rng.random() < TELL_CHANCE:
            fresh = [p for p in pieces("TELLS") if p.en not in self.used]
            if fresh:
                plain = habit
                habit = _text([rng.choice(fresh)], g)
                self.used[habit.en] += 1
        return Glance(look, voice, habit, tone, plain)


def add_glances(s: Settlement) -> None:
    """Give every living named person of the settlement their three traits."""
    society = s.society
    if not society:
        return
    giver = _Giver(s)
    families: dict[str, Family] = {f.id: f for f in society.families}

    def district_character(index: int | None) -> str:
        return s.districts[index].character if index is not None else ""

    by_person: dict[str, Glance] = {}
    for person in society.people:
        family = families[person.family]
        who = Who(
            person.id,
            person.gender,
            person.age,
            family.standing,
            person.role,
            person.profession.en,
            district_character(person.district),
        )
        person.glance = by_person[person.id] = giver.glance(
            who, key=True, hides=bool(person.secret)
        )
    by_name: dict[tuple[str, str], Glance] = {}
    for family in society.families:
        for m in family.members:
            if m.person is not None:
                m.glance = by_person[m.person]
            else:
                who = Who(
                    f"{family.id}:{m.name}",
                    m.gender,
                    m.age,
                    family.standing,
                    district=district_character(family.district),
                )
                m.glance = giver.glance(who)
            by_name[family.id, m.name] = m.glance
    for household in society.census:
        for r in household.members:
            found = by_person.get(r.person) if r.person else by_name.get((household.id, r.name))
            if found is None:
                who = Who(
                    f"{household.id}:{r.name}",
                    r.gender,
                    r.age,
                    household.standing,
                    occupation=r.occupation.en,
                    district=district_character(household.district),
                )
                found = giver.glance(who)
            r.glance = found


def _habit(glance: Glance, players: bool) -> LocalizedText:
    return glance.plain if players and glance.plain else glance.habit


def glance_lines(glance: Glance | None, language: Language, *, players: bool) -> tuple[str, ...]:
    """The three labelled lines of a key character."""
    if glance is None:
        return ()
    texts = (glance.look, glance.voice, _habit(glance, players))
    return tuple(
        f"{label}: {text.get(language)}"
        for label, text in zip(LABELS[language], texts, strict=True)
    )


def glance_line(glance: Glance | None, language: Language, *, players: bool) -> tuple[str, ...]:
    """The one line of a family member or a resident: look; voice; habit, with no sample line."""
    if glance is None:
        return ()
    texts = (glance.look, glance.tone, _habit(glance, players))
    return ("; ".join(text.get(language) for text in texts),)
