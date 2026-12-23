"""Content version 16: the rest of the Spanish agreement with the faction names.

Version 15 made the reasons, rumours, goals, methods, ties and the opening of the faction
paragraph agree with the gender and number of the name of the faction. Version 16 does the same
for the sentences that follow the opening (the strength, the goal, the members) and for the lines
of the game master about a hidden faction. A text of ``AGREEMENT_16`` is read through the text that
version 15 gives; versions 1 to 15 still give what they gave.
"""

import re
from collections import Counter

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType, content
from fantasy_lore import faction_agreement as fa
from fantasy_lore import faction_lore as fl
from fantasy_lore.faction_lore import (
    GOAL_ES,
    MEMBERS_ES,
    MEMBERS_ONE_ES,
    STRENGTH_ES,
    factions_master,
    factions_section,
)
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.models import Faction
from fantasy_lore.society import agree

SYSTEM = EnclaveGenerator()
NAMES = {
    "ms": "El Libro Gris",
    "fs": "La Puerta Roja",
    "mp": "Los Cascos Amortiguados",
    "fp": "Las Lanzas Libres",
}
LEFT_OVER = re.compile(r"<[a-z_+=0-9]*:")
SENTENCE = re.compile(r"(?<=[.!?]) (?=[A-ZÁÉÍÓÚ])")

# What a text of the faction paragraph or of the lines of the game master may not hold for the
# faction it is about, by number and by gender
FORBIDDEN_IN_PLURAL = re.compile(
    r"^(Tiene|Cuenta|Quiere|Pretende|Espera|Puede|Pesa|Importa|Es(?! fácil| difícil)|No es|Apenas cuenta|"
    r"Pocos fuera de sus puertas piensan en (él|ella)|Por ahora trabaja|Estos días se afana|"
    r"A las claras, intenta|No oculta|Lo que busca|Se ha|Se hace|Actúa|Cuenta a)\b|"
    r"Apenas se hace\b|Se le abren|plantarle\b|\bhay quien le hace\b|"
    r"(piensan|reparar|hablar|cuentan|contar) (en|con|de) (él|ella)\b|qué opina antes|cuando habla, aunque|\bno pasa inadvertid|\bno lleve la voz"
)
FORBIDDEN_IN_SINGULAR = re.compile(
    r"^(Tienen|Cuentan|Quieren|Pretenden|Esperan|Pueden|Pesan|Importan|Son|No son|Apenas "
    r"cuentan|Por ahora trabajan|Estos días se afanan|A las claras, intentan|No ocultan|"
    r"Lo que buscan|Se han|Se hacen|Actúan)\b|"
    r"Apenas se hacen\b|Se les abren|plantarles|\bhay quien les hace\b|"
    r"qué opinan antes|cuando hablan, aunque|\bno pasan inadvertid|\bno lleven la voz|"
    r"(piensan|reparar|hablar|cuentan|contar) (en|con|de) (ellos|ellas)\b"
)
GENDER = {
    "m": re.compile(
        r"(piensan|reparar|hablar|contar) (en|con|de) ella\b|Es pequeña|pasa inadvertida|\bse (la|las) (oye|escucha|obedece|puede)\b"
    ),
    "f": re.compile(
        r"(piensan|reparar|hablar|contar) (en|con|de) él\b|Es pequeño|pasa inadvertido|\bse (lo|le|los) (oye|escucha|obedece|puede)\b"
    ),
}
CLITIC = re.compile(r"\b(lo|la|los|las) (temen|toman|oye|escucha|obedece|puede)\b")
CLITIC_OF = {"ms": "lo|le", "fs": "la", "mp": "los", "fp": "las"}


def faction_named(es: str, **fields) -> Faction:
    data = {
        "id": "f",
        "kind": "guild",
        "name": LocalizedText("The Name", es),
        "leader": "p",
        "goal": LocalizedText(),
    }
    data.update(fields)
    return Faction(**data)


def _wrong(sentence: str, kind: str, gender: bool = True) -> str | None:
    """Why a sentence about a faction of this grammar disagrees with it, or ``None``."""
    plural = kind.endswith("p")
    if (FORBIDDEN_IN_PLURAL if plural else FORBIDDEN_IN_SINGULAR).search(sentence):
        return "number"
    if not gender:
        return None
    found = GENDER["m" if kind.startswith("m") else "f"].search(sentence)
    if found:
        return f"gender: {found.group(0)}"
    for m in CLITIC.finditer(sentence):
        if not re.fullmatch(CLITIC_OF[kind], m.group(1)):
            return f"clitic: {m.group(0)}"
    return None


