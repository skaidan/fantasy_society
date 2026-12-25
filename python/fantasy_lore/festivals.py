"""Festivals and customs (content version 18): the choice, the words and the sections.

From version 18 every settlement keeps two to four festivals a year and one to three local
customs. The kinds are in ``festival_kinds_*`` and ``custom_kinds_*`` (see ``festival_kinds``);
this module reads what the finished settlement is (``environment``), keeps the kinds that fit it,
chooses among them and writes the sections of the lore, the full report and the game master.

The choice runs after the society and the rumours are final, on a random stream of its own
(``derived_rng(seed, "festivals")``), so no older draw moves and a version before 18 never gets
here. Only public factions and the people of the settlement can lead a festival, and the hooks
that reveal a secret are written only into the game master's section.
"""

from __future__ import annotations

import random
import re
from dataclasses import dataclass, field

from . import (
    custom_kinds_a,
    custom_kinds_b,
    custom_kinds_c,
    festival_kinds_a,
    festival_kinds_b,
    festival_kinds_c,
    festival_kinds_d,
)
from .content import added_pairs, framed, settlement_key, stable_pick, using_content, visible
from .dice import derived_rng
from .faction_agreement import agreed, grammar
from .festival_kinds import SEASONS, CustomKind, FestivalKind, parse_customs, parse_festivals
from .hook_notable import place_slots
from .i18n import LANGUAGES, Language, LocalizedText, euphony_es, upper_first
from .models import Custom, Faction, Festival, NotablePlace, Person, Settlement, SettlementType
from .places import family_of
from .report import Item, Items, Section

_SLOT = re.compile(r"<([a-z_]+)>")
FROM = 18  # the first content version that has festivals and customs

HEADING = {Language.EN: "FESTIVALS AND CUSTOMS", Language.ES: "FIESTAS Y COSTUMBRES"}
FESTIVALS_LABEL = {Language.EN: "Festivals", Language.ES: "Fiestas"}
CUSTOMS_LABEL = {Language.EN: "Customs", Language.ES: "Costumbres"}
HOOKS_HEADING = {Language.EN: "FESTIVAL HOOKS", Language.ES: "GANCHOS DE LAS FIESTAS"}
HOOKS_NOTE = {
    Language.EN: "what may go wrong at the festivals this year",
    Language.ES: "lo que puede torcerse en las fiestas este año",
}
SEASON_NAME = {
    Language.EN: {"spring": "spring", "summer": "summer", "autumn": "autumn", "winter": "winter"},
    Language.ES: {
        "spring": "primavera", "summer": "verano", "autumn": "otoño", "winter": "invierno",
    },
}  # fmt: skip
THIS_YEAR = {Language.EN: "This year", Language.ES: "Este año"}

T = SettlementType
# (least, most) festivals and customs of a settlement, by type; a hamlet-sized village has fewer
FESTIVAL_COUNT: dict[SettlementType, tuple[int, int]] = {
    T.VILLAGE: (2, 3), T.TRADING_POST: (2, 3), T.FORTIFICATION: (2, 2), T.VILLA: (3, 3),
    T.CITY: (3, 4), T.CAPITAL: (4, 4),
}  # fmt: skip
CUSTOM_COUNT: dict[SettlementType, tuple[int, int]] = {
    T.VILLAGE: (1, 2), T.TRADING_POST: (1, 2), T.FORTIFICATION: (1, 2), T.VILLA: (2, 2),
    T.CITY: (2, 3), T.CAPITAL: (3, 3),
}  # fmt: skip
HAMLET_SIZES = ("Tiny", "Small")  # the sizes of a village that make it a hamlet
HAMLET_FESTIVALS = (2, 2)
HAMLET_CUSTOMS = (1, 1)
HOOK_CHANCE = 0.6  # the share of festivals that carry a hook

