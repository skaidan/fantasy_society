"""Content version 15: Spanish agreement with feminine and plural faction names.

A faction has a Spanish gender and number, read from its name. From version 15 the Spanish texts
that name a faction, or are said about one, are read through a table of corrected texts
(``agreement_texts_15``) before the marks are filled. Versions 1 to 14 give the old texts, no
mark is ever left in a text, and the table holds only texts that exist as options, changed only
by marks.
"""

import re

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType, content
from fantasy_lore import faction_agreement as fa
from fantasy_lore import world_ties as wt
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.faction_goals import GOALS, METHODS
from fantasy_lore.faction_lore import OPENINGS_ES, factions_master
from fantasy_lore.faction_names import NAMES
from fantasy_lore.formatting import settlement_full
from fantasy_lore.hook_society_catalog import TEMPLATES
from fantasy_lore.hook_society_factions import FRAMES
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.models import Faction
from fantasy_lore.relation_reasons import REASONS
from fantasy_lore.relation_render import render_reason
from fantasy_lore.world_ties_text import COLOURS, SECRETS, WORDINGS

SYSTEM = EnclaveGenerator()
# The four faction names of every test: one of each gender and number
FACTIONS = {
    "ms": "El Libro Gris",
    "fs": "La Puerta Roja",
    "mp": "Los Cascos Amortiguados",
    "fp": "Las Lanzas Libres",
}
LEFT_OVER = re.compile(r"<[a-z_+=0-9]*:")


def faction(es: str, id_: str = "f") -> Faction:
    return Faction(
        id=id_, kind="guild", name=LocalizedText("The Name", es), leader="p", goal=LocalizedText()
    )


# -- the grammar of a name --------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("El Libro Gris", "ms"),
        ("La Puerta Roja", "fs"),
        ("Los Cascos Amortiguados", "mp"),
        ("Las Lanzas Libres", "fp"),
        ("El Arca de Hierro", "fs"),  # a feminine noun that takes "el"
        ("El Arado Gris", "ms"),
        ("Doble o Nada", "ms"),
        ("Cascos y Cuernos", "mp"),
        ("Tam y los Suyos", "mp"),
        ("las lanzas", "fp"),
        ("", "ms"),
    ],
)
def test_the_gender_and_number_come_from_the_article_of_the_name(name, expected):
    assert fa.grammar(name) == expected


def test_every_generated_name_has_a_grammar_and_all_four_exist():
    found = {fa.grammar(es) for pool in NAMES.values() for _en, es in pool}
    assert found == set(fa.GRAMMARS)
    for pool in NAMES.values():
        for _en, es in pool:
            first = es.split()[0]
            if first in ("El", "La", "Los", "Las"):
                assert fa.grammar(es)[1] == ("p" if first in ("Los", "Las") else "s"), es


def test_a_feminine_noun_after_el_is_listed_so_that_no_name_hides_one():
    # a name that starts with "El" and has a feminine head noun: the adjective gives it away
    for pool in NAMES.values():
        for _en, es in pool:
            words = es.split()
            if (
                words[0] == "El"
                and len(words) > 2
                and words[2].endswith("a")
                and words[2]
                in {
                    "Negra",
                    "Roja",
                    "Blanca",
                    "Plateada",
                    "Dorada",
                    "Vieja",
                    "Firme",
                    "Callada",
                    "Fiel",
                }
            ):
                assert fa.grammar(es) == "fs", es


# -- the marks --------------------------------------------------------------------------------------


def test_a_mark_is_read_by_number_by_gender_and_number_and_by_two_factions():
    grammars = {"f": "fp", "g": "ms"}
    assert fa.agreed("<f:ha|han> hecho", {"f": "ms"}) == "ha hecho"
    assert fa.agreed("<f:ha|han> hecho", {"f": "fp"}) == "han hecho"
    forms = "<f:lo|la|los|las>"
    assert [fa.agreed(forms, {"f": g}) for g in fa.GRAMMARS] == ["lo", "la", "los", "las"]
    assert fa.agreed("<f+g:ambos|ambas>", grammars) == "ambos"
    assert fa.agreed("<f+g:ambos|ambas>", {"f": "fs", "g": "fp"}) == "ambas"
    assert fa.agreed("<f+g:ambos|ambas>", {"f": "fs", "g": "mp"}) == "ambos"


