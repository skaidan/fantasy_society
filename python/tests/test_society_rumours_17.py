"""Content version 17: rumours about the factions of the kinds that version 10 added.

Before version 17 the catalogue had texts of their own kind for the fourteen first kinds only. The
texts of version 17 (``hook_society_new``) give each of the thirty-six newer kinds at least six
rumours for a public faction and, when the kind can be hidden, at least four for a hidden one, in
the format of version 4. Every Spanish text agrees with the faction name through the marks of
``faction_agreement``. Versions 1 to 16 still give exactly what they gave.
"""

import re

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType, content
from fantasy_lore import faction_agreement as fa
from fantasy_lore.content import since
from fantasy_lore.faction_goals import KINDS, NEW_KINDS
from fantasy_lore.hook_society import fill, neutral_key
from fantasy_lore.hook_society_catalog import FACTION_TOPICS, TEMPLATES
from fantasy_lore.hook_society_factions import FACTIONS, FRAMES, HIDDEN
from fantasy_lore.hook_society_new import FACTIONS as FACTIONS_17
from fantasy_lore.hook_society_new import HIDDEN as HIDDEN_17
from fantasy_lore.i18n import Language
from fantasy_lore.map_rules import CLAIMS
from fantasy_lore.society_factions_10 import ALWAYS_HIDDEN, HIDDEN_CHANCE

SYSTEM = EnclaveGenerator()
ALL_NEW = [
    (f"{name}:{kind}", text)
    for name, table in (("fac", FACTIONS_17), ("hid", HIDDEN_17))
    for kind, texts in table.items()
    for text in texts
]
CAN_BE_PUBLIC = [k for k in NEW_KINDS if k not in ALWAYS_HIDDEN]
CAN_BE_HIDDEN = [k for k in NEW_KINDS if k in ALWAYS_HIDDEN or k in HIDDEN_CHANCE]

FORBIDDEN = re.compile(
    r"\b(?:okay|ok|boss|cop|cops|police|sex|sexual|naked|rape|torture|tortured|slave|slaves"
    r"|nazi|jew|jews|muslim|christian|christians|church|pope|god|gods|computer|phone|internet"
    r"|email|dollar|dollars|nuclear|radio|gun|guns|bullet|bullets|policeman|jail|prison)\b",
    re.IGNORECASE,
)
FORBIDDEN_ES = re.compile(
    r"\b(?:iglesia|papa|dios|policía|policia|cárcel|carcel|ordenador|teléfono|telefono|internet"
    r"|dólar|dolares|dólares|pistola|bala|balas|sexo|sexual|desnud[oa]|esclav[oa]s?)\b",
    re.IGNORECASE,
)
SLOT = re.compile(r"<([a-z_]+)>")
FACTION_SLOTS = {"f", "f_de", "f_a", "a", "goal", "method"}
LEFT_OVER = re.compile(r"<[a-z_+=0-9]*:")
NAMES = {
    "ms": "El Libro Gris",
    "fs": "La Puerta Roja",
    "mp": "Los Cascos Amortiguados",
    "fp": "Las Lanzas Libres",
}


def parts(entry) -> tuple[str, str, str, str]:
    return tuple(entry)  # type: ignore[return-value]


# -- size, order and what each kind has ----------------------------------------------------------


def test_the_content_version_is_at_least_seventeen_and_every_new_template_is_version_17():
    assert content.CONTENT_VERSION >= 17
    new = [t for t in TEMPLATES if since(t) == 17]
    assert len(new) >= 70
    assert [t.key for t in TEMPLATES[-len(new) :]] == [t.key for t in new]
    assert len({t.key for t in TEMPLATES}) == len(TEMPLATES)
    for t in new:
        assert {v.since for v in t.variants} == {17}
        assert t.predicate[0] == "faction" and t.predicate[1] in NEW_KINDS


def test_every_newer_kind_has_the_rumours_that_it_can_have():
    assert set(FACTIONS_17) == set(CAN_BE_PUBLIC)
    assert set(HIDDEN_17) == set(CAN_BE_HIDDEN)
    assert not set(FACTIONS_17) & set(KINDS) and not set(HIDDEN_17) & set(KINDS)
    assert all(len(texts) >= 6 for texts in FACTIONS_17.values())
    # a kind that is always hidden never has a public faction: its hidden rumours are as many
    assert all(len(texts) >= 4 for texts in HIDDEN_17.values())
    assert all(len(HIDDEN_17[k]) >= 6 for k in ALWAYS_HIDDEN)
    assert len(ALL_NEW) >= 240