FESTIVALS: list[FestivalKind] = [
    *parse_festivals(FROM, festival_kinds_a.BLOCK),
    *parse_festivals(FROM, festival_kinds_b.BLOCK),
    *parse_festivals(FROM, festival_kinds_c.BLOCK),
    *parse_festivals(FROM, festival_kinds_d.BLOCK),
]
CUSTOMS: list[CustomKind] = [
    *parse_customs(FROM, custom_kinds_a.BLOCK),
    *parse_customs(FROM, custom_kinds_b.BLOCK),
    *parse_customs(FROM, custom_kinds_c.BLOCK),
]

# The patrons that a festival may name when the world gives no deity: English || Spanish (the
# Spanish name with its article, in lower case)
PATRONS = added_pairs(
    FROM,
    """
Old Tamsin || el Viejo Tamsin
the Lady of Low Tides || la Dama de las Mareas Bajas
Grandmother Ash || la Abuela Ceniza
the Lantern Bearer || el Portador del Farol
Brother Wick || el Hermano Mecha
the Weeping Smith || el Herrero Llorón
Mother Furrow || la Madre Surco
the Hooded Miller || el Molinero Encapuchado
the Tall Reeve || el Alguacil Alto
Orrel of the Wells || Orrel de los Pozos
the Seven Sisters of the Loom || las Siete Hermanas del Telar
Father Granary || el Padre Granero
the Quiet Ferryman || el Barquero Callado
Aunt Bramble || la Tía Zarza
the Keeper of the Last Door || el Guardián de la Última Puerta
Old Man Winter-Beard || el viejo Barbainvierno
the Salt Widow || la Viuda de la Sal
the Singing Stone || la Piedra Cantora
Mistress Thimble || la Señora Dedal
the Honest Weigher || el Pesador Honrado
Granddad Kettle || el Abuelo Caldero
the Lamb of the Hills || el Cordero de las Colinas
Mother Sedge || la Madre Juncia
the Oak That Remembers || el Roble que Recuerda
Sister Lark || la Hermana Alondra
the Dust Prophet || el Profeta del Polvo
the Kind Ostler || el Mozo de Cuadra Bondadoso
Lady Hearthfire || la Dama del Hogar
the Bell Ringer of the Dawn || el Campanero del Alba
Old Mother Moss || la Vieja Madre Musgo
the Patient Mason || el Albañil Paciente
the Golden Sower || el Sembrador Dorado
Father Lamp || el Padre Candil
the Gentle Hangman's Widow || la Viuda del Verdugo Gentil
the Roadside Watcher || el Vigía del Camino
the Silver Heron || la Garza de Plata
Master Awl || el Maestro Lezna
the Blind Cartographer || el Cartógrafo Ciego
Mother Barley || la Madre Cebada
the Wind-Warden || el Guardián del Viento
Little Pebble the Blessed || el Pequeño Guijarro Bendito
the Lady of the Ninth Bell || la Dama de la Novena Campana
Uncle Tinder || el Tío Yesca
the Beekeeper of the Hills || la Apicultora de las Colinas
the First Shepherd || el Primer Pastor
Sister Thistle || la Hermana Cardo
the Drowned Bell || la Campana Ahogada
Goodwife Rowan || la Buena Esposa Serbal
the Smiling Debtor || el Deudor Sonriente
""",
)


# -- what the settlement is --------------------------------------------------------------------