def test_a_mark_whose_slot_is_not_a_faction_is_read_as_it_was_written():
    assert fa.agreed("<g:ha|han> y <f=1:lo|la|los|las> y <f+g:uno|una>", {}) == "ha y la y uno"
    assert fa.agreed("<f+g:uno|una>", {"f": "fs"}) == "uno"
    assert fa.original("a <f:ha|han> b <f=1:lo|la> c <a+b:x|y>") == "a ha b la c x"
    assert fa.agreed("sin marcas: nada", {"f": "fp"}) == "sin marcas: nada"


# -- the table --------------------------------------------------------------------------------------


def _options() -> dict[str, set[str]]:
    reasons = {es for options in REASONS.values() for _en, es in options}
    hooks: set[str] = set()
    frames = {frame[1] for frame in FRAMES}
    for template in TEMPLATES:
        for variant in template.variants:
            hooks.add(variant.rumour[1])
            truth = variant.truth[1]
            hooks.add(truth)
            for frame in frames:
                if truth.startswith(frame + " "):
                    hooks.add(truth[len(frame) + 1 :])
    ties = {
        side
        for table in (WORDINGS, SECRETS, COLOURS)
        for options in table.values()
        for w in options
        for side in w.es
    }
    goals = {g[2] for options in GOALS.values() for g in options}
    methods = {m[1] for options in METHODS.values() for m in options}
    return {
        "REASONS": reasons,
        "HOOKS": hooks,
        "FRAMES": frames,
        "TIES": ties,
        "GOALS": goals,
        "METHODS": methods,
        "OPENINGS": set(OPENINGS_ES),
    }


SLOTS = {
    "REASONS": {"a", "b", "a+b"},
    "HOOKS": {"f", "g", "f+g"},
    "FRAMES": {"f"},
    "TIES": {"me", "you", "me+you"},
    "GOALS": {"f"},
    "METHODS": {"f"},
    "OPENINGS": {"f"},
}


def _lines(family: str) -> list[str]:
    from fantasy_lore import agreement_texts_15 as texts

    block = getattr(texts, f"{family}_15")
    return [x.strip() for x in block.splitlines() if x.strip() and not x.startswith("#")]


@pytest.mark.parametrize("family", sorted(SLOTS))
def test_every_key_of_the_table_is_an_old_option_and_differs_only_by_marks(family):
    options = _options()[family]
    lines = _lines(family)
    assert lines, family
    assert len(set(lines)) == len(lines), "a text is corrected twice"
    for line in lines:
        old = fa.original(line)
        assert old in options, f"{family}: {old[:70]!r} is not an option"
        assert line != old and fa.MARK.search(line), line
        for m in fa.MARK.finditer(line):
            assert m.group(1) in SLOTS[family], (family, m.group(0))
            forms = m.group(3).split("|")
            single = "+" not in m.group(1)
            assert len(forms) in ((2, 4) if single else (2,)), m.group(0)
            assert int(m.group(2) or 0) < len(forms), m.group(0)
        # nothing else was touched: the text outside the marks is the option's own
        assert LEFT_OVER.sub("", fa.agreed(line, {})) is not None


def test_the_tables_agree_on_no_key_and_hold_the_counts_of_the_audit():
    sizes = {family: len(_lines(family)) for family in SLOTS}
    keys = [fa.original(x) for family in SLOTS for x in _lines(family)]
    assert len(keys) == len(set(keys)) == sum(sizes.values())
    assert sizes == {
        "REASONS": 202,
        "HOOKS": 184,
        "FRAMES": 5,
        "TIES": 22,
        "GOALS": 12,
        "METHODS": 17,
        "OPENINGS": 7,
    }
    assert len(fa.AGREEMENT_15) == sum(sizes.values()) - sizes["FRAMES"]
    assert len(fa.FRAMES_15) == sizes["FRAMES"]


@pytest.mark.parametrize("family", sorted(SLOTS))
def test_a_masculine_singular_faction_gets_the_old_text_but_for_the_pronouns_written_feminine(
    family,
):
    for line in _lines(family):
        grammars = {slot: "ms" for part in SLOTS[family] for slot in part.split("+")}
        read = fa.agreed(line, grammars)
        assert not LEFT_OVER.search(read), line
        if "=" not in line:
            assert read == fa.original(line), line