def _check(text: str, kind: str, where: str) -> None:
    text = text.replace("<goal>", "x").replace("<list>", "x")
    assert not LEFT_OVER.search(text) and "<" not in text, where
    for sentence in SENTENCE.split(text):
        why = _wrong(sentence, kind)
        assert why is None, f"{where}: {why}: {sentence}"


# -- the table --------------------------------------------------------------------------------------


def _strengths() -> set[str]:
    return {t for options in STRENGTH_ES.values() for t in options}


FAMILIES = {
    "STRENGTHS": lambda: _strengths(),
    "GOALS": lambda: set(GOAL_ES),
    "MEMBERS": lambda: set(MEMBERS_ES) | set(MEMBERS_ONE_ES),
}


def _lines(family: str) -> dict[str, str]:
    from fantasy_lore import agreement_texts_16 as texts

    return fa._chain(getattr(texts, f"{family}_16"))


@pytest.mark.parametrize("family", sorted(FAMILIES))
def test_every_key_of_the_table_is_an_option_and_reads_as_it_was_for_a_masculine_singular_name(
    family,
):
    options = {str(t) for t in FAMILIES[family]()}
    lines = _lines(family)
    assert lines, family
    for key, marked in lines.items():
        assert key in options, f"{family}: {key!r} is not an option"
        assert fa.MARK.search(marked) and "{" not in marked, marked
        for m in fa.MARK.finditer(marked):
            assert m.group(1) == "f", m.group(0)
        # a masculine singular faction reads as the old text, the strengths for a masculine kind
        assert fa.agreed(marked, {"f": "ms"}) == agree(key, "m"), key
        for kind in fa.GRAMMARS:
            assert not LEFT_OVER.search(fa.agreed(marked, {"f": kind})), marked


def test_the_table_holds_the_texts_that_were_audited_and_none_twice():
    sizes = {family: len(_lines(family)) for family in FAMILIES}
    assert sizes == {"STRENGTHS": 31, "GOALS": 9, "MEMBERS": 4}
    keys = [k for family in FAMILIES for k in _lines(family)]
    assert len(keys) == len(set(keys)) == len(fa.AGREEMENT_16) == sum(sizes.values())
    # no text is also in the table of version 15: a text corrected twice is keyed by what 15 gives
    assert not set(keys) & set(fa.AGREEMENT_15)


def test_versions_up_to_fifteen_read_the_old_text_and_sixteen_the_marked_one():
    for version in (1, 9, 14, 15):
        with content.using_content(version):
            for key in fa.AGREEMENT_16:
                assert fa.corrected(key) == key
    with content.using_content(16):
        for key, marked in fa.AGREEMENT_16.items():
            assert fa.corrected(key) == marked


def test_a_text_corrected_in_fifteen_can_be_corrected_again_in_sixteen(monkeypatch):
    old = "<a> <a:ha|han> hecho de <b> su voz ante quienes mandan."
    marked_15 = fa.AGREEMENT_15[fa.original(old)]
    twice = "<f:Primero|Primeros> <a:ha|han> hecho"
    monkeypatch.setitem(fa.AGREEMENT_16, marked_15, twice)
    with content.using_content(15):
        assert fa.corrected(fa.original(old)) == marked_15
    with content.using_content(16):
        assert fa.corrected(fa.original(old)) == twice


# -- the words --------------------------------------------------------------------------------------