LOCATION_TAGS: dict[str, tuple[str, ...]] = {
    "Coast": ("coast", "water"),
    "Coastal Harbor": ("coast", "water", "port"),
    "Coastal Defense": ("coast", "water"),
    "Island": ("coast", "water", "island"),
    "Island Fortress": ("coast", "water", "island"),
    "River": ("river", "water"),
    "River Crossing": ("river", "water"),
    "Confluence": ("river", "water"),
    "Delta": ("river", "water", "wet"),
    "Forest": ("forest",),
    "Forest Outpost": ("forest",),
    "Mountains": ("mountain",),
    "Mountain Pass": ("mountain", "border"),
    "Plains": ("plains", "grass"),
    "Great Plains": ("plains", "grass"),
    "Plains Fort": ("plains", "grass"),
    "Swamp": ("swamp", "wet"),
    "Underground": ("underground",),
    "Valley": ("valley",),
    "Central Valley": ("valley",),
    "Tundra": ("tundra", "cold"),
    "Desert": ("desert", "hot"),
    "Desert Stronghold": ("desert", "hot"),
    "Crossroads": ("crossroads", "travel"),
    "Border Control": ("border",),
}
BIOME_TAGS: dict[str, tuple[str, ...]] = {
    "Marine": ("water",),
    "Hot desert": ("desert", "hot"),
    "Cold desert": ("desert", "cold"),
    "Savanna": ("hot", "grass"),
    "Grassland": ("grass", "plains"),
    "Tropical seasonal forest": ("forest", "hot"),
    "Temperate deciduous forest": ("forest",),
    "Tropical rainforest": ("forest", "hot", "wet"),
    "Temperate rainforest": ("forest", "wet"),
    "Taiga": ("forest", "cold"),
    "Tundra": ("tundra", "cold"),
    "Glacier": ("tundra", "cold"),
    "Wetland": ("swamp", "wet"),
}
# The label of the specialty (a village's production, a villa's focus...) -> what it lives from
SPECIALTY_TAGS: dict[str, tuple[str, ...]] = {
    "Agriculture": ("farm",), "Livestock": ("herd",), "Mining": ("mine",), "Forestry": ("wood",),
    "Fishing": ("fish", "water"), "Crafting": ("craft",),
    "Commerce": ("trade",), "Craft": ("craft",), "Strategic": ("war",), "Religious": ("faith",),
    "Trade Hub": ("trade",), "Military Center": ("war",), "Religious Capital": ("faith",),
    "Artisan Hub": ("craft",), "Academic Center": ("learning",),
    "Political Center": ("court",), "Religious Center": ("faith",), "Commercial Hub": ("trade",),
    "Military Capital": ("war",), "Cultural Center": ("art",),
    "Military stronghold": ("war",), "Prison fortress": ("war",), "Trade checkpoint": ("trade",),
    "Resource defense": ("war",), "Border patrol": ("war", "border"), "Strategic garrison": ("war",),
    "Unusual shipping methods": ("trade", "travel"), "Food and beverage": ("food", "inn"),
    "Hospitality": ("inn",), "Information hub": ("trade",), "Connections": ("trade",),
    "Unscrupulous contractors": ("crime",),
}  # fmt: skip
TYPE_TAGS: dict[SettlementType, tuple[str, ...]] = {
    T.VILLAGE: ("village", "rural"),
    T.TRADING_POST: ("post", "trade", "travel"),
    T.VILLA: ("villa", "urban"),
    T.CITY: ("city", "urban", "big"),
    T.CAPITAL: ("capital", "urban", "big"),
    T.FORTIFICATION: ("fort", "war"),
}
GOVERNMENT_TAGS = (
    ("theocra", "theocracy"),
    ("monarch", "monarchy"),
    ("republic", "republic"),
    ("democra", "republic"),
    ("council", "council"),
)


@dataclass
class Environment:
    """What a finished settlement is, as the kinds ask for it."""

    tags: frozenset[str]
    factions: dict[str, list[Faction]] = field(default_factory=dict)  # public, by kind
    people: dict[str, list[Person]] = field(default_factory=dict)  # adults, by role
    places: dict[str, list[NotablePlace]] = field(default_factory=dict)  # by family
    deity: str | None = None

    def holds(self, token: str) -> bool:
        if token.startswith("fac:"):
            return token[4:] in self.factions
        if token.startswith("role:"):
            return token[5:] in self.people
        if token.startswith("place:"):
            return token[6:] in self.places
        if token == "deity":
            return self.deity is not None
        return token in self.tags