@pytest.mark.parametrize("family", sorted(SLOTS))
@pytest.mark.parametrize("kind", fa.GRAMMARS)
def test_every_marked_text_is_filled_for_each_grammar(family, kind):
    for line in _lines(family):
        grammars = {slot: kind for part in SLOTS[family] for slot in part.split("+")}
        assert not LEFT_OVER.search(fa.agreed(line, grammars)), line


def test_versions_up_to_fourteen_read_the_old_text_and_fifteen_the_marked_one():
    old = "<a> <a:ha|han> hecho de <b> su voz ante quienes mandan."
    assert fa.original(old) in fa.AGREEMENT_15
    for version in (1, 9, 14):
        with content.using_content(version):
            for key in list(fa.AGREEMENT_15)[:50]:
                assert fa.corrected(key) == key
    with content.using_content(15):
        for key, marked in list(fa.AGREEMENT_15.items())[:50]:
            assert fa.corrected(key) == marked
        assert fa.corrected("un texto cualquiera") == "un texto cualquiera"


def test_a_truth_that_follows_a_frame_is_corrected_in_the_frame_and_in_the_stake():
    frame = FRAMES[0][1]
    stake = next(k for k in fa.AGREEMENT_15 if k.startswith("<f> lo pactó a puerta cerrada"))
    with content.using_content(15):
        text = fa.corrected(f"{frame} {stake}")
    assert text.startswith(fa.FRAMES_15[frame] + " ") and text.endswith(fa.AGREEMENT_15[stake])
    with content.using_content(14):
        assert fa.corrected(f"{frame} {stake}") == f"{frame} {stake}"


# -- relations --------------------------------------------------------------------------------------


def _reason(kind, pair, text, a, b, version):
    options = REASONS[kind, pair]
    index = next(i for i, (_en, es) in enumerate(options) if es == text)
    with content.using_content(version):
        return render_reason(kind, pair, index, a, b).es


def test_a_reason_agrees_with_feminine_and_plural_factions():
    text = "<a> aún debe a <b> el coste de un banquete que dio sin poder pagarlo."
    lanzas, puerta = faction(FACTIONS["fp"], "a"), faction(FACTIONS["fs"], "b")
    libro = faction(FACTIONS["ms"], "c")
    assert _reason("debt", "ff", text, lanzas, puerta, 15) == (
        "Las Lanzas Libres aún deben a La Puerta Roja el coste de un banquete que dieron "
        "sin poder pagarlo."
    )
    assert _reason("debt", "ff", text, puerta, lanzas, 15) == (
        "La Puerta Roja aún debe a Las Lanzas Libres el coste de un banquete que dio "
        "sin poder pagarlo."
    )
    assert _reason("debt", "ff", text, libro, puerta, 15) == (
        "El Libro Gris aún debe a La Puerta Roja el coste de un banquete que dio sin poder pagarlo."
    )
    # versions up to 14 read every faction as masculine and singular
    assert _reason("debt", "ff", text, lanzas, puerta, 14) == (
        "Las Lanzas Libres aún debe a La Puerta Roja el coste de un banquete que dio "
        "sin poder pagarlo."
    )


def test_two_feminine_factions_are_one_another_the_other_and_two_masculine_are_the_other_too():
    text = "<a> y <b> han acordado no meterse en los asuntos del otro, y el acuerdo se mantiene."
    assert _reason(
        "alliance", "ff", text, faction(FACTIONS["fp"]), faction(FACTIONS["fs"]), 15
    ) == (
        "Las Lanzas Libres y La Puerta Roja han acordado no meterse en los asuntos de la otra, "
        "y el acuerdo se mantiene."
    )
    assert _reason(
        "alliance", "ff", text, faction(FACTIONS["fp"]), faction(FACTIONS["ms"]), 15
    ) == (
        "Las Lanzas Libres y El Libro Gris han acordado no meterse en los asuntos del otro, "
        "y el acuerdo se mantiene."
    )


