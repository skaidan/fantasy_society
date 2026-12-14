"""The FACTIONS / FACCIONES section and the game master's view of the factions.

The public section tells each public faction in a short paragraph (what it is, who leads it,
how strong it is, what it openly wants, who is in it) and weaves in the relations that are
known. Nothing in it betrays a hidden faction, a secret relation or a method: those are
rendered apart, for the game master, by ``factions_master`` and ``relations_master``.

The text draws no dice. The shape of each paragraph and the wording of each sentence are chosen
by counting (the position of the faction, its influence), so neighbours do not read alike.
"""

from .i18n import Language, join_en, join_es
from .models import Faction, Person, Relation, Settlement
from .society import agree
from .society_lore import _a_en

HEADING = {Language.EN: "FACTIONS", Language.ES: "FACCIONES"}
SECRET_RELATIONS_HEADING = {Language.EN: "SECRET RELATIONS", Language.ES: "RELACIONES SECRETAS"}
HIDDEN_HEADING = {Language.EN: "FACTIONS", Language.ES: "FACCIONES"}

KIND_PHRASE = {
    Language.EN: {
        "guild": "a guild of craftsfolk", "merchants": "a company of merchants",
        "noble": "a noble house", "temple": "a religious order", "criminal": "a band of criminals",
        "guard": "a circle of the guard", "scholars": "a circle of scholars",
        "popular": "a popular movement", "farmers": "a league of farmers",
        "caravaneers": "a league of caravan hands", "veterans": "a brotherhood of veterans",
        "household": "a circle of retainers", "burghers": "a league of burghers",
        "court": "a party of the court",
    },
    Language.ES: {
        "guild": "un gremio de gente de oficio", "merchants": "una compañía de mercaderes",
        "noble": "una casa noble", "temple": "una orden religiosa", "criminal": "una banda criminal",
        "guard": "un círculo de la guardia", "scholars": "un círculo de estudiosos",
        "popular": "un movimiento popular", "farmers": "una liga de campesinos",
        "caravaneers": "una hermandad de caravaneros", "veterans": "una cofradía de veteranos",
        "household": "un círculo de allegados", "burghers": "una liga de burgueses",
        "court": "un partido de la corte",
    },
}  # fmt: skip

KIND_LABEL = {
    Language.EN: {
        "alliance": "Alliance", "debt": "Debt", "rivalry": "Rivalry", "love": "Love",
        "blackmail": "Blackmail", "loyalty": "Loyalty", "old_grudge": "Old grudge",
        "shared_secret": "Shared secret",
    },
    Language.ES: {
        "alliance": "Alianza", "debt": "Deuda", "rivalry": "Rivalidad", "love": "Amor",
        "blackmail": "Chantaje", "loyalty": "Lealtad", "old_grudge": "Viejo rencor",
        "shared_secret": "Secreto compartido",
    },
}  # fmt: skip

OPENINGS_EN = [
    "<name> is <kind>, led by <leader>, <prof>.",
    "<leader>, <aprof>, leads <name>, <kind>.",
    "<name>, <kind>, answers to <leader>, <aprof>.",
]
OPENINGS_ES = [
    "<name> es <kind> que dirige <leader>, <prof>.",
    "<leader>, <prof>, dirige <name>, <kind>.",
    "<name>, <kind>, responde ante <leader>, <prof>.",
]
STRENGTH_EN = {
    1: ["It hardly counts in the settlement.", "Its weight in the settlement is slight."],
    2: ["It has little weight, though some listen to it.", "It is small, but it is not ignored."],
    3: ["It counts for something in the settlement.",
        "Anyone who wants to be heard here takes its opinion into account."],
    4: ["Little is decided here without hearing it.",
        "It is one of the strongest voices in the settlement."],
    5: ["Nothing of weight is decided here against its will.",
        "For now, no voice in the settlement is louder than its own."],
}  # fmt: skip
STRENGTH_ES = {
    1: ["Apenas cuenta en el lugar.", "Su peso en el lugar es escaso."],
    2: ["Tiene poco peso, aunque hay quien le hace caso.", "Es pequeña, pero no pasa inadvertida."],
    3: ["Cuenta para algo en el lugar.",
        "Quien quiere hacerse oír aquí suele tener en cuenta su opinión."],
    4: ["Aquí se decide poco sin escuchar su opinión.", "Es una de las voces más fuertes del lugar."],
    5: ["Nada importante se decide aquí contra su voluntad.",
        "Por ahora, ninguna voz del lugar suena más fuerte que la suya."],
}  # fmt: skip
GOAL_EN = [
    "It wants to <goal>.",
    "Its declared aim is to <goal>.",
    "For now it is working to <goal>.",
]
GOAL_ES = [
    "Quiere <goal>.",
    "Su objetivo declarado es <goal>.",
    "Por ahora trabaja para <goal>.",
]
MEMBERS_EN = ["Among its people are <list>.", "It counts <list> among its members."]
MEMBERS_ES = ["Entre los suyos están <list>.", "Cuenta con <list> entre sus miembros."]
# the order of the parts, so that neighbours differ in shape
ORDERS = [
    ("strength", "goal", "members"),
    ("goal", "members", "strength"),
    ("members", "goal", "strength"),
    ("goal", "strength", "members"),
]


def _people(s: Settlement) -> dict[str, Person]:
    return {p.id: p for p in s.society.people}


def public_factions(s: Settlement) -> list[Faction]:
    return [f for f in s.society.factions if f.public]