def test_the_strengths_of_a_name_in_each_gender_and_number():
    cases = {
        "Tiene su peso en el lugar.": {
            "ms": "Tiene su peso en el lugar.",
            "fp": "Tienen su peso en el lugar.",
        },
        "Es fácil no reparar en {él|ella}.": {
            "ms": "Es fácil no reparar en él.",
            "fs": "Es fácil no reparar en ella.",
            "mp": "Es fácil no reparar en ellos.",
            "fp": "Es fácil no reparar en ellas.",
        },
        "Es {pequeño|pequeña}, pero no pasa {inadvertido|inadvertida}.": {
            "ms": "Es pequeño, pero no pasa inadvertido.",
            "fs": "Es pequeña, pero no pasa inadvertida.",
            "mp": "Son pequeños, pero no pasan inadvertidos.",
            "fp": "Son pequeñas, pero no pasan inadvertidas.",
        },
        "Se {le|la} oye de vez en cuando y pocas veces se {le|la} obedece.": {
            "ms": "Se le oye de vez en cuando y pocas veces se le obedece.",
            "fs": "Se la oye de vez en cuando y pocas veces se la obedece.",
            "mp": "Se los oye de vez en cuando y pocas veces se los obedece.",
            "fp": "Se las oye de vez en cuando y pocas veces se las obedece.",
        },
        "Pocos se atreven a plantarle cara.": {
            "fs": "Pocos se atreven a plantarle cara.",
            "mp": "Pocos se atreven a plantarles cara.",
        },
    }
    with content.using_content(16):
        for old, by_grammar in cases.items():
            for kind, expected in by_grammar.items():
                assert agree(fa.said(old, {"f": kind}), "m") == expected, (old, kind)
    with content.using_content(15):
        assert fa.said("Tiene su peso en el lugar.", {"f": "fp"}) == "Tiene su peso en el lugar."


def test_the_goal_sentences_and_the_members_agree_with_a_plural_name():
    with content.using_content(16):
        said = {
            kind: [
                fa.said(t, {"f": kind})
                for t in ("No oculta que quiere <goal>.", "Cuenta a <list> entre los suyos.")
            ]
            for kind in fa.GRAMMARS
        }
    assert said["fs"] == ["No oculta que quiere <goal>.", "Cuenta a <list> entre los suyos."]
    assert said["mp"] == ["No ocultan que quieren <goal>.", "Cuentan a <list> entre los suyos."]


# -- the paragraph ----------------------------------------------------------------------------------


def _paragraph(settlement, faction, index, language=Language.ES):
    return fl.faction_paragraph(settlement, faction, index, language)


@pytest.fixture
def no_bonds(monkeypatch):
    """The paragraph of a faction without the sentences of its relations (they are about others)."""
    monkeypatch.setattr(fl, "_relation_sentences", lambda *args: [])


@pytest.mark.parametrize("kind", fa.GRAMMARS)
def test_every_sentence_of_the_paragraph_agrees_with_the_name_in_every_variant(kind, no_bonds):
    """Every strength, goal, members and order of the paragraph, for a name of each grammar."""
    settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=3, content=16)
    base = next(f for f in settlement.society.factions if f.public and len(f.members) > 1)
    one = next((f for f in settlement.society.factions if f.public and len(f.members) == 1), None)
    seen = Counter()
    for subject in [base] + ([one] if one else []):
        subject.name = LocalizedText("The Name", NAMES[kind])
        for level in range(1, 6):
            subject.influence = level
            for index in range(20):
                text = _paragraph(settlement, subject, index)
                _check(text, kind, f"{kind} level {level} index {index}")
                seen[level] += 1
    assert set(seen) == {1, 2, 3, 4, 5}


@pytest.mark.parametrize("kind", fa.GRAMMARS)
def test_every_option_of_the_strength_the_goal_and_the_members_is_read_for_the_name(kind):
    with content.using_content(16):
        for text in [*_strengths(), *GOAL_ES, *MEMBERS_ES, *MEMBERS_ONE_ES]:
            text = agree(fa.said(text, {"f": kind}), "m")
            _check(text, kind, text)


@pytest.mark.parametrize("stype", [SettlementType.CAPITAL, SettlementType.CITY])
def test_the_paragraphs_and_the_master_lines_of_many_settlements_agree(stype):
    seen = Counter()
    for seed in range(120):
        settlement = SYSTEM.generate_settlement(stype, seed=seed, content=16)
        by_name = {f.name.es: fa.grammar(f.name.es) for f in settlement.society.factions}
        for index, faction in enumerate(fl.public_factions(settlement)):
            original = fl._relation_sentences
            fl._relation_sentences = lambda *args: []  # the bonds are about the other factions
            try:
                text = _paragraph(settlement, faction, index)
            finally:
                fl._relation_sentences = original
            kind = by_name[faction.name.es]
            _check(text, kind, f"{stype} {seed} {faction.name.es}")
            seen[kind] += 1
        master = factions_master(settlement, Language.ES)
        for line in master.splitlines()[1:]:
            name = next(n for n in by_name if line.startswith(f"- {n}"))
            kind = by_name[name]
            seen["master " + kind] += 1
            ends = "o" if kind.startswith("m") else "a"
            ends += "s" if kind.endswith("p") else ""
            if "(ocult" in line:
                assert re.search(rf"\(ocult{ends}: ", line), line
                assert re.search(rf"\), dirigid{ends} por ", line), line
            for sentence in SENTENCE.split(line.split("). ", 1)[-1]):
                assert _wrong(sentence, kind, gender=False) is None, sentence
    assert all(seen[k] > 20 for k in fa.GRAMMARS), seen
    assert all(seen["master " + k] > 20 for k in fa.GRAMMARS), seen