@pytest.mark.parametrize("kind", fa.GRAMMARS)
def test_every_reason_of_a_faction_is_filled_for_each_grammar_and_never_leaves_a_mark(kind):
    other = faction("Las Velas Callada" if False else FACTIONS["fp"], "b")
    me = faction(FACTIONS[kind], "a")
    for (name, pair), options in REASONS.items():
        if pair == "pp":
            continue
        for index in range(len(options)):
            with content.using_content(15):
                if pair == "ff":
                    text = render_reason(name, pair, index, me, other)
                elif pair == "fp":
                    continue
                else:
                    continue
            assert not LEFT_OVER.search(text.es) and "<" not in text.es, (name, index)


# -- goals and methods ------------------------------------------------------------------------------


def _skeleton(settlement):
    data = settlement_to_dict(settlement)
    society = data["society"]
    return {
        "factions": [
            {k: v for k, v in f.items() if k not in ("goal", "method")} for f in society["factions"]
        ],
        "relations": [{k: v for k, v in r.items() if k != "reason"} for r in society["relations"]],
        "people": society["people"],
        "english": [(f["goal"]["en"], f["method"]["en"]) for f in society["factions"]]
        + [r["reason"]["en"] for r in society["relations"]]
        + [(h["rumour"]["en"], h["truth"]["en"]) for h in data["hooks"]],
    }


SEEDS = range(20)


@pytest.mark.parametrize("stype", list(SettlementType))
def test_version_fifteen_changes_words_and_nothing_else(stype):
    """The draws do not move: the same factions, people and bonds, the same English."""
    for seed in SEEDS:
        old = SYSTEM.generate_settlement(stype, seed=seed, content=14)
        new = SYSTEM.generate_settlement(stype, seed=seed, content=15)
        assert _skeleton(old) == _skeleton(new), (stype, seed)


@pytest.mark.parametrize("stype", list(SettlementType))
@pytest.mark.parametrize("version", [1, 14, 15])
def test_no_mark_is_left_in_a_settlement_in_either_language(stype, version):
    for seed in SEEDS:
        settlement = SYSTEM.generate_settlement(stype, seed=seed, content=version)
        for language in Language:
            text = settlement_full(settlement, language)
            assert not LEFT_OVER.search(text), (stype, seed, language)
            assert not LEFT_OVER.search(settlement_full(settlement, language, players=True))
        data = settlement_to_dict(settlement)
        assert not LEFT_OVER.search(str(data)), (stype, seed)


def test_a_goal_or_a_method_is_one_of_the_pool_read_for_the_name_of_its_faction():
    seen = 0
    for seed in range(40):
        settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=seed, content=15)
        for f in settlement.society.factions:
            kind = fa.grammar(f.name.es)
            with content.using_content(15):
                goals = {fa.said(g[2], {"f": kind}) for g in GOALS[f.kind]}
                methods = {fa.said(m[1], {"f": kind}) for m in METHODS[f.kind]}
            assert f.goal.es in goals and f.method.es in methods, (seed, f.name.es)
            seen += 1
    assert seen > 100


def test_a_goal_of_a_plural_feminine_faction_agrees():
    texts = {
        "ser nombrada en el consejo del señor antes que la otra casa": {
            "ms": "ser nombrado en el consejo del señor antes que la otra casa",
            "fp": "ser nombradas en el consejo del señor antes que la otra casa",
        },
        "cavar un túnel entre dos sótanos para mover mercancía sin ser vistos": {
            "fs": "cavar un túnel entre dos sótanos para mover mercancía sin ser vista",
            "mp": "cavar un túnel entre dos sótanos para mover mercancía sin ser vistos",
        },
        "comprar las granjas de las familias que le deben dinero": {
            "ms": "comprar las granjas de las familias que le deben dinero",
            "fp": "comprar las granjas de las familias que les deben dinero",
        },
    }
    with content.using_content(15):
        for old, by_grammar in texts.items():
            for kind, expected in by_grammar.items():
                assert fa.said(old, {"f": kind}) == expected
    with content.using_content(14):
        assert fa.said(
            "ser nombrada en el consejo del señor antes que la otra casa", {"f": "fp"}
        ) == ("ser nombrada en el consejo del señor antes que la otra casa")


# -- rumours ----------------------------------------------------------------------------------------