def environment(s: Settlement) -> Environment:
    """The tags, the public factions, the people and the places that the kinds read."""
    tags: set[str] = set(TYPE_TAGS[s.settlement_type])
    tags.update(LOCATION_TAGS.get(s.location.label, ()))
    tags.update(SPECIALTY_TAGS.get(s.specialty.label, ()))
    world = s.world
    deity = None
    if world is not None:
        tags.update(BIOME_TAGS.get(world.biome or "", ()))
        for flag, found in ((world.coast, ("coast", "water")), (world.river, ("river", "water"))):
            if flag:
                tags.update(found)
        if world.island:
            tags.update(("island", "coast", "water"))
        if world.port:
            tags.update(("port", "water"))
        if world.religion is not None and world.religion.deity:
            deity = world.religion.deity
    if tags & {"cold", "tundra", "mountain"}:
        tags.add("snow")
    if _hamlet(s):
        tags.add("hamlet")
    if s.worship_places:
        tags.add("worship")
    if any(place == "Sacred Grove" for place in s.worship_places):
        tags.add("grove")
    label = s.leadership.label.lower()
    tags.update(tag for word, tag in GOVERNMENT_TAGS if word in label)
    factions: dict[str, list[Faction]] = {}
    for f in sorted(s.society.factions, key=lambda f: (-f.influence, f.id)):
        if f.public:
            factions.setdefault(f.kind, []).append(f)
    people: dict[str, list[Person]] = {}
    for p in s.society.people:
        if p.age >= 18:
            people.setdefault(p.role, []).append(p)
    places: dict[str, list[NotablePlace]] = {}
    for place in s.notable_places:
        places.setdefault(family_of(place.kind), []).append(place)
    return Environment(frozenset(tags), factions, people, places, deity)


def fits(need: tuple[tuple[str, ...], ...], avoid: tuple[str, ...], env: Environment) -> bool:
    """Whether a kind with these conditions fits the environment."""
    if any(env.holds(token) for token in avoid):
        return False
    return all(any(env.holds(token) for token in group) for group in need)


# -- the words ---------------------------------------------------------------------------------


def _de(es: str) -> str:
    """Spanish "de" before a name or a noun with its article ("de la Dama", "del Viejo Tamsin")."""
    if es.startswith("el "):
        return "del " + es[3:]
    return "de " + es


def _with_article(preposition: str, name: str) -> str:
    """Spanish "de" or "a" before a name that starts with its article: "del Tintero Verde",
    "de las Máscaras", "al Tintero Verde", "a las Máscaras". A name without an article is kept."""
    article, _, rest = name.partition(" ")
    if article.lower() == "el":
        return f"{'del' if preposition == 'de' else 'al'} {rest}"
    if article.lower() in ("la", "las", "los"):
        return f"{preposition} {article.lower()} {rest}"
    return f"{preposition} {name}"


def _first(tokens: tuple[tuple[str, ...], ...], prefix: str, env: Environment) -> str | None:
    """The first token of the conditions with this prefix that is true of the settlement."""
    for group in tokens:
        for token in group:
            if token.startswith(prefix) and env.holds(token):
                return token[len(prefix) :]
    return None


def _person_text(p: Person, language: Language) -> str:
    return f"{p.name} ({p.profession.get(language)})"


def slots_for(
    s: Settlement,
    env: Environment,
    kind: FestivalKind | CustomKind,
    language: Language,
) -> dict[str, str]:
    """The words a text of a kind may use, in one language."""
    en = language is Language.EN
    key = f"{settlement_key(s)}/{kind.key}"
    slots = {"town": s.name}
    patrons = visible(PATRONS)
    if getattr(kind, "holy", False) and env.deity:
        patron = (env.deity, env.deity)
        de = f"de {env.deity}"
    else:
        patron = stable_pick(patrons, f"{key}/patron")
        de = _de(patron[1])
    slots["patron"] = patron[0 if en else 1]
    slots["patron_de"] = de
    slots["deity"] = env.deity or patron[0 if en else 1]
    family = _first(kind.need, "place:", env)
    if family is not None:
        place = stable_pick(env.places[family], f"{key}/place")
        raw = place_slots(place)[language]
        slots["place"] = raw["place"]
        if not en:
            slots.update(
                {
                    "place_de": raw["of_place"],
                    "place_en": raw["in_place"],
                    "place_a": raw["to_place"],
                }
            )
    fac = _first(kind.need, "fac:", env)
    if fac is not None:
        name = stable_pick(env.factions[fac], f"{key}/faction").name.get(language)
        slots["fac"] = name
        slots["fac_de"] = f"of {name}" if en else _with_article("de", name)
        slots["fac_a"] = f"to {name}" if en else _with_article("a", name)
    return slots