def known_relations(s: Settlement) -> list[Relation]:
    """The relations that the settlement knows, and whose ends are not hidden."""
    hidden = {f.id for f in s.society.factions if not f.public}
    return [
        r
        for r in s.society.relations
        if r.known and r.source not in hidden and r.target not in hidden
    ]


def _prof(person: Person, language: Language) -> str:
    return person.profession.get(language)


def faction_paragraph(s: Settlement, faction: Faction, index: int, language: Language) -> str:
    """The paragraph of a public faction (``index`` is its position among the public ones)."""
    en = language is Language.EN
    people = _people(s)
    leader = people[faction.leader]
    prof = _prof(leader, language)
    slots = {
        "name": faction.name.get(language),
        "kind": KIND_PHRASE[language][faction.kind],
        "leader": leader.name,
        "prof": prof,
        "aprof": _a_en(prof) if en else prof,
        "goal": agree(faction.goal.get(language), "m"),
    }

    def fill(template: str) -> str:
        for key, value in slots.items():
            template = template.replace(f"<{key}>", value)
        return template

    openings = OPENINGS_EN if en else OPENINGS_ES
    strengths = (STRENGTH_EN if en else STRENGTH_ES)[faction.influence]
    goals = GOAL_EN if en else GOAL_ES
    members = [people[m].name for m in faction.members]
    told = {
        "strength": strengths[(index + faction.influence) % len(strengths)],
        "goal": fill(goals[(index + 1) % len(goals)]),
        "members": "",
    }
    if members:
        joined = join_en(members) if en else join_es(members)
        template = (MEMBERS_EN if en else MEMBERS_ES)[index % 2]
        told["members"] = template.replace("<list>", joined)
    parts = [fill(openings[index % 3])]
    parts += [told[k] for k in ORDERS[(index + index // 3) % len(ORDERS)] if told[k]]
    parts += _relation_sentences(s, faction, language)
    return " ".join(parts)


def _relation_sentences(s: Settlement, faction: Faction, language: Language) -> list[str]:
    """What is known of the bonds of a faction, told once: a bond between two factions goes with
    the one that comes first."""
    order = [f.id for f in public_factions(s)]
    out = []
    for r in known_relations(s):
        mine = (r.source, r.source_type) == (faction.id, "faction") or (
            r.target,
            r.target_type,
        ) == (
            faction.id,
            "faction",
        )
        if not mine:
            continue
        if r.source_type == r.target_type == "faction":
            other = r.target if r.source == faction.id else r.source
            if order.index(other) < order.index(faction.id):
                continue
        out.append(r.reason.get(language))
    return out


def bonds_paragraph(s: Settlement, language: Language) -> str:
    """The known bonds between people: one sentence each, in one paragraph."""
    return " ".join(
        r.reason.get(language)
        for r in known_relations(s)
        if r.source_type == r.target_type == "person"
    )


def factions_section(s: Settlement, language: Language) -> str:
    """Heading and one paragraph per public faction, then the known bonds of the people."""
    paragraphs = [faction_paragraph(s, f, i, language) for i, f in enumerate(public_factions(s))]
    bonds = bonds_paragraph(s, language)
    if bonds:
        paragraphs.append(bonds)
    if not paragraphs:
        return ""
    return f"{HEADING[language]}:\n" + "\n\n".join(paragraphs)


# -- the game master -----------------------------------------------------------------------------


def factions_master(s: Settlement, language: Language) -> str:
    """Every faction as the game master needs it: the hidden ones whole, the public ones with
    the method that the section of the lore does not tell."""
    if not s.society.factions:
        return ""
    en = language is Language.EN
    people = _people(s)
    lines = []
    for f in s.society.factions:
        method = f.method.get(language)
        if f.public:
            line = (
                f"- {f.name.get(language)}: "
                + (f"goes about it by {method}" if en else f"lo intenta {method}")
                + "."
                + (f" Influence {f.influence} of 5." if en else f" Influencia {f.influence} de 5.")
            )
        else:
            leader = people[f.leader].name
            others = [people[m].name for m in f.members]
            kind = KIND_PHRASE[language][f.kind]
            with_ = ""
            if others:
                with_ = (" with " if en else " con ") + (join_en(others) if en else join_es(others))
            goal = f.goal.get(language)
            if en:
                line = (
                    f"- {f.name.en} (hidden: {kind}), led by {leader}{with_}. It wants to {goal} by {method}."
                    f" Influence {f.influence} of 5."
                )
            else:
                line = (
                    f"- {f.name.es} (oculta: {kind}), dirigida por {leader}{with_}. Quiere {goal}, {method}."
                    f" Influencia {f.influence} de 5."
                )
        lines.append(line)
    return f"{HIDDEN_HEADING[language]}:\n" + "\n".join(lines)


def relations_master(s: Settlement, language: Language) -> str:
    """The secret relations, each with its kind."""
    secret = [r for r in s.society.relations if not r.known]
    if not secret:
        return ""
    labels = KIND_LABEL[language]
    lines = [f"- {labels[r.kind]}: {r.reason.get(language)}" for r in secret]
    return f"{SECRET_RELATIONS_HEADING[language]}:\n" + "\n".join(lines)


def master_blocks(s: Settlement, language: Language) -> str:
    """The factions and secret relations for the game master, or nothing without either."""
    blocks = [factions_master(s, language), relations_master(s, language)]
    return "\n\n".join(b for b in blocks if b)
