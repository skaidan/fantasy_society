"""The PEOPLE / GENTE section: one short paragraph per key character, in both languages.

The text is written from the stored data and draws no dice. The variant of each sentence is
chosen by counting (the position of the person and of their role), so neighbours do not read
alike. Secrets are never told here: ``secrets_section`` renders them apart, for the game master.
Templates use ``<name>``-style slots and ``{masculine|feminine}`` marks for what depends on the
gender of the person (English pronouns, Spanish articles and clitics).
"""

from .district_lore import ROLLED
from .i18n import Language, district_name, join_en, join_es
from .models import Family, FamilyMember, NotablePlace, Person, Settlement
from .places import PREFIXES, _articles_es
from .society import agree

HEADING = {Language.EN: "PEOPLE", Language.ES: "GENTE"}
SECRETS_HEADING = {Language.EN: "SECRETS", Language.ES: "SECRETOS"}

NUMBERS_EN = ["no", "one", "two", "three", "four", "five", "six"]
NUMBERS_ES = ["ningún", "un", "dos", "tres", "cuatro", "cinco", "seis"]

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


def _a_en(text: str) -> str:
    vowel = text[:1].lower() in "aeiou" or text.startswith(("8", "11-", "18-"))
    return ("an " if vowel else "a ") + text


def _art_es(gender: str, definite: bool = True) -> str:
    return ("la" if gender == "f" else "el") if definite else ("una" if gender == "f" else "un")


TENDED = {"Shrine", "Shrines", "Altar", "Altars", "Sacred Grove", "Sacred Site", "Sacred Sites"}


def place_ref(
    place: NotablePlace, language: Language, *, start: bool = False, of: bool = False
) -> str:
    """The name of a place inside a sentence: temples and shrines take their article, the
    others are titles ("The Drunken Stag", "El Caldero Azul") and stay as they are.

    With ``of`` the Spanish form follows "de": "del Altar de la Puerta Suave", but "de El
    Caldero Azul" (a title is never contracted). English ignores it ("of the Altar", "of The").
    """
    name = place.name.get(language)
    es = language is Language.ES
    if place.kind in PREFIXES:
        articles = _articles_es(name)
        article = "the" if not es else articles["del" if of else "el"]
        name = f"{article} {name}"
    elif of:
        name = f"de {name}" if es else name
    return name[:1].upper() + name[1:] if start else name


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


def _list(items: list[str], language: Language) -> str:
    return join_en(items) if language is Language.EN else join_es(items)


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
            parts.append(f"{_a_en(how)} {w}")
        else:
            how = "recién nacid" + ("a" if kids[0].gender == "f" else "o")
            tail = how if age == 0 else "de 1 año" if age == 1 else f"de {age} años"
            parts.append(f"{_art_es(kids[0].gender, False)} {w} {tail}")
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
        parts.append(f"{'a' if en else _art_es(m.gender, False)} {w}")
    return parts


# Head of a family with relatives at home: family, standing, household and (<at>) district.
HOME_EN = [
    "{He|She} comes from the <surname> family, <standing>, and shares a home<at> with <list>.",
    "{His|Her} people, the <surname> family, are <standing>. At home<at> {he|she} has <list>.",
    "{He|She} was born into the <surname> family, <standing>, and lives<at> with <list>.",
]
HOME_ES = [
    "Es de la familia <surname>, <standing>, y comparte casa<at> con <list>.",
    "Los <surname>, su familia, son <standing>. En su casa<at> tiene a <list>.",
    "Nació en la familia <surname>, <standing>, y vive<at> con <list>.",
]
# Somebody with no relatives at home: a note about it follows.
ALONE_EN = [
    "{He|She} comes from the <surname> family, <standing>.",
    "{His|Her} people, the <surname> family, are <standing>.",
    "{He|She} was born into the <surname> family, <standing>.",
]
ALONE_ES = [
    "Es de la familia <surname>, <standing>.",
    "Los <surname>, su familia, son <standing>.",
    "Nació en la familia <surname>, <standing>.",
]
OPENINGS_EN = [
    "<name>, <age>, <pred>.",
    "<name>, <stage>, <pred>.",
    "<name> <pred>, and is <age> years old.",
    "At <age>, <name> <pred>.",
    "<name> <pred>. <He> is <stage>.",
]
OPENINGS_ES = [
    "<name>, de <age> años, <pred>.",
    "<name>, <stage>, <pred>.",
    "<name> tiene <age> años y <pred>.",
    "A los <age> años, <name> <pred>.",
    "<name> <pred>. Es <stage>.",
]
TRAIT_EN = [
    "{He|She} is someone who <trait>.",
    "Those who meet {him|her} notice that {he|she} <trait>.",
    "{He|She} <trait>.",
    "The first thing you notice is that {he|she} <trait>.",
]
TRAIT_ES = [
    "Es alguien que <trait>.",
    "Quien {lo|la} conoce nota que <trait>.",
    "<Trait>.",
    "Lo primero que se nota es que <trait>.",
]
WANT_EN = [
    "{He|She} wants to <want>.",
    "What {he|she} wants most is to <want>.",
    "{He|She} hopes to <want>.",
    "{He|She} would give a great deal to <want>.",
    "{He|She} is determined to <want>.",
]
WANT_ES = [
    "Quiere <want>.",
    "Lo que más desea es <want>.",
    "Aspira a <want>.",
    "Daría lo que fuera por <want>.",
    "Se ha propuesto <want>.",
]