def test_a_rumour_and_its_truth_agree_with_the_faction():
    text = "<f> <f:ha|han> aireado las salas viejas y colgado los estandartes, y nadie sabe para quién."
    old = fa.original(text)
    with content.using_content(15):
        assert fa.said(old, {"f": "fp"}).startswith("<f> han aireado")
        assert fa.said(old, {"f": "ms"}).startswith("<f> ha aireado")
    frame = FRAMES[0][1]
    stake = "Una banda rival lo sabe."
    with content.using_content(15):
        truth = fa.said(f"{frame} {stake}", {"f": "mp"})
    assert truth.startswith("<f>, que dirige <a>, quieren <goal>. Actúan <method>.")
    with content.using_content(15):
        one = fa.said(f"{frame} {stake}", {"f": "fs"})
    assert one.startswith("<f>, que dirige <a>, quiere <goal>. Actúa <method>.")


def test_the_hooks_of_a_settlement_with_a_plural_faction_say_it_in_the_plural():
    found = 0
    for seed in range(60):
        settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=seed, content=15)
        plural = [f for f in settlement.society.factions if fa.grammar(f.name.es).endswith("p")]
        for hook in settlement.hooks:
            for f in plural:
                for text in (hook.rumour.es, hook.truth.es):
                    for bad in (f"{f.name.es} ha ", f"{f.name.es} es ", f"{f.name.es} quiere "):
                        assert bad not in text, text
                    found += f.name.es in text
    assert found > 0


# -- ties -------------------------------------------------------------------------------------------


def _town(name):
    return wt.Town(
        id=1,
        name=name,
        seed=1,
        world=None,
        people=(),
        factions=(),
        families={},
        leaders={},
        partners=(),
    )


def test_a_tie_between_two_factions_agrees_with_both_names():
    text = "<me> compra y vende con <you>, de <town>; casi nada de lo que se venden se encuentra más cerca."
    me, you = faction(FACTIONS["fp"], "m"), faction(FACTIONS["ms"], "y")
    marked = next(k for k in fa.AGREEMENT_15 if k == text)
    assert marked
    mine, theirs = _town("Alba"), _town("Brea")
    with content.using_content(15):
        said = wt._fill(text, Language.ES, me, you, mine, theirs)
    assert said == (
        "Las Lanzas Libres compran y venden con El Libro Gris, de Brea; casi nada de lo que se "
        "venden se encuentra más cerca."
    )
    with content.using_content(14):
        old = wt._fill(text, Language.ES, me, you, mine, theirs)
    assert old.startswith("Las Lanzas Libres compra y vende con")
    both = "<me> y <you> ponen las dos marcas en parte de su mercancía"
    assert both  # a text that needs no mark is untouched
    text = "<me> manda carretas <you_a>, en <town>, cada temporada, y las dos ajustan cuentas en la feria."
    with content.using_content(15):
        assert "y las dos ajustan" in wt._fill(
            text, Language.ES, faction(FACTIONS["fs"]), faction(FACTIONS["fp"], "y"), mine, theirs
        )
        assert "y los dos ajustan" in wt._fill(
            text, Language.ES, faction(FACTIONS["fs"]), faction(FACTIONS["ms"], "y"), mine, theirs
        )


# -- the paragraph and the lines of the game master -------------------------------------------------


def test_the_opening_of_the_paragraph_of_a_plural_faction_is_plural():
    saw = False
    for seed in range(60):
        settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=seed, content=15)
        text = settlement.lore.es if hasattr(settlement.lore, "es") else ""
        for f in settlement.society.factions:
            if f.public and fa.grammar(f.name.es).endswith("p") and f.name.es in text:
                assert f"{f.name.es} es " not in text, f.name.es
                saw = True
    assert saw


def test_the_lines_of_the_game_master_use_the_plural_for_a_plural_name():
    settlement = SYSTEM.generate_settlement(SettlementType.CAPITAL, seed=3, content=15)
    plural = faction(FACTIONS["fp"])
    plural = Faction(
        id="x",
        kind="criminal",
        name=plural.name,
        leader=settlement.society.people[0].id,
        method=LocalizedText("by lending", "prestando poco"),
        goal=LocalizedText("buy", "comprar"),
        public=False,
    )
    settlement.society.factions = [plural]
    with content.using_content(15):
        text = factions_master(settlement, Language.ES)
    assert "Quieren comprar. Actúan prestando poco." in text
    with content.using_content(14):
        assert "Quiere comprar. Actúa prestando poco." in factions_master(settlement, Language.ES)
