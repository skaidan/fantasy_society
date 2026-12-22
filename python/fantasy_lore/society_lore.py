"""The PEOPLE / GENTE section: one short paragraph per key character, in both languages.

The text is written from the stored data and draws no dice. The variant of each sentence is
chosen by counting (the position of the person and of their role), so neighbours do not read
alike. Secrets are never told here: ``secrets_section`` renders them apart, for the game master.
Templates use ``<name>``-style slots and ``{masculine|feminine}`` marks for what depends on the
gender of the person (English pronouns, Spanish articles and clitics).
"""

from .content import added, framed, settlement_key
from .district_lore import ROLLED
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
    added(
        9,
        "{He|She} belongs to the <surname> family, <standing>, and keeps a household<at> with <list>.",
    ),
    added(
        9,
        "The <surname> family, <standing>, is {his|her} own, and {he|she} has <list> under {his|her} roof<at>.",
    ),
    added(
        9, "{He|She} is the head of the <surname> family, <standing>, and has <list> at home<at>."
    ),
    added(
        9, "{He|She} is one of the <surname> family, <standing>. {He|She} lives<at> with <list>."
    ),
    added(
        9,
        "{He|She} comes of the <surname> family, <standing>, and shares {his|her} table<at> with <list>.",
    ),
    added(9, "{He|She} leads the <surname> family, <standing>, and lives<at> with <list>."),
    added(9, "{He|She} lives<at> with <list>, as part of the <surname> family, <standing>."),
    added(9, "{He|She} shares a roof<at> with <list>: the <surname> family, <standing>."),
    added(9, "{He|She} keeps {his|her} home<at> with <list>. The <surname> family are <standing>."),
]
HOME_ES = [
    "Es de la familia <surname>, <standing>, y comparte casa<at> con <list>.",
    "Los <surname>, su familia, son <standing>. En su casa<at> tiene a <list>.",
    "Nació en la familia <surname>, <standing>, y vive<at> con <list>.",
    added(9, "Pertenece a la familia <surname>, <standing>, y mantiene casa<at> con <list>."),
    added(9, "La familia <surname>, <standing>, es la suya, y bajo su techo<at> tiene a <list>."),
    added(9, "Es cabeza de la familia <surname>, <standing>, y tiene a <list> en casa<at>."),
    added(9, "Es de los <surname>, <standing>. Vive<at> con <list>."),
    added(9, "Viene de la familia <surname>, <standing>, y comparte su mesa<at> con <list>."),
    added(9, "Encabeza a la familia <surname>, <standing>, y vive<at> con <list>."),
    added(9, "Vive<at> con <list>, dentro de la familia <surname>, <standing>."),
    added(9, "Comparte techo<at> con <list>: la familia <surname>, <standing>."),
    added(9, "Su hogar<at> lo comparte con <list>. Los <surname> son <standing>."),
]
# Somebody with no relatives at home: a note about it follows.
ALONE_EN = [
    "{He|She} comes from the <surname> family, <standing>.",
    "{His|Her} people, the <surname> family, are <standing>.",
    "{He|She} was born into the <surname> family, <standing>.",
    added(9, "{He|She} belongs to the <surname> family, <standing>."),
    added(9, "The <surname> family, <standing>, is {his|her} own."),
    added(9, "{He|She} is one of the <surname> family, <standing>."),
    added(9, "{He|She} comes of the <surname> family, <standing>."),
    added(9, "{He|She} carries the name of the <surname> family, <standing>."),
    added(9, "{His|Her} family name is <surname>, and they are <standing>."),
    added(9, "{He|She} is counted among the <surname> family, <standing>."),
]
ALONE_ES = [
    "Es de la familia <surname>, <standing>.",
    "Los <surname>, su familia, son <standing>.",
    "Nació en la familia <surname>, <standing>.",
    added(9, "Pertenece a la familia <surname>, <standing>."),
    added(9, "La familia <surname>, <standing>, es la suya."),
    added(9, "Es de los <surname>, <standing>."),
    added(9, "Viene de la familia <surname>, <standing>."),
    added(9, "Lleva el nombre de la familia <surname>, <standing>."),
    added(9, "Su apellido es <surname>, y los suyos son <standing>."),
    added(9, "Se cuenta entre los <surname>, <standing>."),
]
OPENINGS_EN = [
    "<name>, <age>, <pred>.",
    "<name>, <stage>, <pred>.",
    "<name> <pred>, and is <age> years old.",
    "At <age>, <name> <pred>.",
    "<name> <pred>. <He> is <stage>.",
    added(9, "<name>, aged <age>, <pred>."),
    added(9, "<name> is <stage>, and <pred>."),
    added(9, "<name> has seen <age> winters, and <pred>."),
    added(9, "Here lives <name>, <age>, who <pred>."),
    added(9, "<name> <pred>. <He> has lived <age> years."),
    added(9, "It is worth asking after <name>, <stage>, who <pred>."),
    added(9, "<name> (<age>) <pred>."),
    added(9, "Among those who matter here is <name>, <age>, who <pred>."),
]
OPENINGS_ES = [
    "<name>, de <age> años, <pred>.",
    "<name>, <stage>, <pred>.",
    "<name> tiene <age> años y <pred>.",
    "A los <age> años, <name> <pred>.",
    "<name> <pred>. Es <stage>.",
    added(9, "<name>, con <age> años, <pred>."),
    added(9, "<name> es <stage>, y <pred>."),
    added(9, "<name> ha visto pasar <age> inviernos y <pred>."),
    added(9, "Aquí vive <name>, de <age> años, que <pred>."),
    added(9, "<name> <pred>. Tiene <age> años."),
    added(9, "Conviene preguntar por <name>, <stage>, que <pred>."),
    added(9, "<name> (<age>) <pred>."),
    added(9, "Entre quienes cuentan aquí está <name>, de <age> años, que <pred>."),
]
TRAIT_EN = [
    "{He|She} is someone who <trait>.",
    "Those who meet {him|her} notice that {he|she} <trait>.",
    "{He|She} <trait>.",
    "The first thing you notice is that {he|she} <trait>.",
    added(9, "People say that {he|she} <trait>."),
    added(9, "It is hard to miss that {he|she} <trait>."),
    added(9, "{He|She} is the sort who <trait>."),
    added(9, "One learns quickly that {he|she} <trait>."),
    added(9, "Everyone who deals with {him|her} learns that {he|she} <trait>."),
    added(9, "There is one thing to know: {he|she} <trait>."),
    added(9, "It is said of {him|her} that {he|she} <trait>."),
    added(9, "{He|She} is, above all, someone who <trait>."),
    added(9, "Nobody doubts that {he|she} <trait>."),
]
TRAIT_ES = [
    "Es alguien que <trait>.",
    "Quien {lo|la} conoce nota que <trait>.",
    "<Trait>.",
    "Lo primero que se nota es que <trait>.",
    added(9, "Dicen que <trait>."),
    added(9, "Es difícil no darse cuenta de que <trait>."),
    added(9, "Es esa clase de persona que <trait>."),
    added(9, "Enseguida se aprende que <trait>."),
    added(9, "Quien trata con {él|ella} aprende pronto que <trait>."),
    added(9, "Hay algo que conviene saber: <trait>."),
    added(9, "De {él|ella} se dice que <trait>."),
    added(9, "Es, sobre todo, alguien que <trait>."),
    added(9, "Nadie duda de que <trait>."),
]
WANT_EN = [
    "{He|She} wants to <want>.",
    "What {he|she} wants most is to <want>.",
    "{He|She} hopes to <want>.",
    "{He|She} would give a great deal to <want>.",
    "{He|She} is determined to <want>.",
    added(9, "{He|She} longs to <want>."),
    added(9, "{He|She} dreams of the day {he|she} can <want>."),
    added(9, "{He|She} means to <want>."),
    added(9, "Sooner or later, {he|she} intends to <want>."),
    added(9, "{He|She} would like nothing better than to <want>."),
    added(9, "{He|She} lives in hope of being able to <want>."),
    added(9, "More than anything, {he|she} wants to <want>."),
    added(9, "{He|She} has made up {his|her} mind to <want>."),
    added(9, "{He|She} is looking for a way to <want>."),
]
WANT_ES = [
    "Quiere <want>.",
    "Lo que más desea es <want>.",
    "Aspira a <want>.",
    "Daría lo que fuera por <want>.",
    "Se ha propuesto <want>.",
    added(9, "Anhela <want>."),
    added(9, "Sueña con el día en que pueda <want>."),
    added(9, "Tiene la intención de <want>."),
    added(9, "Tarde o temprano pretende <want>."),
    added(9, "Nada le gustaría más que <want>."),
    added(9, "Vive con la esperanza de poder <want>."),
    added(9, "Más que nada, quiere <want>."),
    added(9, "Ha decidido <want>."),
    added(9, "Busca la manera de <want>."),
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
                added(9, f"governs {town} as {a_prof}"),
                added(9, f"holds the rule of {town} as {a_prof}"),
                added(9, f"stands at the head of {town} as {a_prof}"),
                added(9, f"leads {town} as {a_prof}"),
                added(9, f"is {the_prof} who answers for {town}"),
            ],
            [
                f"es {the_prof} de {town}",
                f"es {the_prof} que gobierna {town}",
                added(9, f"gobierna {town} como {prof}"),
                added(9, f"ejerce el gobierno de {town} como {prof}"),
                added(9, f"está al frente de {town} como {prof}"),
                added(9, f"dirige {town} como {prof}"),
                added(9, f"es {the_prof} que responde de {town}"),
            ],
        )
    if role == "councillor":
        return pick(
            [
                f"is one of those who govern {town}, as {a_prof}",
                f"sits among the rulers of {town} as {a_prof}",
                f"shares in the government of {town} as {a_prof}",
                f"has a say in how {town} is governed, as {a_prof}",
                added(9, f"has a seat among those who govern {town}, as {a_prof}"),
                added(9, f"takes part in the government of {town} as {a_prof}"),
                added(9, f"counts among the rulers of {town} as {a_prof}"),
                added(9, f"helps to govern {town} as {a_prof}"),
                added(9, f"is one of the voices that govern {town}, as {a_prof}"),
                added(9, f"is among those who decide matters in {town}, as {a_prof}"),
            ],
            [
                f"forma parte de quienes gobiernan {town} como {prof}",
                f"se sienta entre quienes gobiernan {town} como {prof}",
                f"comparte el gobierno de {town} como {prof}",
                f"tiene voz en el gobierno de {town} como {prof}",
                added(9, f"tiene un puesto entre quienes gobiernan {town} como {prof}"),
                added(9, f"participa en el gobierno de {town} como {prof}"),
                added(9, f"cuenta entre quienes gobiernan {town} como {prof}"),
                added(9, f"ayuda a gobernar {town} como {prof}"),
                added(9, f"es una de las voces que gobiernan {town} como {prof}"),
                added(9, f"está entre quienes deciden en {town} como {prof}"),
            ],
        )
    if role == "informal_leader":
        return pick(
            [
                f"holds no title in {town}, but as {a_prof} is the one people listen to",
                added(9, f"has no office in {town}, yet as {a_prof} is the one people turn to"),
                added(9, f"holds no rank in {town}, but as {a_prof} is heeded all the same"),
                added(9, f"wears no title in {town}, yet as {a_prof} speaks for many"),
                added(
                    9, f"has no official say in {town}, but as {a_prof} {{his|her}} word carries"
                ),
                added(
                    9,
                    f"holds no office in {town}, though as {a_prof} {{he|she}} is often asked"
                    " for advice",
                ),
            ],
            [
                f"no tiene cargo en {town}, pero, como {prof}, es a quien todos escuchan",
                added(
                    9,
                    f"no ocupa ningún cargo en {town}, pero, como {prof}, es a quien todos acuden",
                ),
                added(
                    9, f"no tiene rango en {town}, pero, como {prof}, se le hace caso igualmente"
                ),
                added(
                    9, f"no lleva título en {town}, pero, como {prof}, habla en nombre de muchos"
                ),
                added(9, f"no tiene mando oficial en {town}, pero, como {prof}, su palabra pesa"),
                added(
                    9,
                    f"no ejerce cargo oficial en {town}, aunque, como {prof}, a menudo le piden"
                    " consejo",
                ),
            ],
        )
    if role == "law":
        return pick(
            [
                f"is {the_prof}, in charge of keeping order in {town}",
                f"keeps order in {town} as {a_prof}",
                added(9, f"enforces the peace of {town} as {a_prof}"),
                added(9, f"watches over the order of {town} as {a_prof}"),
                added(9, f"is {the_prof}, who sees that the rules of {town} are kept"),
                added(9, f"answers for the order of {town} as {a_prof}"),
                added(9, f"keeps the peace in {town} as {a_prof}"),
            ],
            [
                f"es {the_prof}, a cargo del orden en {town}",
                f"mantiene el orden en {town} como {prof}",
                added(9, f"hace respetar la paz de {town} como {prof}"),
                added(9, f"vela por el orden de {town} como {prof}"),
                added(9, f"es {the_prof}, que vela por que se cumplan las normas de {town}"),
                added(9, f"responde del orden de {town} como {prof}"),
                added(9, f"guarda la paz en {town} como {prof}"),
            ],
        )
    if role == "officer":
        return pick(
            [
                f"serves as {a_prof} and answers to those who command {town}",
                added(9, f"is {a_prof} in the service of those who command {town}"),
                added(9, f"takes orders from those who command {town}, serving as {a_prof}"),
                added(9, f"works as {a_prof} under those who command {town}"),
                added(9, f"carries out the orders of those who command {town} as {a_prof}"),
                added(9, f"is {a_prof} who answers to the rulers of {town}"),
            ],
            [
                f"sirve como {prof} a las órdenes de quienes mandan en {town}",
                added(9, f"es {prof} al servicio de quienes mandan en {town}"),
                added(9, f"recibe órdenes de quienes mandan en {town} y sirve como {prof}"),
                added(9, f"trabaja como {prof} bajo quienes mandan en {town}"),
                added(9, f"cumple las órdenes de quienes mandan en {town} como {prof}"),
                added(9, f"es {prof} y responde ante quienes gobiernan {town}"),
            ],
        )
    if place is None:
        return pick(
            [
                f"leads the worship of {town} as {a_prof}",
                added(9, f"is {a_prof} who leads the worship of {town}"),
                added(9, f"guides the worship of {town} as {a_prof}"),
                added(9, f"looks after the worship of {town} as {a_prof}"),
                added(9, f"serves the faithful of {town} as {a_prof}"),
                added(9, f"is {a_prof} in charge of the worship of {town}"),
            ],
            [
                f"dirige el culto de {town} como {prof}",
                added(9, f"es {prof} y dirige el culto de {town}"),
                added(9, f"guía el culto de {town} como {prof}"),
                added(9, f"se ocupa del culto de {town} como {prof}"),
                added(9, f"atiende a los fieles de {town} como {prof}"),
                added(9, f"es {prof} a cargo del culto de {town}"),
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
                    added(9, f"leads the worship at {ref} as {a_prof}"),
                    added(9, f"keeps {ref} and leads the prayers there"),
                    added(9, f"serves at {ref}, where {{he|she}} leads the worship"),
                    added(9, f"watches over {ref} and the worship held there"),
                    added(9, f"has {ref} in {{his|her}} care, and leads the worship there"),
                    added(9, f"looks after {ref} and leads those who worship there"),
                ],
                [
                    f"dirige el culto {of_ref}",
                    f"cuida {ref}, donde dirige el culto",
                    added(9, f"dirige el culto {of_ref} como {prof}"),
                    added(9, f"cuida {ref} y dirige allí las oraciones"),
                    added(9, f"sirve en {ref}, donde dirige el culto"),
                    added(9, f"vela por {ref} y por el culto que allí se celebra"),
                    added(9, f"tiene {ref} a su cuidado y dirige allí el culto"),
                    added(9, f"cuida de {ref} y dirige a quienes allí rinden culto"),
                ],
                "tended-worship",
            )
        return pick(
            [
                f"tends {ref}",
                f"looks after {ref}",
                added(9, f"keeps {ref}"),
                added(9, f"takes care of {ref}"),
                added(9, f"watches over {ref}"),
                added(9, f"has {ref} in {{his|her}} care"),
                added(9, f"is the one who tends {ref}"),
                added(9, f"attends to {ref}"),
                added(9, f"sees to {ref}"),
            ],
            [
                f"cuida {ref}",
                f"se ocupa {of_ref}",
                added(9, f"mantiene {ref}"),
                added(9, f"tiene a su cargo {ref}"),
                added(9, f"vela por {ref}"),
                added(9, f"tiene {ref} a su cuidado"),
                added(9, f"es quien cuida {ref}"),
                added(9, f"atiende {ref}"),
                added(9, f"se encarga {of_ref}"),
            ],
            "tended",
        )
    if role == "worship":
        return pick(
            [
                f"leads the worship at {ref} as {a_prof}",
                f"is {the_prof} of {ref}, where {{he|she}} leads the worship",
                added(9, f"serves at {ref} as {a_prof} and leads the worship there"),
                added(9, f"is {a_prof} at {ref}, and leads the worship there"),
                added(9, f"presides over the worship at {ref} as {a_prof}"),
                added(9, f"conducts the worship at {ref} as {a_prof}"),
                added(9, f"has charge of the worship at {ref} as {a_prof}"),
                added(9, f"is {a_prof} who looks after {ref} and its worship"),
            ],
            [
                f"dirige el culto {of_ref} como {prof}",
                f"es {the_prof} {of_ref}, donde dirige el culto",
                added(9, f"sirve en {ref} como {prof} y dirige allí el culto"),
                added(9, f"es {prof} {of_ref} y dirige allí el culto"),
                added(9, f"preside el culto {of_ref} como {prof}"),
                added(9, f"oficia el culto {of_ref} como {prof}"),
                added(9, f"tiene a su cargo el culto {of_ref} como {prof}"),
                added(9, f"es {prof} y cuida {ref} y su culto"),
            ],
            "worship",
        )
    return pick(
        [
            f"is {the_prof} of {ref}",
            f"runs {ref} as {a_prof}",
            f"is in charge of {ref} as {a_prof}",
            added(9, f"works as {a_prof} at {ref}"),
            added(9, f"keeps {ref} as {a_prof}"),
            added(9, f"manages {ref} as {a_prof}"),
            added(9, f"looks after {ref} as {a_prof}"),
            added(9, f"is {a_prof} and runs {ref}"),
            added(9, f"has charge of {ref} as {a_prof}"),
            added(9, f"spends {{his|her}} days at {ref} as {a_prof}"),
            added(9, f"answers for {ref} as {a_prof}"),
        ],
        [
            f"es {the_prof} {of_ref}",
            f"lleva {ref} como {prof}",
            f"está al frente {of_ref} como {prof}",
            added(9, f"trabaja como {prof} en {ref}"),
            added(9, f"mantiene {ref} como {prof}"),
            added(9, f"administra {ref} como {prof}"),
            added(9, f"se ocupa {of_ref} como {prof}"),
            added(9, f"es {prof} y lleva {ref}"),
            added(9, f"tiene a su cargo {ref} como {prof}"),
            added(9, f"pasa sus días en {ref} como {prof}"),
            added(9, f"responde {of_ref} como {prof}"),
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
    added(9, ("want", "trait", "home")),
    added(9, ("want", "home", "trait")),
    added(9, ("home", "want", "trait")),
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


def people_report_sections(s: Settlement, language: Language) -> list[Section]:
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
        details = [
            f"{m.name}, {m.age}: {word[m.kinship][1 if m.gender == 'f' else 0]}" for m in f.members
        ]
        if f.note:
            details.append(f.note.get(language))
        families.append(Item(f"{f.surname} ({standing}){where}", tuple(details)))
    return [
        Section(people_title, (Items(tuple(people)),)),
        Section(families_title, (Items(tuple(families), detail_indent=8),)),
    ]