def _pred(person: Person, s: Settlement, language: Language, variant: int) -> str:
    """What the person is, as the rest of a sentence ("is the sheriff of Brenwick")."""
    en = language is Language.EN
    prof = person.profession.get(language)
    g = person.gender
    place = s.notable_places[person.place] if person.place is not None else None
    town = s.name
    if en:
        a_prof, the_prof = _a_en(prof), f"the {prof}"
    else:
        a_prof, the_prof = f"{_art_es(g, False)} {prof}", f"{_art_es(g)} {prof}"
    role = person.role

    def pick(options_en: list[str], options_es: list[str]) -> str:
        options = options_en if en else options_es
        return options[variant % len(options)]

    if role == "ruler":
        return pick(
            [f"is {the_prof} of {town}", f"is the {prof} who rules {town}"],
            [f"es {the_prof} de {town}", f"es {the_prof} que gobierna {town}"],
        )
    if role == "councillor":
        return pick(
            [
                f"is one of those who govern {town}, as {a_prof}",
                f"sits among the rulers of {town} as {a_prof}",
                f"shares in the government of {town} as {a_prof}",
                f"has a say in how {town} is governed, as {a_prof}",
            ],
            [
                f"forma parte de quienes gobiernan {town} como {prof}",
                f"se sienta entre quienes gobiernan {town} como {prof}",
                f"comparte el gobierno de {town} como {prof}",
                f"tiene voz en el gobierno de {town} como {prof}",
            ],
        )
    if role == "informal_leader":
        return pick(
            [f"holds no title in {town}, but as {a_prof} is the one people listen to"],
            [f"no tiene cargo en {town}, pero, como {prof}, es a quien todos escuchan"],
        )
    if role == "law":
        return pick(
            [
                f"is {the_prof}, in charge of keeping order in {town}",
                f"keeps order in {town} as {a_prof}",
            ],
            [
                f"es {the_prof}, a cargo del orden en {town}",
                f"mantiene el orden en {town} como {prof}",
            ],
        )
    if role == "officer":
        return pick(
            [f"serves as {a_prof} and answers to those who command {town}"],
            [f"sirve como {prof} a las órdenes de quienes mandan en {town}"],
        )
    if place is None:
        return pick(
            [f"leads the worship of {town} as {a_prof}"], [f"dirige el culto de {town} como {prof}"]
        )
    ref = place_ref(place, language)
    of_ref = place_ref(place, language, of=True)
    if place.kind in TENDED:
        if role == "worship":
            return pick(
                [f"leads the worship at {ref}", f"tends {ref} and leads the worship there"],
                [f"dirige el culto {of_ref}", f"cuida {ref}, donde dirige el culto"],
            )
        return pick([f"tends {ref}", f"looks after {ref}"], [f"cuida {ref}", f"se ocupa {of_ref}"])
    if role == "worship":
        return pick(
            [
                f"leads the worship at {ref} as {a_prof}",
                f"is {the_prof} of {ref}, where {{he|she}} leads the worship",
            ],
            [
                f"dirige el culto {of_ref} como {prof}",
                f"es {the_prof} {of_ref}, donde dirige el culto",
            ],
        )
    return pick(
        [
            f"is {the_prof} of {ref}",
            f"runs {ref} as {a_prof}",
            f"is in charge of {ref} as {a_prof}",
        ],
        [
            f"es {the_prof} {of_ref}",
            f"lleva {ref} como {prof}",
            f"está al frente {of_ref} como {prof}",
        ],
    )