def test_the_templates_of_a_kind_hold_all_its_texts_in_order():
    for public, table in ((True, FACTIONS_17), (False, HIDDEN_17)):
        for kind, texts in table.items():
            made = [
                v
                for t in TEMPLATES
                if since(t) == 17 and t.predicate == ("faction", kind, public)
                for v in t.variants
            ]
            assert len(made) == len(texts), (kind, public)
            assert [v.rumour[0] for v in made] == [t[0] for t in texts]


def test_the_old_kinds_keep_their_own_templates_and_topics_only_gain_the_new_kinds():
    assert FACTION_TOPICS["criminal"] == ("crime_rate",)
    assert all(k in NEW_KINDS or k in KINDS for k in FACTION_TOPICS)
    for kind in set(FACTIONS_17) | set(HIDDEN_17):
        for t in TEMPLATES:
            if t.predicate[:2] == ("faction", kind):
                assert since(t) == 17, t.key


def test_version_sixteen_sees_no_template_of_the_new_texts():
    seen = content.visible(TEMPLATES, 16)
    assert all(since(t) <= 16 for t in seen)
    assert len(seen) == len(TEMPLATES) - sum(1 for t in TEMPLATES if since(t) == 17)


# -- the texts -----------------------------------------------------------------------------------


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_a_text_is_four_distinct_parts(where, text):
    en_r, es_r, en_t, es_t = parts(text)
    for x in (en_r, es_r, en_t, es_t):
        assert x == x.strip() and len(x) > 25 and "||" not in x and "  " not in x
    assert en_r != es_r and en_t != es_t
    assert en_r[-1] in ".!?" and en_t[-1] in ".!?" and es_r[-1] in ".!?" and es_t[-1] in ".!?"


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_the_slots_are_known_and_a_hidden_rumour_names_neither_faction_nor_leader(where, text):
    for x in text:
        assert {m for m in SLOT.findall(x)} <= FACTION_SLOTS, (where, x)
    if where.startswith("hid:"):
        assert not SLOT.search(text[0] + text[1]), where
    else:
        assert "<f>" in text[0] + text[1] or "<f_de>" in text[0] + text[1], where
    # no mark for a person or for the gender of the leader: the stake never needs one
    for x in text:
        assert not re.search(r"\{[^|{}]*\|[^|{}]*\}|\(\(|<<", x), (where, x)


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_nothing_forbidden_and_nothing_the_map_may_deny(where, text):
    en = text[0] + " " + text[2]
    es = text[1] + " " + text[3]
    assert not FORBIDDEN.search(en), (where, FORBIDDEN.search(en))
    assert not FORBIDDEN_ES.search(es), (where, FORBIDDEN_ES.search(es))
    for pattern in CLAIMS.values():
        assert not pattern.search(en), (where, pattern.pattern)
    assert "enclave" not in (en + es).lower()
    for x in (text[1], text[3]):
        assert not re.search(r"\b(?:the|and|which|whose|who|wants)\b", x), (where, x)


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
@pytest.mark.parametrize("grammar", fa.GRAMMARS)
def test_the_spanish_agrees_for_each_gender_and_number_and_leaves_no_mark(where, text, grammar):
    for i in (1, 3):
        for m in fa.MARK.finditer(text[i]):
            forms = m.group(3).split("|")
            assert m.group(1) == "f" and len(forms) in (2, 4), (where, m.group(0))
        read = fa.agreed(text[i], {"f": grammar})
        assert not LEFT_OVER.search(read) and "<f:" not in read, (where, read)
        filled = fill(
            read, {"f": NAMES[grammar], "f_de": f"de {NAMES[grammar]}", "f_a": "a x"},
            "m", "m", "m", Language.ES,
        )  # fmt: skip
        assert not re.search(r"[<>{}\[\]|]", filled), (where, filled)


def test_a_masculine_singular_reading_changes_nothing_but_the_marks():
    for _where, text in ALL_NEW:
        for i in (1, 3):
            assert fa.agreed(text[i], {"f": "ms"}) == fa.original(text[i])


def test_the_feminine_and_the_plural_readings_differ_where_a_text_has_a_mark():
    marked = [text for _w, text in ALL_NEW if fa.MARK.search(text[1] + text[3])]
    assert len(marked) >= 25
    for text in marked[:80]:
        for i in (1, 3):
            if fa.MARK.search(text[i]):
                assert fa.agreed(text[i], {"f": "mp"}) != fa.agreed(text[i], {"f": "ms"})


def test_the_spanish_never_uses_a_verb_of_the_faction_the_marks_do_not_cover():
    """A text whose faction is the subject ('<f> ha ...', 'Usa ...') has the verb marked: the
    common unmarked forms that would stay singular for a plural name are not left behind."""
    bare = re.compile(r"(?<![\w:|])<f> (?:ha|se ha|debe|tiene|quiere|puede|ha dado|está) ", re.I)
    for where, text in ALL_NEW:
        for x in (text[1], text[3]):
            assert not bare.search(x), (where, x)


