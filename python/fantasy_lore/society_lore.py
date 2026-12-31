"""The PEOPLE / GENTE section: one short paragraph per key character, in both languages.

The text is written from the stored data and draws no dice. The variant of each sentence is
chosen by counting (the position of the person and of their role), so neighbours do not read
alike. Secrets are never told here: ``secrets_section`` renders them apart, for the game master.
Templates use ``<name>``-style slots and ``{masculine|feminine}`` marks for what depends on the
gender of the person (English pronouns, Spanish articles and clitics).
"""

from .district_lore import ROLLED
from .glance import glance_line, glance_lines
from .i18n import (
    NUMBERS_EN,
    NUMBERS_ES,
    Language,
    a_en,
    article_es,
    district_name,
    join_list,
    upper_first,
)
from .models import Family, FamilyMember, Person, Settlement
from .pickers import framed, settlement_key
from .places import place_ref
from .report import Item, Items, Section
from .society import agree

HEADING = {Language.EN: "PEOPLE", Language.ES: "GENTE"}
SECRETS_HEADING = {Language.EN: "SECRETS", Language.ES: "SECRETOS"}

STANDING_EN = {
    "noble": "of noble stock", "merchant": "merchants", "craft": "craftsfolk",
    "common": "common folk", "poor": "people of little means",
}  # fmt: skip
STANDING_ES = {
    "noble": "de sangre noble", "merchant": "mercaderes", "craft": "gente de oficio",
    "common": "gente corriente", "poor": "gente de pocos recursos",
}  # fmt: skip
STANDING_WORD = {
    Language.EN: {"noble": "noble", "merchant": "merchant", "craft": "craft", "common": "common", "poor": "poor"},
    Language.ES: {"noble": "noble", "merchant": "mercantil", "craft": "artesana", "common": "corriente", "poor": "pobre"},
}  # fmt: skip

KINSHIP_WORD = {
    Language.EN: {
        "spouse": ("husband", "wife"), "child": ("son", "daughter"), "parent": ("father", "mother"),
        "sibling": ("brother", "sister"), "grandchild": ("grandson", "granddaughter"),
        "head": ("head of the family", "head of the family"),
    },
    Language.ES: {
        "spouse": ("esposo", "esposa"), "child": ("hijo", "hija"), "parent": ("padre", "madre"),
        "sibling": ("hermano", "hermana"), "grandchild": ("nieto", "nieta"),
        "head": ("cabeza de familia", "cabeza de familia"),
    },
}  # fmt: skip


TENDED = {"Shrine", "Shrines", "Altar", "Altars", "Sacred Grove", "Sacred Site", "Sacred Sites"}


def district_ref(settlement: Settlement, index: int, language: Language) -> str:
    """ "in the Harbor" / "en el Puerto" for a rolled district, the bare name for a map's."""
    d = settlement.districts[index]
    name = district_name(d, language)
    if d.id is None and d.name in ROLLED:
        article = ROLLED[d.name][1]
        return f"the {name}" if language is Language.EN else f"{article.lower()} {name}"
    return name