def _fill(text: str, slots: dict[str, str], grammars: dict[str, str], language: Language) -> str:
    """A text of a kind with its Spanish marks read and its slots written in."""
    if language is Language.ES:
        text = agreed(text, grammars)
    text = _SLOT.sub(lambda m: slots.get(m.group(1), m.group(0)), text)
    return euphony_es(text) if language is Language.ES else text


def _faction_grammars(
    env: Environment, kind: FestivalKind | CustomKind, key: str
) -> dict[str, str]:
    fac = _first(kind.need, "fac:", env)
    if fac is None:
        return {}
    chosen = stable_pick(env.factions[fac], f"{key}/faction")
    return {"f": grammar(chosen.name.es)}


# -- who leads a festival ------------------------------------------------------------------------

LEAD_PERSON = added_pairs(
    FROM,
    """
<who> leads the day. || Preside <who>.
It is led by <who>. || Corre a cargo de <who>.
<who> opens it and keeps order. || <who> abre los actos y vela por el orden.
<who> takes charge of it every year. || Cada año se ocupa de todo <who>.
The people follow the lead of <who> on that day. || Ese día la gente sigue lo que dispone <who>.
<who> is the one who gives the signal to begin. || Quien da la señal de comienzo es <who>.
""",
)
LEAD_FACTION = added_pairs(
    FROM,
    """
It is organised by <fac>. || Corre a cargo <fac_de>.
The running of it is in the hands of <fac>. || Al frente de los actos <f:está|están> <fac>.
It falls to <fac> to see that nothing is missing. || <fac> <f:se encarga|se encargan> de que no falte nada.
On the day, the last word belongs to the members of <fac>. || Ese día <f:manda|mandan> <fac>.
It opens with a ceremony of <fac>. || <fac> <f:abre|abren> los actos con su ceremonia propia.
The order of the day is set by <fac>. || <fac> <f:fija|fijan> el orden de la jornada.
""",
)
LEAD_RULER = added_pairs(
    FROM,
    """
<who>, who rules <town>, opens it in person. || <who>, que gobierna <town>, <n:lo|la|los|las> abre en persona.
The ruler of <town>, <who>, presides over it. || Preside quien gobierna <town>, <who>.
<who> is expected to attend as ruler of <town>. || Se espera que asista <who>, que gobierna <town>.
<who>, ruler of <town>, speaks first and pays for the first round. || <who>, que gobierna <town>, habla primero y paga la primera ronda.
""",
)


@dataclass(frozen=True)
class Leader:
    """Who leads a festival: a person, a public faction or the ruler."""

    kind: str  # "person" or "faction"
    id: str


def _leader(
    s: Settlement, env: Environment, kind: FestivalKind, taken: set[str]
) -> tuple[Leader, str, str] | None:
    """The first of the kind's ``lead`` tokens that has someone to lead: the leader and the name
    in English and Spanish. A person or faction that already leads a festival is left for the
    others when there is any other."""
    key = f"{settlement_key(s)}/{kind.key}/leader"
    for token in kind.lead:
        if token.startswith("fac:"):
            found: list = env.factions.get(token[4:], [])
        else:
            found = env.people.get(token[5:], [])
        if not found:
            continue
        free = [x for x in found if x.id not in taken] or found
        chosen = stable_pick(free, key)
        if isinstance(chosen, Faction):
            return Leader("faction", chosen.id), chosen.name.en, chosen.name.es
        who = (_person_text(chosen, Language.EN), _person_text(chosen, Language.ES))
        return Leader("person", chosen.id), who[0], who[1]
    return None


# -- the choice --------------------------------------------------------------------------------


def _hamlet(s: Settlement) -> bool:
    return s.settlement_type is T.VILLAGE and s.size.label in HAMLET_SIZES