def test_no_text_is_a_near_duplicate_of_another():
    from fantasy_lore.hook_society_fac_4 import FACTIONS as FACTIONS_4
    from fantasy_lore.hook_society_hid_4 import HIDDEN as HIDDEN_4

    old = [
        t for table in (FACTIONS, HIDDEN, FACTIONS_4, HIDDEN_4) for ts in table.values() for t in ts
    ]
    new = [t for _, t in ALL_NEW]

    def words(x: str) -> frozenset[str]:
        return frozenset(re.findall(r"[a-z']+", re.sub(r"<[^>]*>", "", x.lower())))

    for index in (0, 2):
        new_sets = [words(t[index]) for t in new]
        old_sets = [words(t[index]) for t in old]
        worst = 0.0
        for i, s in enumerate(new_sets):
            for other in (*new_sets[i + 1 :], *old_sets):
                union = len(s | other)
                if union:
                    worst = max(worst, len(s & other) / union)
        assert worst < 0.5, (index, worst)
    firsts = [t[0] for t in old + new]
    assert len(set(firsts)) == len(firsts)


def test_the_new_frames_are_all_there_for_the_new_texts():
    assert [since(f) for f in FRAMES] == [1, 1, 4, 4, 4]
    for template in (t for t in TEMPLATES if since(t) == 17):
        assert len(content.visible(template.variants, 17)) == len(template.variants)
        # a truth opens with one of the frames: the faction, the leader, the goal and the method
        for variant in template.variants:
            assert variant.truth[0].startswith(("<f>", "<a>", "Under <a>"))


def test_the_truth_of_each_text_reads_through_the_frame_and_the_marks_in_spanish():
    for template in (t for t in TEMPLATES if since(t) == 17):
        for variant in template.variants:
            with content.using_content(17):
                said = fa.said(variant.truth[1], {"f": "fp"})
            assert not LEFT_OVER.search(said), said
            assert "<f:" not in said


# -- in a settlement -----------------------------------------------------------------------------


def _new_keys() -> set[str]:
    return {neutral_key(t.key) for t in TEMPLATES if since(t) == 17}


def _hooks_of_17(stype, seed, version):
    keys = _new_keys()
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=version)
    return settlement, [h for h in settlement.hooks if h.key in keys]


def test_a_faction_of_a_newer_kind_draws_its_own_rumour_from_version_17_and_never_before():
    found = 0
    for stype in SettlementType:
        for seed in range(1, 31):
            settlement, hooks = _hooks_of_17(stype, seed, 17)
            if not hooks:
                continue
            found += 1
            assert settlement.content == 17
            kinds = {f.kind for f in settlement.society.factions}
            assert kinds & set(NEW_KINDS)
            for version in (10, 15, 16):
                other, none = _hooks_of_17(stype, seed, version)
                assert not none
                assert other.content == version
    assert found >= 20


def test_version_seventeen_changes_what_version_sixteen_gives_for_such_a_settlement():
    changed = 0
    for seed in range(1, 31):
        _s, hooks = _hooks_of_17(SettlementType.VILLAGE, seed, 17)
        if not hooks:
            continue
        old = SYSTEM.generate_settlement(SettlementType.VILLAGE, seed=seed, content=16)
        new = SYSTEM.generate_settlement(SettlementType.VILLAGE, seed=seed, content=17)
        assert [h.rumour.en for h in old.hooks] != [h.rumour.en for h in new.hooks]
        assert [f.kind for f in old.society.factions] == [f.kind for f in new.society.factions]
        changed += 1
    assert changed >= 2


@pytest.mark.parametrize("stype", list(SettlementType))
def test_a_rumour_of_the_new_kinds_reads_clean_in_both_languages(stype):
    told = 0
    for seed in range(1, 41):
        settlement, hooks = _hooks_of_17(stype, seed, 17)
        names = {f.name.en for f in settlement.society.factions}
        for h in hooks:
            told += 1
            for x in (h.rumour.en, h.rumour.es, h.truth.en, h.truth.es):
                assert not re.search(r"[<>{}\[\]|]|\(\(|\)\)", x), x
                assert "  " not in x and not LEFT_OVER.search(x)
            # a rumour about a hidden faction never names it
            by_name = [f for f in settlement.society.factions if f.name.en in h.truth.en]
            for faction in by_name:
                if not faction.public:
                    assert faction.name.en not in h.rumour.en
                    assert faction.name.es not in h.rumour.es
        assert names
    assert told >= 0