def stage_en(age: int, gender: str) -> str:
    who = "woman" if gender == "f" else "man"
    if age < 30:
        return f"a young {who}"
    if age >= 65:
        return f"an elderly {who}"
    part = "early" if age % 10 <= 3 else "mid" if age % 10 <= 6 else "late"
    tens = {3: "thirties", 4: "forties", 5: "fifties", 6: "sixties"}[age // 10]
    joint = "-" if part == "mid" else " "
    return f"a {who} in {'her' if gender == 'f' else 'his'} {part}{joint}{tens}"


_TENS_ES = {2: "veinte", 3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta"}


def stage_es(age: int, gender: str) -> str:
    who = "una mujer" if gender == "f" else "un hombre"
    if age < 30:
        return f"{who} joven"
    if age >= 65:
        return f"{who} ya mayor"
    tens, unit = divmod(age, 10)
    word = _TENS_ES[tens]
    if unit <= 3:
        return f"{who} de {word} y pocos"
    if unit <= 6:
        return f"{who} de unos {word} y cinco"
    return f"{who} de {word} y tantos"


def household(person: Person, family: Family, language: Language) -> list[str]:
    """The relatives of the head, told with the words of the person: "his wife", "two sons"."""
    en = language is Language.EN
    words = KINSHIP_WORD[language]
    poss = "su" if not en else ("her" if person.gender == "f" else "his")
    others = [m for m in family.members if m.person != person.id]
    parts: list[str] = []

    def one(kind: str, m: FamilyMember) -> str:
        w = words[kind][1 if m.gender == "f" else 0]
        return f"{poss} {w}"

    for kind in ("spouse", "parent", "sibling"):
        parts += [one(kind, m) for m in others if m.kinship == kind]
    kids = [m for m in others if m.kinship == "child"]
    if len(kids) == 1:
        w = words["child"][1 if kids[0].gender == "f" else 0]
        age = kids[0].age
        if en:
            how = "newborn" if age == 0 else f"{age}-year-old"
            parts.append(f"{a_en(how)} {w}")
        else:
            how = "recién nacid" + ("a" if kids[0].gender == "f" else "o")
            tail = how if age == 0 else "de 1 año" if age == 1 else f"de {age} años"
            parts.append(f"{article_es(kids[0].gender, definite=False)} {w} {tail}")
    elif kids:
        n = len(kids)
        sexes = {k.gender for k in kids}
        if en:
            noun = "daughters" if sexes == {"f"} else "sons" if sexes == {"m"} else "children"
            parts.append(f"{NUMBERS_EN[n]} {noun}")
        else:
            noun = "hijas" if sexes == {"f"} else "hijos"
            parts.append(f"{NUMBERS_ES[n]} {noun}")
    grand = [m for m in others if m.kinship == "grandchild"]
    for m in grand:
        w = words["grandchild"][1 if m.gender == "f" else 0]
        parts.append(f"{'a' if en else article_es(m.gender, definite=False)} {w}")
    return parts


# Head of a family with relatives at home: family, standing, household and (<at>) district.
HOME_EN = [
    "{He|She} comes from the <surname> family, <standing>, and shares a home<at> with <list>.",
    "{His|Her} people, the <surname> family, are <standing>. At home<at> {he|she} has <list>.",
    "{He|She} was born into the <surname> family, <standing>, and lives<at> with <list>.",
    "{He|She} belongs to the <surname> family, <standing>, and keeps a household<at> with <list>.",
    "The <surname> family, <standing>, is {his|her} own, and {he|she} has <list> under {his|her} roof<at>.",
    "{He|She} is the head of the <surname> family, <standing>, and has <list> at home<at>.",
    "{He|She} is one of the <surname> family, <standing>. {He|She} lives<at> with <list>.",
    "{He|She} comes of the <surname> family, <standing>, and shares {his|her} table<at> with <list>.",
    "{He|She} leads the <surname> family, <standing>, and lives<at> with <list>.",
    "{He|She} lives<at> with <list>, as part of the <surname> family, <standing>.",
    "{He|She} shares a roof<at> with <list>: the <surname> family, <standing>.",
    "{He|She} keeps {his|her} home<at> with <list>. The <surname> family are <standing>.",
]
HOME_ES = [
    "Es de la familia <surname>, <standing>, y comparte casa<at> con <list>.",
    "Los <surname>, su familia, son <standing>. En su casa<at> tiene a <list>.",
    "Nació en la familia <surname>, <standing>, y vive<at> con <list>.",
    "Pertenece a la familia <surname>, <standing>, y mantiene casa<at> con <list>.",
    "La familia <surname>, <standing>, es la suya, y bajo su techo<at> tiene a <list>.",
    "Es cabeza de la familia <surname>, <standing>, y tiene a <list> en casa<at>.",
    "Es de los <surname>, <standing>. Vive<at> con <list>.",
    "Viene de la familia <surname>, <standing>, y comparte su mesa<at> con <list>.",
    "Encabeza a la familia <surname>, <standing>, y vive<at> con <list>.",
    "Vive<at> con <list>, dentro de la familia <surname>, <standing>.",
    "Comparte techo<at> con <list>: la familia <surname>, <standing>.",
    "Su hogar<at> lo comparte con <list>. Los <surname> son <standing>.",
]
# Somebody with no relatives at home: a note about it follows.
ALONE_EN = [
    "{He|She} comes from the <surname> family, <standing>.",
    "{His|Her} people, the <surname> family, are <standing>.",
    "{He|She} was born into the <surname> family, <standing>.",
    "{He|She} belongs to the <surname> family, <standing>.",
    "The <surname> family, <standing>, is {his|her} own.",
    "{He|She} is one of the <surname> family, <standing>.",
    "{He|She} comes of the <surname> family, <standing>.",
    "{He|She} carries the name of the <surname> family, <standing>.",
    "{His|Her} family name is <surname>, and they are <standing>.",
    "{He|She} is counted among the <surname> family, <standing>.",
]
ALONE_ES = [
    "Es de la familia <surname>, <standing>.",
    "Los <surname>, su familia, son <standing>.",
    "Nació en la familia <surname>, <standing>.",
    "Pertenece a la familia <surname>, <standing>.",
    "La familia <surname>, <standing>, es la suya.",
    "Es de los <surname>, <standing>.",
    "Viene de la familia <surname>, <standing>.",
    "Lleva el nombre de la familia <surname>, <standing>.",
    "Su apellido es <surname>, y los suyos son <standing>.",
    "Se cuenta entre los <surname>, <standing>.",
]
OPENINGS_EN = [
    "<name>, <age>, <pred>.",
    "<name>, <stage>, <pred>.",
    "<name> <pred>, and is <age> years old.",
    "At <age>, <name> <pred>.",
    "<name> <pred>. <He> is <stage>.",
    "<name>, aged <age>, <pred>.",
    "<name> is <stage>, and <pred>.",
    "<name> has seen <age> winters, and <pred>.",
    "Here lives <name>, <age>, who <pred>.",
    "<name> <pred>. <He> has lived <age> years.",
    "It is worth asking after <name>, <stage>, who <pred>.",
    "<name> (<age>) <pred>.",
    "Among those who matter here is <name>, <age>, who <pred>.",
]
OPENINGS_ES = [
    "<name>, de <age> años, <pred>.",
    "<name>, <stage>, <pred>.",
    "<name> tiene <age> años y <pred>.",
    "A los <age> años, <name> <pred>.",
    "<name> <pred>. Es <stage>.",
    "<name>, con <age> años, <pred>.",
    "<name> es <stage>, y <pred>.",
    "<name> ha visto pasar <age> inviernos y <pred>.",
    "Aquí vive <name>, de <age> años, que <pred>.",
    "<name> <pred>. Tiene <age> años.",
    "Conviene preguntar por <name>, <stage>, que <pred>.",
    "<name> (<age>) <pred>.",
    "Entre quienes cuentan aquí está <name>, de <age> años, que <pred>.",
]
TRAIT_EN = [
    "{He|She} is someone who <trait>.",
    "Those who meet {him|her} notice that {he|she} <trait>.",
    "{He|She} <trait>.",
    "The first thing you notice is that {he|she} <trait>.",
    "People say that {he|she} <trait>.",
    "It is hard to miss that {he|she} <trait>.",
    "{He|She} is the sort who <trait>.",
    "One learns quickly that {he|she} <trait>.",
    "Everyone who deals with {him|her} learns that {he|she} <trait>.",
    "There is one thing to know: {he|she} <trait>.",
    "It is said of {him|her} that {he|she} <trait>.",
    "{He|She} is, above all, someone who <trait>.",
    "Nobody doubts that {he|she} <trait>.",
]
TRAIT_ES = [
    "Es alguien que <trait>.",
    "Quien {lo|la} conoce nota que <trait>.",
    "<Trait>.",
    "Lo primero que se nota es que <trait>.",
    "Dicen que <trait>.",
    "Es difícil no darse cuenta de que <trait>.",
    "Es esa clase de persona que <trait>.",
    "Enseguida se aprende que <trait>.",
    "Quien trata con {él|ella} aprende pronto que <trait>.",
    "Hay algo que conviene saber: <trait>.",
    "De {él|ella} se dice que <trait>.",
    "Es, sobre todo, alguien que <trait>.",
    "Nadie duda de que <trait>.",
]
WANT_EN = [
    "{He|She} wants to <want>.",
    "What {he|she} wants most is to <want>.",
    "{He|She} hopes to <want>.",
    "{He|She} would give a great deal to <want>.",
    "{He|She} is determined to <want>.",
    "{He|She} longs to <want>.",
    "{He|She} dreams of the day {he|she} can <want>.",
    "{He|She} means to <want>.",
    "Sooner or later, {he|she} intends to <want>.",
    "{He|She} would like nothing better than to <want>.",
    "{He|She} lives in hope of being able to <want>.",
    "More than anything, {he|she} wants to <want>.",
    "{He|She} has made up {his|her} mind to <want>.",
    "{He|She} is looking for a way to <want>.",
]
WANT_ES = [
    "Quiere <want>.",
    "Lo que más desea es <want>.",
    "Aspira a <want>.",
    "Daría lo que fuera por <want>.",
    "Se ha propuesto <want>.",
    "Anhela <want>.",
    "Sueña con el día en que pueda <want>.",
    "Tiene la intención de <want>.",
    "Tarde o temprano pretende <want>.",
    "Nada le gustaría más que <want>.",
    "Vive con la esperanza de poder <want>.",
    "Más que nada, quiere <want>.",
    "Ha decidido <want>.",
    "Busca la manera de <want>.",
]


def _pred(person: Person, s: Settlement, language: Language, variant: int) -> str:
    """What the person is, as the rest of a sentence ("is the sheriff of Brenwick")."""
    en = language is Language.EN
    prof = person.profession.get(language)
    g = person.gender
    place = s.notable_places[person.place] if person.place is not None else None
    town = s.name
    if en:
        a_prof, the_prof = a_en(prof), f"the {prof}"
    else:
        a_prof, the_prof = f"{article_es(g, definite=False)} {prof}", f"{article_es(g)} {prof}"
    role = person.role

    def pick(options_en: list[str], options_es: list[str], slot: str = "") -> str:
        options = options_en if en else options_es
        return framed(options, variant, f"{settlement_key(s)}/people.pred.{role}.{slot}")

    if role == "ruler":
        return pick(
            [
                f"is {the_prof} of {town}",
                f"is the {prof} who rules {town}",
                f"governs {town} as {a_prof}",
                f"holds the rule of {town} as {a_prof}",
                f"stands at the head of {town} as {a_prof}",
                f"leads {town} as {a_prof}",
                f"is {the_prof} who answers for {town}",
            ],
            [
                f"es {the_prof} de {town}",
                f"es {the_prof} que gobierna {town}",
                f"gobierna {town} como {prof}",
                f"ejerce el gobierno de {town} como {prof}",
                f"está al frente de {town} como {prof}",
                f"dirige {town} como {prof}",
                f"es {the_prof} que responde de {town}",
            ],
        )
    if role == "councillor":
        return pick(
            [
                f"is one of those who govern {town}, as {a_prof}",
                f"sits among the rulers of {town} as {a_prof}",
                f"shares in the government of {town} as {a_prof}",
                f"has a say in how {town} is governed, as {a_prof}",
                f"has a seat among those who govern {town}, as {a_prof}",
                f"takes part in the government of {town} as {a_prof}",
                f"counts among the rulers of {town} as {a_prof}",
                f"helps to govern {town} as {a_prof}",
                f"is one of the voices that govern {town}, as {a_prof}",
                f"is among those who decide matters in {town}, as {a_prof}",
            ],
            [
                f"forma parte de quienes gobiernan {town} como {prof}",
                f"se sienta entre quienes gobiernan {town} como {prof}",
                f"comparte el gobierno de {town} como {prof}",
                f"tiene voz en el gobierno de {town} como {prof}",
                f"tiene un puesto entre quienes gobiernan {town} como {prof}",
                f"participa en el gobierno de {town} como {prof}",
                f"cuenta entre quienes gobiernan {town} como {prof}",
                f"ayuda a gobernar {town} como {prof}",
                f"es una de las voces que gobiernan {town} como {prof}",
                f"está entre quienes deciden en {town} como {prof}",
            ],
        )
    if role == "informal_leader":
        return pick(
            [
                f"holds no title in {town}, but as {a_prof} is the one people listen to",
                f"has no office in {town}, yet as {a_prof} is the one people turn to",
                f"holds no rank in {town}, but as {a_prof} is heeded all the same",
                f"wears no title in {town}, yet as {a_prof} speaks for many",
                f"has no official say in {town}, but as {a_prof} {{his|her}} word carries",
                (
                    f"holds no office in {town}, though as {a_prof} {{he|she}} is often asked"
                    " for advice"
                ),
            ],
            [
                f"no tiene cargo en {town}, pero, como {prof}, es a quien todos escuchan",
                f"no ocupa ningún cargo en {town}, pero, como {prof}, es a quien todos acuden",
                f"no tiene rango en {town}, pero, como {prof}, se le hace caso igualmente",
                f"no lleva título en {town}, pero, como {prof}, habla en nombre de muchos",
                f"no tiene mando oficial en {town}, pero, como {prof}, su palabra pesa",
                (
                    f"no ejerce cargo oficial en {town}, aunque, como {prof}, a menudo le piden"
                    " consejo"
                ),
            ],
        )
    if role == "law":
        return pick(
            [
                f"is {the_prof}, in charge of keeping order in {town}",
                f"keeps order in {town} as {a_prof}",
                f"enforces the peace of {town} as {a_prof}",
                f"watches over the order of {town} as {a_prof}",
                f"is {the_prof}, who sees that the rules of {town} are kept",
                f"answers for the order of {town} as {a_prof}",
                f"keeps the peace in {town} as {a_prof}",
            ],
            [
                f"es {the_prof}, a cargo del orden en {town}",
                f"mantiene el orden en {town} como {prof}",
                f"hace respetar la paz de {town} como {prof}",
                f"vela por el orden de {town} como {prof}",
                f"es {the_prof}, que vela por que se cumplan las normas de {town}",
                f"responde del orden de {town} como {prof}",
                f"guarda la paz en {town} como {prof}",
            ],
        )
    if role == "officer":
        return pick(
            [
                f"serves as {a_prof} and answers to those who command {town}",
                f"is {a_prof} in the service of those who command {town}",
                f"takes orders from those who command {town}, serving as {a_prof}",
                f"works as {a_prof} under those who command {town}",
                f"carries out the orders of those who command {town} as {a_prof}",
                f"is {a_prof} who answers to the rulers of {town}",
            ],
            [
                f"sirve como {prof} a las órdenes de quienes mandan en {town}",
                f"es {prof} al servicio de quienes mandan en {town}",
                f"recibe órdenes de quienes mandan en {town} y sirve como {prof}",
                f"trabaja como {prof} bajo quienes mandan en {town}",
                f"cumple las órdenes de quienes mandan en {town} como {prof}",
                f"es {prof} y responde ante quienes gobiernan {town}",
            ],
        )
    if place is None:
        return pick(
            [
                f"leads the worship of {town} as {a_prof}",
                f"is {a_prof} who leads the worship of {town}",
                f"guides the worship of {town} as {a_prof}",
                f"looks after the worship of {town} as {a_prof}",
                f"serves the faithful of {town} as {a_prof}",
                f"is {a_prof} in charge of the worship of {town}",
            ],
            [
                f"dirige el culto de {town} como {prof}",
                f"es {prof} y dirige el culto de {town}",
                f"guía el culto de {town} como {prof}",
                f"se ocupa del culto de {town} como {prof}",
                f"atiende a los fieles de {town} como {prof}",
                f"es {prof} a cargo del culto de {town}",
            ],
            "unplaced",
        )
    ref = place_ref(place, language)
    of_ref = place_ref(place, language, of=True)
    if place.kind in TENDED:
        if role == "worship":
            return pick(
                [
                    f"leads the worship at {ref}",
                    f"tends {ref} and leads the worship there",
                    f"leads the worship at {ref} as {a_prof}",
                    f"keeps {ref} and leads the prayers there",
                    f"serves at {ref}, where {{he|she}} leads the worship",
                    f"watches over {ref} and the worship held there",
                    f"has {ref} in {{his|her}} care, and leads the worship there",
                    f"looks after {ref} and leads those who worship there",
                ],
                [
                    f"dirige el culto {of_ref}",
                    f"cuida {ref}, donde dirige el culto",
                    f"dirige el culto {of_ref} como {prof}",
                    f"cuida {ref} y dirige allí las oraciones",
                    f"sirve en {ref}, donde dirige el culto",
                    f"vela por {ref} y por el culto que allí se celebra",
                    f"tiene {ref} a su cuidado y dirige allí el culto",
                    f"cuida de {ref} y dirige a quienes allí rinden culto",
                ],
                "tended-worship",
            )
        return pick(
            [
                f"tends {ref}",
                f"looks after {ref}",
                f"keeps {ref}",
                f"takes care of {ref}",
                f"watches over {ref}",
                f"has {ref} in {{his|her}} care",
                f"is the one who tends {ref}",
                f"attends to {ref}",
                f"sees to {ref}",
            ],
            [
                f"cuida {ref}",
                f"se ocupa {of_ref}",
                f"mantiene {ref}",
                f"tiene a su cargo {ref}",
                f"vela por {ref}",
                f"tiene {ref} a su cuidado",
                f"es quien cuida {ref}",
                f"atiende {ref}",
                f"se encarga {of_ref}",
            ],
            "tended",
        )
    if role == "worship":
        return pick(
            [
                f"leads the worship at {ref} as {a_prof}",
                f"is {the_prof} of {ref}, where {{he|she}} leads the worship",
                f"serves at {ref} as {a_prof} and leads the worship there",
                f"is {a_prof} at {ref}, and leads the worship there",
                f"presides over the worship at {ref} as {a_prof}",
                f"conducts the worship at {ref} as {a_prof}",
                f"has charge of the worship at {ref} as {a_prof}",
                f"is {a_prof} who looks after {ref} and its worship",
            ],
            [
                f"dirige el culto {of_ref} como {prof}",
                f"es {the_prof} {of_ref}, donde dirige el culto",
                f"sirve en {ref} como {prof} y dirige allí el culto",
                f"es {prof} {of_ref} y dirige allí el culto",
                f"preside el culto {of_ref} como {prof}",
                f"oficia el culto {of_ref} como {prof}",
                f"tiene a su cargo el culto {of_ref} como {prof}",
                f"es {prof} y cuida {ref} y su culto",
            ],
            "worship",
        )
    return pick(
        [
            f"is {the_prof} of {ref}",
            f"runs {ref} as {a_prof}",
            f"is in charge of {ref} as {a_prof}",
            f"works as {a_prof} at {ref}",
            f"keeps {ref} as {a_prof}",
            f"manages {ref} as {a_prof}",
            f"looks after {ref} as {a_prof}",
            f"is {a_prof} and runs {ref}",
            f"has charge of {ref} as {a_prof}",
            f"spends {{his|her}} days at {ref} as {a_prof}",
            f"answers for {ref} as {a_prof}",
        ],
        [
            f"es {the_prof} {of_ref}",
            f"lleva {ref} como {prof}",
            f"está al frente {of_ref} como {prof}",
            f"trabaja como {prof} en {ref}",
            f"mantiene {ref} como {prof}",
            f"administra {ref} como {prof}",
            f"se ocupa {of_ref} como {prof}",
            f"es {prof} y lleva {ref}",
            f"tiene a su cargo {ref} como {prof}",
            f"pasa sus días en {ref} como {prof}",
            f"responde {of_ref} como {prof}",
        ],
        "place",
    )


def _fill(template: str, slots: dict[str, str], gender: str) -> str:
    text = template
    for key, value in slots.items():
        text = text.replace(f"<{key}>", value)
    return agree(text, gender)


# The order of the sentences after the opening, so that neighbours differ in shape as well.
ORDERS = [
    ("trait", "want", "home"),
    ("home", "trait", "want"),
    ("trait", "home", "want"),
    ("want", "trait", "home"),
    ("want", "home", "trait"),
    ("home", "want", "trait"),
]


def _home(s: Settlement, person: Person, family: Family, language: Language, v: int) -> str:
    """Family, standing, household and district: what the person goes back to."""
    en = language is Language.EN
    g = person.gender
    if person.id != family.head:
        # the household and the district are told with the head, who is a key character too
        head = next(m for m in family.members if m.person == family.head)
        kinship = next(m.kinship for m in family.members if m.person == person.id)
        word = KINSHIP_WORD[language][kinship][1 if g == "f" else 0]
        text = (
            f"{{He|She}} is the {word} of {head.name}, who heads the {family.surname} family."
            if en
            else f"Es {article_es(g)} {word} de {head.name}, cabeza de la familia {family.surname}."
        )
        return agree(text, g)
    key = settlement_key(s)
    where = ""
    if person.district is not None and v % 2 == 0:
        where = (" in " if en else " en ") + district_ref(s, person.district, language)
    relatives = household(person, family, language)
    slots = {
        "surname": family.surname,
        "standing": (STANDING_EN if en else STANDING_ES)[family.standing],
        "at": where,
        "list": join_list(relatives, language),
    }
    if relatives:
        return _fill(framed(HOME_EN if en else HOME_ES, v, f"{key}/people.home"), slots, g)
    parts = [_fill(framed(ALONE_EN if en else ALONE_ES, v, f"{key}/people.alone"), slots, g)]
    if family.note:
        note = agree(family.note.get(language), g)
        subject = "She " if g == "f" else "He "
        parts.append(f"{subject}{note}." if en else f"{upper_first(note)}.")
    if where:
        parts.append(agree(f"{{His|Her}} home is{where}.", g) if en else f"Su casa está{where}.")
    return " ".join(parts)


def person_paragraph(s: Settlement, index: int, language: Language) -> str:
    """The paragraph of the ``index``-th person."""
    person = s.society.people[index]
    family = next(f for f in s.society.families if f.id == person.family)
    en = language is Language.EN
    g = person.gender
    v = index
    trait = agree(person.trait.get(language), g)
    slots = {
        "name": person.name,
        "age": str(person.age),
        "stage": stage_en(person.age, g) if en else stage_es(person.age, g),
        "He": "She" if g == "f" else "He",
        "trait": trait,
        "Trait": upper_first(trait),
        "want": agree(person.motivation.get(language), g),
    }
    # the variant of each sentence rotates with the position, shifted per sentence
    key = settlement_key(s)
    opening = framed(OPENINGS_EN if en else OPENINGS_ES, v, f"{key}/people.opening")
    # the role is phrased by counting those who share it, so councillors in a row differ
    same_role = sum(p.role == person.role for p in s.society.people[:index])
    pred = _pred(person, s, language, same_role)
    told = {
        "trait": _fill(
            framed(TRAIT_EN if en else TRAIT_ES, v + 1, f"{key}/people.trait"), slots, g
        ),
        "want": _fill(framed(WANT_EN if en else WANT_ES, v + 2, f"{key}/people.want"), slots, g),
        "home": _home(s, person, family, language, v),
    }
    first = _fill(opening.replace("<pred>", pred), slots, g)
    order = framed(ORDERS, v + v // 3, f"{key}/people.order")
    return " ".join([first, *(told[part] for part in order)])


def people_section(s: Settlement, language: Language) -> str:
    """Heading and one paragraph per key character; empty when there are none."""
    if not s.society.people:
        return ""
    paragraphs = "\n\n".join(person_paragraph(s, i, language) for i in range(len(s.society.people)))
    return f"{HEADING[language]}:\n{paragraphs}"


def secrets_section(s: Settlement, language: Language) -> str:
    """The secrets of the key characters, for the game master (never part of the lore).

    Each line names the person as in the lore, so the two can be read together.
    """
    if not s.society.people:
        return ""
    lines = []
    for p in s.society.people:
        secret = p.secret.get(language)
        lines.append(f"- {p.name} ({p.profession.get(language)}): {upper_first(secret)}.")
    return f"{SECRETS_HEADING[language]}:\n" + "\n".join(lines)


FULL_HEADING = {Language.EN: ("PEOPLE", "FAMILIES"), Language.ES: ("GENTE", "FAMILIAS")}
STANDING_NAME = {
    Language.EN: {"noble": "noble", "merchant": "merchant", "craft": "craft", "common": "common", "poor": "poor"},
    Language.ES: {"noble": "noble", "merchant": "mercantil", "craft": "artesana", "common": "corriente", "poor": "pobre"},
}  # fmt: skip
ROLE_NAME = {
    Language.EN: {
        "ruler": "rules", "councillor": "sits on the council", "informal_leader": "informal leader",
        "law": "keeps order", "officer": "officer under the command", "worship": "leads worship",
        "keeper": "runs a place",
    },
    Language.ES: {
        "ruler": "gobierna", "councillor": "forma parte del consejo", "informal_leader": "líder informal",
        "law": "mantiene el orden", "officer": "oficial a las órdenes del mando", "worship": "dirige el culto",
        "keeper": "lleva un lugar",
    },
}  # fmt: skip


def people_report_sections(
    s: Settlement, language: Language, *, players: bool = False
) -> list[Section]:
    """The people and the families for the full report (no secrets): two sections of lists."""
    if not s.society.people:
        return []
    en = language is Language.EN
    people_title, families_title = FULL_HEADING[language]
    people = []
    for p in s.society.people:
        sex = (
            ("woman" if p.gender == "f" else "man")
            if en
            else ("mujer" if p.gender == "f" else "hombre")
        )
        age = f"{p.age} " + ("years" if en else "años")
        details = []
        extras = []
        if p.place is not None:
            extras.append(place_ref(s.notable_places[p.place], language, start=True))
        if p.district is not None:
            extras.append(district_name(s.districts[p.district], language))
        if extras:
            details.append("; ".join(extras))
        details.append(
            f"{p.trait.get(language)}; "
            + (
                f"wants to {p.motivation.get(language)}"
                if en
                else f"quiere {p.motivation.get(language)}"
            )
        )
        details += glance_lines(p.glance, language, players=players)
        people.append(
            Item(
                f"{p.name}, {p.profession.get(language)} ({sex}, {age}): {ROLE_NAME[language][p.role]}",
                tuple(details),
            )
        )
    families = []
    word = KINSHIP_WORD[language]
    for f in s.society.families:
        standing = STANDING_NAME[language][f.standing]
        where = (
            f" - {district_name(s.districts[f.district], language)}"
            if f.district is not None
            else ""
        )
        # who is a key character has the look, voice and habit under PEOPLE already
        members = tuple(
            Item(
                f"{m.name}, {m.age}: {word[m.kinship][1 if m.gender == 'f' else 0]}",
                () if m.person else glance_line(m.glance, language, players=players),
            )
            for m in f.members
        )
        note = (f.note.get(language),) if f.note else ()
        families.append(Item(f"{f.surname} ({standing}){where}", members=members, after=note))
    return [
        Section(people_title, (Items(tuple(people)),)),
        Section(families_title, (Items(tuple(families), detail_indent=8),)),
    ]