def _count(s: Settlement, rng: random.Random, table: dict, hamlet: tuple[int, int]) -> int:
    low, high = hamlet if _hamlet(s) else table[s.settlement_type]
    return rng.randint(low, high)


def _weight(need: tuple[tuple[str, ...], ...]) -> int:
    return 3 if need else 1


def build_traditions(s: Settlement) -> tuple[list[Festival], list[Custom]]:
    """The festivals and customs of a finished settlement (version 18 and later).

    Own stream, ``derived_rng(seed, "festivals")``; nothing is drawn before the society, the
    rumours and the places are final, and no other stream is touched.
    """
    rng = derived_rng(s.seed if s.seed is not None else 0, "festivals")
    env = environment(s)
    key = settlement_key(s)
    kinds = [k for k in visible(FESTIVALS) if fits(k.need, k.avoid, env)]
    festivals: list[Festival] = []
    themes: set[str] = set()
    seasons: list[str] = []
    taken: set[str] = set()
    for _ in range(_count(s, rng, FESTIVAL_COUNT, HAMLET_FESTIVALS)):
        pool = [k for k in kinds if k.theme not in themes]
        if not pool:
            break
        kind = rng.choices(pool, [_weight(k.need) for k in pool])[0]
        themes.add(kind.theme)
        free = [x for x in kind.seasons if x not in seasons] or list(kind.seasons)
        season = rng.choice(free)
        seasons.append(season)
        has_hook = rng.random() < HOOK_CHANCE
        festivals.append(_festival(s, env, kind, season, has_hook, taken, key))
    festivals.sort(key=lambda f: SEASONS.index(f.season))
    customs: list[Custom] = []
    left = [k for k in visible(CUSTOMS) if fits(k.need, k.avoid, env)]
    for _ in range(_count(s, rng, CUSTOM_COUNT, HAMLET_CUSTOMS)):
        if not left:
            break
        custom = rng.choices(left, [_weight(k.need) for k in left])[0]
        left = [k for k in left if k is not custom]
        customs.append(_custom(s, env, custom, key))
    return festivals, customs


def _festival(
    s: Settlement,
    env: Environment,
    kind: FestivalKind,
    season: str,
    has_hook: bool,
    taken: set[str],
    key: str,
) -> Festival:
    lead = _leader(s, env, kind, taken) if kind.lead else None
    texts: dict[Language, list[str]] = {}
    grammars = _faction_grammars(env, kind, f"{key}/{kind.key}")
    name_es = _fill(kind.name[1], slots_for(s, env, kind, Language.ES), grammars, Language.ES)
    grammars["n"] = grammar(name_es)
    for language in LANGUAGES:
        i = 0 if language is Language.EN else 1
        slots = slots_for(s, env, kind, language)
        texts[language] = [
            _fill(kind.name[i], slots, grammars, language),
            _fill(kind.text[i], slots, grammars, language),
            _fill(kind.hook[i], slots, grammars, language) if has_hook else "",
        ]
    hook = LocalizedText(
        *(f"{THIS_YEAR[lang]} {texts[lang][2]}." if texts[lang][2] else "" for lang in LANGUAGES)
    )
    festival = Festival(
        key=kind.key,
        name=LocalizedText(*(texts[lang][0] for lang in LANGUAGES)),
        season=season,
        text=LocalizedText(*(texts[lang][1] for lang in LANGUAGES)),
        hook=hook,
        hook_secret=kind.hook_secret and has_hook,
    )
    if lead is not None:
        who, en, es = lead
        taken.add(who.id)
        festival.leader = LocalizedText(en, es)
        festival.leader_kind = who.kind
        festival.leader_id = who.id
    return festival


def _custom(s: Settlement, env: Environment, kind: CustomKind, key: str) -> Custom:
    grammars = _faction_grammars(env, kind, f"{key}/{kind.key}")
    texts = []
    for language in LANGUAGES:
        i = 0 if language is Language.EN else 1
        slots = slots_for(s, env, kind, language)
        texts.append(upper_first(_fill(kind.text[i], slots, grammars, language)))
    return Custom(key=kind.key, text=LocalizedText(*texts))