# -- the lines of the game master -------------------------------------------------------------------


def _hidden(settlement, name: str):
    people = settlement.society.people
    hidden = faction_named(
        name,
        kind="criminal",
        leader=people[0].id,
        method=LocalizedText("by lending", "prestando poco"),
        goal=LocalizedText("buy", "comprar"),
        public=False,
    )
    settlement.society.factions = [hidden]
    return hidden


@pytest.mark.parametrize(
    ("kind", "words"),
    [
        ("ms", "(oculto: una banda criminal), dirigido por"),
        ("fs", "(oculta: una banda criminal), dirigida por"),
        ("mp", "(ocultos: una banda criminal), dirigidos por"),
        ("fp", "(ocultas: una banda criminal), dirigidas por"),
    ],
)
def test_a_hidden_faction_is_hidden_and_led_by_its_name_from_version_sixteen(kind, words):
    settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=3, content=16)
    _hidden(settlement, NAMES[kind])
    assert words in factions_master(settlement, Language.ES)
    settlement.content = 15
    old = factions_master(settlement, Language.ES)
    assert "(oculta: una banda criminal), dirigida por" in old
    settlement.content = 14
    assert "(oculta: una banda criminal), dirigida por" in factions_master(settlement, Language.ES)


def test_the_master_line_of_the_example_of_the_audit():
    settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=3, content=16)
    hidden = _hidden(settlement, "Los Hermanos de la Mano Vacía")
    hidden.kind = "popular"
    line = factions_master(settlement, Language.ES).splitlines()[1]
    leader = settlement.society.people[0].name
    assert line == (
        f"- Los Hermanos de la Mano Vacía (ocultos: un movimiento popular), dirigidos por {leader}. "
        "Quieren comprar. Actúan prestando poco. Influencia 1 de 5."
    )


def test_the_english_text_does_not_change():
    for seed in range(5):
        old = SYSTEM.generate_settlement(SettlementType.CITY, seed=seed, content=15)
        new = SYSTEM.generate_settlement(SettlementType.CITY, seed=seed, content=16)
        assert factions_section(old, Language.EN) == factions_section(new, Language.EN)
        assert factions_master(old, Language.EN) == factions_master(new, Language.EN)


# -- the settlement ---------------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_version_sixteen_changes_words_and_nothing_else(stype):
    """The draws do not move: the same factions, people and bonds, the same English."""
    from fantasy_lore.enclave import settlement_to_dict

    for seed in range(15):
        old = settlement_to_dict(SYSTEM.generate_settlement(stype, seed=seed, content=15))
        new = settlement_to_dict(SYSTEM.generate_settlement(stype, seed=seed, content=16))
        assert old.pop("content") == 15 and new.pop("content") == 16
        old.pop("lore"), new.pop("lore")  # the words of the paragraph are in the lore
        assert old == new, (stype, seed)
        for language in Language:
            text = settlement_full(
                SYSTEM.generate_settlement(stype, seed=seed, content=16), language
            )
            assert not LEFT_OVER.search(text), (stype, seed, language)


def test_the_checker_finds_the_gap_that_version_fifteen_left(no_bonds):
    """In version 15 the sentences after the opening keep the agreement of the kind."""
    failures = 0
    for seed in range(30):
        settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=seed, content=15)
        for index, faction in enumerate(fl.public_factions(settlement)):
            kind = fa.grammar(faction.name.es)
            try:
                _check(_paragraph(settlement, faction, index), kind, "v15")
            except AssertionError:
                failures += 1
    assert failures > 10