def _fill(template: str, slots: dict[str, str], gender: str) -> str:
    text = template
    for key, value in slots.items():
        text = text.replace(f"<{key}>", value)
    return agree(text, gender)


# The order of the sentences after the opening, so that neighbours differ in shape as well.
ORDERS = [("trait", "want", "home"), ("home", "trait", "want"), ("trait", "home", "want")]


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
            else f"Es {_art_es(g)} {word} de {head.name}, cabeza de la familia {family.surname}."
        )
        return agree(text, g)
    where = ""
    if person.district is not None and v % 2 == 0:
        where = (" in " if en else " en ") + district_ref(s, person.district, language)
    relatives = household(person, family, language)
    slots = {
        "surname": family.surname,
        "standing": (STANDING_EN if en else STANDING_ES)[family.standing],
        "at": where,
        "list": _list(relatives, language),
    }
    if relatives:
        return _fill((HOME_EN if en else HOME_ES)[v % 3], slots, g)
    parts = [_fill((ALONE_EN if en else ALONE_ES)[v % 3], slots, g)]
    if family.note:
        note = agree(family.note.get(language), g)
        subject = "She " if g == "f" else "He "
        parts.append(f"{subject}{note}." if en else f"{note[:1].upper()}{note[1:]}.")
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
        "Trait": trait[:1].upper() + trait[1:],
        "want": agree(person.motivation.get(language), g),
    }
    # the variant of each sentence rotates with the position, shifted per sentence
    opening = (OPENINGS_EN if en else OPENINGS_ES)[v % 5]
    # the role is phrased by counting those who share it, so councillors in a row differ
    same_role = sum(p.role == person.role for p in s.society.people[:index])
    pred = _pred(person, s, language, same_role)
    told = {
        "trait": _fill((TRAIT_EN if en else TRAIT_ES)[(v + 1) % 4], slots, g),
        "want": _fill((WANT_EN if en else WANT_ES)[(v + 2) % 5], slots, g),
        "home": _home(s, person, family, language, v),
    }
    first = _fill(opening.replace("<pred>", pred), slots, g)
    return " ".join([first, *(told[part] for part in ORDERS[(v + v // 3) % 3])])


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
        lines.append(
            f"- {p.name} ({p.profession.get(language)}): {secret[:1].upper()}{secret[1:]}."
        )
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


def people_lines(s: Settlement, language: Language) -> list[str]:
    """The people and families for the full report (no secrets): a section of two lists."""
    if not s.society.people:
        return []
    en = language is Language.EN
    people_title, families_title = FULL_HEADING[language]
    lines = ["", people_title, "-" * 90]
    for p in s.society.people:
        sex = (
            ("woman" if p.gender == "f" else "man")
            if en
            else ("mujer" if p.gender == "f" else "hombre")
        )
        age = f"{p.age} " + ("years" if en else "años")
        lines.append(
            f"    - {p.name}, {p.profession.get(language)} ({sex}, {age}): {ROLE_NAME[language][p.role]}"
        )
        extras = []
        if p.place is not None:
            extras.append(place_ref(s.notable_places[p.place], language, start=True))
        if p.district is not None:
            extras.append(district_name(s.districts[p.district], language))
        if extras:
            lines.append(f"      {'; '.join(extras)}")
        lines.append(
            f"      {p.trait.get(language)}; "
            + (
                f"wants to {p.motivation.get(language)}"
                if en
                else f"quiere {p.motivation.get(language)}"
            )
        )
    lines += ["", families_title, "-" * 90]
    word = KINSHIP_WORD[language]
    for f in s.society.families:
        standing = STANDING_NAME[language][f.standing]
        where = (
            f" - {district_name(s.districts[f.district], language)}"
            if f.district is not None
            else ""
        )
        lines.append(f"    - {f.surname} ({standing}){where}")
        for m in f.members:
            kin = word[m.kinship][1 if m.gender == "f" else 0]
            lines.append(f"        {m.name}, {m.age}: {kin}")
        if f.note:
            lines.append(f"        {f.note.get(language)}")
    return lines