# -- the words of the sections -----------------------------------------------------------------


def _leader_sentence(s: Settlement, f: Festival, index: int, language: Language) -> str:
    """The sentence that says who leads a festival, or nothing when the whole place keeps it."""
    if not f.leader_kind:
        return ""
    en = language is Language.EN
    key = f"{settlement_key(s)}/festivals.lead.{f.leader_kind}"
    who = f.leader.get(language)
    slots = {
        "who": who,
        "fac": who,
        "fac_de": f"of {who}" if language is Language.EN else _with_article("de", who),
        "fac_a": f"to {who}" if language is Language.EN else _with_article("a", who),
        "town": s.name,
    }
    grammars = {"n": grammar(f.name.es)}
    if f.leader_kind == "faction":
        faction = next(x for x in s.society.factions if x.id == f.leader_id)
        grammars["f"] = grammar(faction.name.es)
        pool = LEAD_FACTION
    else:
        person = next(p for p in s.society.people if p.id == f.leader_id)
        pool = LEAD_RULER if person.role == "ruler" else LEAD_PERSON
    pair = framed(pool, index, f"{key}.{'ruler' if pool is LEAD_RULER else 'person'}")
    text = pair[0] if en else pair[1]
    return upper_first(_fill(text, slots, grammars, language))


def festival_paragraph(
    s: Settlement, f: Festival, index: int, language: Language, *, secret: bool = False
) -> str:
    """One festival as a paragraph: its name and season, what happens, who leads it and, when the
    hook is public (or ``secret``), what may go wrong."""
    with using_content(s.content):
        season = SEASON_NAME[language][f.season]
        parts = [f"{f.name.get(language)} ({season}): {f.text.get(language)}"]
        lead = _leader_sentence(s, f, index, language)
        if lead:
            parts.append(lead)
        if f.hook and (secret or not f.hook_secret):
            parts.append(f.hook.get(language))
    return " ".join(parts)


def festivals_section(s: Settlement, language: Language) -> str:
    """The section of the lore: a paragraph for each festival, then the customs as a list."""
    if not s.festivals and not s.customs:
        return ""
    blocks = [festival_paragraph(s, f, i, language) for i, f in enumerate(s.festivals)]
    if s.customs:
        lines = "\n".join(f"- {c.text.get(language)}" for c in s.customs)
        blocks.append(f"{CUSTOMS_LABEL[language]}:\n{lines}")
    return f"{HEADING[language]}:\n" + "\n\n".join(blocks)


def festivals_report_section(s: Settlement, language: Language) -> Section | None:
    """The section of the full report: the festivals and the customs as lists (a hook that
    reveals a secret is not here: it is in the game master's part)."""
    if not s.festivals and not s.customs:
        return None
    with using_content(s.content):
        blocks = []
        if s.festivals:
            items = []
            for i, f in enumerate(s.festivals):
                details = [f.text.get(language), _leader_sentence(s, f, i, language)]
                if f.hook and not f.hook_secret:
                    details.append(f.hook.get(language))
                season = SEASON_NAME[language][f.season]
                items.append(
                    Item(f"{f.name.get(language)} ({season})", tuple(d for d in details if d))
                )
            blocks.append(Items(tuple(items), FESTIVALS_LABEL[language], "count"))
        if s.customs:
            blocks.append(
                Items(
                    tuple(Item(c.text.get(language)) for c in s.customs),
                    CUSTOMS_LABEL[language],
                    "count",
                )
            )
    return Section(HEADING[language], tuple(blocks))


def festivals_master(s: Settlement, language: Language) -> str:
    """The hooks that reveal a secret, for the game master; nothing without any."""
    lines = [
        f"- {f.name.get(language)}: {f.hook.get(language)}" for f in s.festivals if f.hook_secret
    ]
    if not lines:
        return ""
    return f"{HOOKS_HEADING[language]}:\n" + "\n".join(lines)
