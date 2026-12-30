"""The FACTIONS / FACCIONES section and the game master's view of the factions.

The public section tells each public faction in a short paragraph (what it is, who leads it,
how strong it is, what it openly wants, who is in it) and weaves in the relations that are
known. Nothing in it betrays a hidden faction, a secret relation or a method: those are
rendered apart, for the game master, by ``factions_master`` and ``relations_master``.

The text draws no dice. The shape of each paragraph and the wording of each sentence are chosen
by counting (the position of the faction, its influence), so neighbours do not read alike.
"""

from collections import Counter
from collections.abc import Sequence

from .content import added, framed, framed_order, settlement_key, using_content
from .faction_agreement import AGREEMENT_FROM_16, GRAMMARS, grammar, plural, said
from .faction_goals_10 import PHRASES_10
from .i18n import Language, a_en, join_en, join_es
from .models import Faction, Person, Relation, Settlement
from .report import Item, Items, Section
from .society import agree
from .world_info import using_towns_of
from .world_lore import faction_kind

HEADING = {Language.EN: "FACTIONS", Language.ES: "FACCIONES"}
TIES_HEADING = {Language.EN: "TIES", Language.ES: "LAZOS"}
SECRET_RELATIONS_HEADING = {Language.EN: "SECRET RELATIONS", Language.ES: "RELACIONES SECRETAS"}
HIDDEN_HEADING = {Language.EN: "FACTIONS AT WORK", Language.ES: "FACCIONES EN ACCIÓN"}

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
# Content version 10: the phrase of each new kind
for _kind, (_en, _es) in PHRASES_10.items():
    KIND_PHRASE[Language.EN][_kind] = _en
    KIND_PHRASE[Language.ES][_kind] = _es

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
    "<name> is <kind>, led by <leader>, <aprof>.",
    "<leader>, <aprof>, leads <name>, <kind>.",
    "<name>, <kind>, is headed by <leader>, <aprof>.",
    added(9, "<name> is <kind>. At its head is <leader>, <aprof>."),
    added(9, "<leader>, <aprof>, is the head of <name>, <kind>."),
    added(9, "<name>, <kind>, takes its lead from <leader>, <aprof>."),
    added(9, "<name> is <kind>. Its head is <leader>, <aprof>."),
    added(9, "<name> is <kind> run by <leader>, <aprof>."),
    added(9, "<leader>, <aprof>, speaks for <name>, <kind>."),
    added(9, "<name> is <kind>, and its leader is <leader>, <aprof>."),
    added(9, "The head of <name>, <kind>, is <leader>, <aprof>."),
    added(9, "<name> answers to <leader>, <aprof>. It is <kind>."),
]
OPENINGS_ES = [
    "<name> es <kind> que dirige <leader>, <prof>.",
    "<leader>, <prof>, dirige <name>, <kind>.",
    "Al frente de <name>, <kind>, está <leader>, <prof>.",
    added(9, "<name> es <kind>. A su cabeza está <leader>, <prof>."),
    added(9, "<leader>, <prof>, es quien encabeza <name>, <kind>."),
    added(9, "<name>, <kind>, sigue la guía de <leader>, <prof>."),
    added(9, "<name> es <kind>. Su responsable es <leader>, <prof>."),
    added(9, "<name> es <kind> que lleva <leader>, <prof>."),
    added(9, "<leader>, <prof>, habla en nombre de <name>, <kind>."),
    added(9, "<name> es <kind>, y su líder es <leader>, <prof>."),
    added(9, "La cabeza de <name>, <kind>, es <leader>, <prof>."),
    added(9, "<name> responde ante <leader>, <prof>. Es <kind>."),
]
STRENGTH_EN = {
    1: [
        "It hardly counts in the settlement.",
        "Its weight in the settlement is slight.",
        "Few outside its own walls give it a thought.",
        "It is among the smallest voices here.",
        added(9, "It barely makes itself felt here."),
        added(9, "Its voice is faint, and few turn to hear it."),
        added(9, "Few have heard of it, and fewer take it seriously."),
        added(9, "It counts for little in the streets."),
        added(9, "It is easy to overlook."),
    ],
    2: [
        "It has little weight, though some listen to it.",
        "It is small, but it is not ignored.",
        "It is heard now and then, and seldom obeyed.",
        "Few fear it, and a few rely on it.",
        added(9, "It has a little influence, enough to be noticed."),
        added(9, "Some listen when it speaks, though most do not."),
        added(9, "It is no great power, but it is not nothing."),
        added(9, "A few doors open to it, and a few stay shut."),
        added(9, "It makes itself heard in a small way."),
    ],
    3: [
        "It carries some weight in the settlement.",
        "Anyone who wants to be heard here takes its opinion into account.",
        "It is neither the loudest voice nor the quietest.",
        "It has enough weight to tip a close decision.",
        added(9, "It is one of the voices that count."),
        added(9, "Its opinion is asked for more often than it is ignored."),
        added(9, "It has its share of a say here."),
        added(9, "It cannot be left out, though it does not take the lead."),
        added(9, "It matters here without ruling here."),
    ],
    4: [
        "Little is decided here without hearing it.",
        "It is one of the strongest voices in the settlement.",
        "It is listened to in most of the streets.",
        "Few dare to cross it openly.",
        added(9, "Many wait to learn what it thinks before they act."),
        added(9, "Its word reaches well beyond its own door."),
        added(9, "It is hard to carry a point against it."),
        added(9, "It is a force to be reckoned with in the settlement."),
    ],
    5: [
        "Nothing of weight is decided here against its will.",
        "At present no voice in the settlement is louder than its own.",
        "Everyone here has to reckon with it sooner or later.",
        "It has the last word on most things that matter.",
        added(9, "Little moves here without its leave."),
        added(9, "Its word is close to law here."),
        added(9, "Others here bend to it, or look for ways around its power."),
        added(9, "It holds more sway here than anyone else."),
    ],
}
STRENGTH_ES = {
    1: [
        "Apenas cuenta en el lugar.",
        "Su peso en el lugar es escaso.",
        "Pocos fuera de sus puertas piensan en {él|ella}.",
        "Es una de las voces más pequeñas del lugar.",
        added(9, "Apenas se hace notar en el lugar."),
        added(9, "Su voz es débil, y pocos se vuelven a oírla."),
        added(9, "Pocos han oído hablar de {él|ella}, y menos aún {lo|la} toman en serio."),
        added(9, "Cuenta poco en las calles."),
        added(9, "Es fácil no reparar en {él|ella}."),
    ],
    2: [
        "Tiene poco peso, aunque hay quien le hace caso.",
        "Es {pequeño|pequeña}, pero no pasa {inadvertido|inadvertida}.",
        "Se {le|la} oye de vez en cuando y pocas veces se {le|la} obedece.",
        "Pocos {lo|la} temen, y unos cuantos cuentan con {él|ella}.",
        added(9, "Tiene algo de influencia, lo bastante para hacerse notar."),
        added(9, "Algunos escuchan cuando habla, aunque la mayoría no."),
        added(9, "No es un gran poder, pero tampoco es nada."),
        added(9, "Se le abren algunas puertas, y otras siguen cerradas."),
        added(9, "Se hace oír, aunque sin alzar mucho la voz."),
    ],
    3: [
        "Tiene su peso en el lugar.",
        "Quien quiere hacerse oír aquí suele tener en cuenta su opinión.",
        "No es la voz más fuerte ni la más débil.",
        "Pesa lo bastante para inclinar una decisión reñida.",
        added(9, "Es una de las voces que cuentan."),
        added(9, "Se pide su opinión más a menudo de lo que se la ignora."),
        added(9, "Tiene su parte de voz en el lugar."),
        added(9, "No se le puede dejar fuera, aunque no lleve la voz cantante."),
        added(9, "Importa en el lugar sin llegar a mandar."),
    ],
    4: [
        "Aquí se decide poco sin escuchar su opinión.",
        "Es una de las voces más fuertes del lugar.",
        "Se {le|la} escucha en casi todas las calles.",
        "Pocos se atreven a plantarle cara.",
        added(9, "Muchos esperan a saber qué opina antes de actuar."),
        added(9, "Su palabra llega bastante más lejos que su puerta."),
        added(9, "Es difícil sacar adelante algo en su contra."),
        added(9, "Es una fuerza con la que hay que contar en el lugar."),
    ],
    5: [
        "Nada importante se decide aquí contra su voluntad.",
        "Hoy por hoy, ninguna voz del lugar suena más fuerte que la suya.",
        "Todo el mundo tiene que contar con {él|ella} tarde o temprano.",
        "Tiene la última palabra en casi todo lo que importa.",
        added(9, "Aquí poco se mueve sin su permiso."),
        added(9, "Su palabra es casi ley aquí."),
        added(9, "Los demás se pliegan a su voluntad o buscan cómo rodear su poder."),
        added(9, "Tiene más peso aquí que nadie."),
    ],
}
GOAL_EN = [
    "It wants to <goal>.",
    "Its declared aim is to <goal>.",
    "For now it is working to <goal>.",
    added(9, "Its aim is to <goal>."),
    added(9, "It has set itself to <goal>."),
    added(9, "Its people are working to <goal>."),
    added(9, "What it wants is to <goal>."),
    added(9, "It intends to <goal>."),
    added(9, "Its stated purpose is to <goal>."),
    added(9, "It hopes to <goal>."),
    added(9, "It makes no secret of wanting to <goal>."),
    added(9, "In the open, it is trying to <goal>."),
    added(9, "These days it is busy trying to <goal>."),
]
GOAL_ES = [
    "Quiere <goal>.",
    "Su objetivo declarado es <goal>.",
    "Por ahora trabaja para <goal>.",
    added(9, "Su meta es <goal>."),
    added(9, "Se ha propuesto <goal>."),
    added(9, "Los suyos trabajan para <goal>."),
    added(9, "Lo que busca es <goal>."),
    added(9, "Pretende <goal>."),
    added(9, "Su propósito declarado es <goal>."),
    added(9, "Espera <goal>."),
    added(9, "No oculta que quiere <goal>."),
    added(9, "A las claras, intenta <goal>."),
    added(9, "Estos días se afana en <goal>."),
]
MEMBERS_EN = [
    "Among its people are <list>.",
    "It counts <list> among its members.",
    added(9, "Its ranks include <list>."),
    added(9, "Its members include <list>."),
    added(9, "<list> are among its members."),
    added(9, "Also in its ranks are <list>."),
    added(9, "It can count on <list>."),
    added(9, "It has <list> among its own."),
    added(9, "It numbers <list> among its people."),
]
MEMBERS_ONE_EN = [
    "<list> is one of its people.",
    "It counts <list> among its members.",
    added(9, "Its ranks include <list>."),
    added(9, "Its members include <list>."),
    added(9, "<list> is among its members."),
    added(9, "Also in its ranks is <list>."),
    added(9, "It can count on <list>."),
    added(9, "It has <list> among its own."),
    added(9, "It numbers <list> among its people."),
]
MEMBERS_ES = [
    "Entre los suyos están <list>.",
    "Cuenta con <list> entre sus miembros.",
    added(9, "Entre sus filas se cuentan <list>."),
    added(9, "Entre sus miembros están <list>."),
    added(9, "<list> están entre sus miembros."),
    added(9, "También figuran en sus filas <list>."),
    added(9, "Puede contar con <list>."),
    added(9, "Tiene entre los suyos a <list>."),
    added(9, "Cuenta a <list> entre los suyos."),
]
MEMBERS_ONE_ES = [
    "Entre los suyos está <list>.",
    "Cuenta con <list> entre sus miembros.",
    added(9, "Entre sus filas se cuenta <list>."),
    added(9, "Entre sus miembros está <list>."),
    added(9, "<list> está entre sus miembros."),
    added(9, "También figura en sus filas <list>."),
    added(9, "Puede contar con <list>."),
    added(9, "Tiene entre los suyos a <list>."),
    added(9, "Cuenta a <list> entre los suyos."),
]
# the order of the parts, so that neighbours differ in shape
ORDERS = [
    ("strength", "goal", "members"),
    ("goal", "members", "strength"),
    ("members", "goal", "strength"),
    ("goal", "strength", "members"),
    added(9, ("strength", "members", "goal")),
    added(9, ("members", "strength", "goal")),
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


def _clause_es(goal: str) -> str:
    """A Spanish goal as a clause that follows "Quiere", "es" or "para": "lograr que x" -> "que x"."""
    for lead in ("lograr que ", "conseguir que ", "hacer que "):
        if goal.startswith(lead):
            return "que " + goal[len(lead) :]
    return goal


def _least_used(
    phrases: Sequence[str], start: int, used: Counter[str] | None, key: str = ""
) -> str:
    """The phrase told least so far (the first from ``start`` on among equals), noted as used.

    From content version 9 the phrases are walked in the order of the settlement and the slot."""
    phrases = framed_order(phrases, key)
    n = len(phrases)
    order = [phrases[(start + k) % n] for k in range(n)]
    best = min(order, key=lambda p: used[p] if used is not None else 0)
    if used is not None:
        used[best] += 1
    return best


def _gender(faction: Faction) -> str:
    """The grammatical gender of a faction in Spanish, from the article of its kind."""
    return "m" if KIND_PHRASE[Language.ES][faction.kind].startswith("un ") else "f"


def faction_paragraph(
    s: Settlement,
    faction: Faction,
    index: int,
    language: Language,
    used: Counter[str] | None = None,
) -> str:
    """The paragraph of a public faction (``index`` is its position among the public ones).

    ``used`` counts the phrases of the strength already told, so that neighbours differ."""
    en = language is Language.EN
    key = settlement_key(s)
    people = _people(s)
    leader = people[faction.leader]
    prof = _prof(leader, language)
    slots = {
        "name": faction.name.get(language),
        "kind": faction_kind(s, faction.kind, KIND_PHRASE[language][faction.kind], language),
        "leader": leader.name,
        "prof": prof,
        "aprof": a_en(prof) if en else prof,
        "goal": faction.goal.get(language) if en else _clause_es(faction.goal.get(language)),
    }

    def agreed_es(template: str) -> str:
        """A Spanish text read for the name of the faction: its verbs and pronouns agree with it
        (the opening from content version 15, the rest of the paragraph from version 16)."""
        with using_content(s.content), using_towns_of(s):
            return said(template, {"f": grammar(faction.name.es)})

    def fill(template: str) -> str:
        if not en:
            template = agreed_es(template)
        for key, value in slots.items():
            template = template.replace(f"<{key}>", value)
        return template

    openings = OPENINGS_EN if en else OPENINGS_ES
    level = faction.influence
    strengths = (STRENGTH_EN if en else STRENGTH_ES)[level]
    goals = GOAL_EN if en else GOAL_ES
    members = [people[m].name for m in faction.members]
    strength = _least_used(strengths, index + level, used, f"{key}/factions.strength.{level}")
    told = {
        # up to version 15 the strength agrees with the kind ("{él|ella}"), from 16 with the name
        "strength": agree(strength if en else agreed_es(strength), _gender(faction)),
        "goal": fill(framed(goals, index + 1, f"{key}/factions.goal")),
        "members": "",
    }
    if members:
        joined = join_en(members) if en else join_es(members)
        one = len(members) == 1
        templates = (
            (MEMBERS_ONE_EN if one else MEMBERS_EN)
            if en
            else (MEMBERS_ONE_ES if one else MEMBERS_ES)
        )
        template = framed(templates, index, f"{key}/factions.members.{'one' if one else 'many'}")
        told["members"] = (template if en else agreed_es(template)).replace("<list>", joined)
    parts = [fill(framed(openings, index, f"{key}/factions.opening"))]
    order = framed(ORDERS, index + index // 3, f"{key}/factions.order")
    parts += [told[k] for k in order if told[k]]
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


BONDS_LEAD = {
    Language.EN: "Some ties between neighbours are common knowledge.",
    Language.ES: "Hay lazos entre vecinos que todo el mundo conoce.",
}


def bonds_paragraph(s: Settlement, language: Language) -> str:
    """The known bonds between people: a lead-in and one sentence each, in one paragraph."""
    reasons = [
        r.reason.get(language)
        for r in known_relations(s)
        if r.source_type == r.target_type == "person"
    ]
    return " ".join([BONDS_LEAD[language], *reasons]) if reasons else ""


def factions_section(s: Settlement, language: Language) -> str:
    """Heading and one paragraph per public faction, then the known bonds of the people."""
    used: Counter[str] = Counter()
    paragraphs = [
        faction_paragraph(s, f, i, language, used) for i, f in enumerate(public_factions(s))
    ]
    bonds = bonds_paragraph(s, language)
    if bonds:
        paragraphs.append(bonds)
    if not paragraphs:
        return ""
    heading = HEADING[language] if public_factions(s) else TIES_HEADING[language]
    return f"{heading}:\n" + "\n\n".join(paragraphs)


# -- the game master -----------------------------------------------------------------------------


def _agrees(s: Settlement, faction: Faction, one: str, many: str) -> str:
    """A Spanish verb of the lines of the game master: plural for a plural name, from version 15.
    The lines are written long after the settlement was made, so the version is its own."""
    return many if s.content >= 15 and plural(faction.name.es) else one


def _acts(s: Settlement, faction: Faction) -> str:
    return _agrees(s, faction, "actúa", "actúan")


def _wants(s: Settlement, faction: Faction) -> str:
    return _agrees(s, faction, "Quiere", "Quieren")


def _named(s: Settlement, faction: Faction, old: str, forms: tuple[str, str, str, str]) -> str:
    """A Spanish word of the lines of the game master that agrees with the name of the faction in
    gender and number (``forms``: "oculto", "oculta", "ocultos", "ocultas"), from version 16;
    before, ``old`` is used, which read every hidden faction as feminine."""
    if s.content < AGREEMENT_FROM_16:
        return old
    return forms[GRAMMARS.index(grammar(faction.name.es))]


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
                + (f"works by {method}" if en else f"{_acts(s, f)} {method}")
                + "."
                + (f" Influence {f.influence} of 5." if en else f" Influencia {f.influence} de 5.")
            )
        else:
            leader = people[f.leader].name
            others = [people[m].name for m in f.members]
            kind = faction_kind(s, f.kind, KIND_PHRASE[language][f.kind], language)
            with_ = ""
            if others:
                with_ = (" with " if en else " con ") + (join_en(others) if en else join_es(others))
            goal = f.goal.get(language) if en else _clause_es(f.goal.get(language))
            if en:
                line = (
                    f"- {f.name.en} (hidden: {kind}), led by {leader}{with_}. It wants to {goal}. It works by {method}."
                    f" Influence {f.influence} of 5."
                )
            else:
                hidden = _named(s, f, "oculta", ("oculto", "oculta", "ocultos", "ocultas"))
                led = _named(s, f, "dirigida", ("dirigido", "dirigida", "dirigidos", "dirigidas"))
                line = (
                    f"- {f.name.es} ({hidden}: {kind}), {led} por {leader}{with_}. {_wants(s, f)} {goal}. {_acts(s, f).capitalize()} {method}."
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


# -- the full report -----------------------------------------------------------------------------

FULL_HEADING = {
    Language.EN: ("FACTIONS", "KNOWN BONDS"),
    Language.ES: ("FACCIONES", "VÍNCULOS CONOCIDOS"),
}
LEADER_WORD = {Language.EN: "led by", Language.ES: "dirige"}
INFLUENCE_WORD = {Language.EN: "influence {n} of 5", Language.ES: "influencia {n} de 5"}


def _end_name(s: Settlement, kind: str, ident: str, language: Language) -> str:
    if kind == "person":
        return _people(s)[ident].name
    return next(f.name.get(language) for f in s.society.factions if f.id == ident)


def faction_report_sections(s: Settlement, language: Language) -> list[Section]:
    """The public factions and the known bonds for the full report (no methods, no secrets)."""
    factions = public_factions(s)
    if not factions:
        return []
    people = _people(s)
    en = language is Language.EN
    title, bonds_title = FULL_HEADING[language]
    entries = []
    for f in factions:
        kind = KIND_PHRASE[language][f.kind].split(" ", 1)[1]
        who = [people[f.leader].name] + [people[m].name for m in f.members]
        details = []
        if f.members:
            details.append(f"{'Members' if en else 'Miembros'}: {', '.join(who[1:])}")
        details.append(f"{'Aim' if en else 'Objetivo'}: {f.goal.get(language)}")
        entries.append(
            Item(
                f"{f.name.get(language)} ({kind}; {INFLUENCE_WORD[language].format(n=f.influence)})"
                f": {LEADER_WORD[language]} {people[f.leader].name}",
                tuple(details),
            )
        )
    sections = [Section(title, (Items(tuple(entries)),))]
    relations = known_relations(s)
    if relations:
        labels = KIND_LABEL[language]
        bonds = []
        for r in relations:
            a = _end_name(s, r.source_type, r.source, language)
            b = _end_name(s, r.target_type, r.target, language)
            link = " > " if r.kind in ("debt", "blackmail", "loyalty") else " - "
            bonds.append(Item(f"{labels[r.kind]}: {a}{link}{b}"))
        sections.append(Section(bonds_title, (Items(tuple(bonds)),)))
    return sections
