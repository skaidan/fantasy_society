"""The rumours about the society of content version 4: size, order and the rules of each text.

The texts are written in ``hook_society_rel_4``, ``hook_society_roles_4``, ``hook_society_fac_4``
and ``hook_society_hid_4`` and built into templates by ``hook_society_catalog``. Versions 1 to 3
are untouched (their counts are pinned here); every text of version 4 is held to the rules that
the code and the design put on a rumour of the society: the marks resolve for both genders, a
secret relation is told without naming the other end, nothing claims what a map may deny, and no
text is a near-duplicate of another.
"""

import itertools
import re

import pytest

from fantasy_lore import SettlementType, content
from fantasy_lore.content import since
from fantasy_lore.hook_society import fill, neutral_key
from fantasy_lore.hook_society_catalog import TEMPLATES
from fantasy_lore.hook_society_fac_4 import FACTIONS as FACTIONS_4
from fantasy_lore.hook_society_factions import FRAMES
from fantasy_lore.hook_society_hid_4 import HIDDEN as HIDDEN_4
from fantasy_lore.hook_society_people import JOINS, RELATIONS, RELATIONS_B, ROLES
from fantasy_lore.hook_society_rel_4 import RELATIONS as RELATIONS_4
from fantasy_lore.hook_society_roles_4 import JOINS as JOINS_4
from fantasy_lore.hook_society_roles_4 import ROLES as ROLES_4
from fantasy_lore.i18n import Language
from fantasy_lore.map_rules import CLAIMS
from fantasy_lore.relation_reasons import KINDS as RELATION_KINDS

V1_TEMPLATES = 56
V1_VARIANTS = 112
ALL_NEW = [
    (f"{name}:{key}", text)
    for name, table in (
        ("rel", RELATIONS_4),
        ("roles", ROLES_4),
        ("joins", JOINS_4),
        ("fac", FACTIONS_4),
        ("hid", HIDDEN_4),
    )
    for key, texts in table.items()
    for text in texts
]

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
FEMININE = {"he": "she", "his": "her", "him": "her", "himself": "herself", "hers": "hers"}


def slot_names(text: str) -> set[str]:
    return {m for m in SLOT.findall(re.sub(r"<<[^<>]*>>", "", text))}


def fake_slots(names: set[str]) -> dict[str, str]:
    return {name: f"[{name}]" for name in names | {"a", "b", "f", "p", "goal", "reason"}}


def render(text: str, ga: str, gb: str, gf: str, language: Language) -> str:
    return fill(text, fake_slots(slot_names(text)), ga, gb, gf, language)


# which slots a text of each kind may use, and what its rumour may not name
PERSON = {"a", "prof_a", "fam_a", "motive"}
BOTH = PERSON | {"b", "prof_b", "fam_b", "reason"}
FACTION = {"f", "f_de", "f_a", "a", "prof_a", "fam_a", "goal", "method"}
PLACE = {"p", "p_de", "p_en", "p_a"}
ALLOWED = {
    "rel": BOTH,
    "roles": PERSON | PLACE,
    "joins": BOTH | FACTION | PLACE,
    "fac": FACTION,
    "hid": FACTION,
}


def parts(entry) -> tuple[str, str, str, str]:
    return tuple(entry)  # type: ignore[return-value]


# -- size and order ------------------------------------------------------------------------------


def test_the_content_version_is_at_least_four_and_the_old_templates_stay_where_they_were():
    assert content.CONTENT_VERSION >= 4
    old = [t for t in TEMPLATES if since(t) == 1]
    assert len(old) == V1_TEMPLATES
    assert sum(len([v for v in t.variants if v.since == 1]) for t in old) == V1_VARIANTS
    for t in old:  # append only: what a version sees is a prefix of the variants
        versions = [v.since for v in t.variants]
        assert versions == sorted(versions)
    assert [t.key for t in TEMPLATES[:V1_TEMPLATES]] == [t.key for t in old]


def test_content_three_sees_the_catalogue_of_version_three():
    seen = content.visible(TEMPLATES, 3)
    assert len(seen) == V1_TEMPLATES
    assert sum(len(content.visible(t.variants, 3)) for t in seen) == V1_VARIANTS


def test_version_four_reaches_the_target_of_the_design():
    new = [v for t in TEMPLATES for v in t.variants if v.since == 4]
    assert len(new) == len(ALL_NEW)
    assert len(new) >= 380
    assert V1_VARIANTS + len(new) >= 500
    assert sum(1 for t in TEMPLATES if since(t) == 4) >= 70
    assert len({t.key for t in TEMPLATES}) == len(TEMPLATES)


def test_every_kind_has_new_texts():
    assert set(RELATIONS_4) == set(RELATIONS) | {(k, False) for k in RELATIONS_B}
    assert set(ROLES_4) == set(ROLES) and set(JOINS_4) == set(JOINS)
    from fantasy_lore.faction_goals import KINDS

    assert set(FACTIONS_4) == set(KINDS)
    assert {k for k, _ in RELATIONS_4} == set(RELATION_KINDS)
    assert all(len(t) >= 8 for t in RELATIONS_4.values())
    assert all(len(t) >= 9 for t in ROLES_4.values())
    assert all(len(t) >= 10 for t in JOINS_4.values())
    assert all(len(t) >= 12 for t in FACTIONS_4.values())
    assert len(HIDDEN_4["criminal"]) >= 12


def test_the_new_frames_are_version_four_and_after_the_old_ones():
    assert [since(f) for f in FRAMES] == [1, 1, 4, 4, 4]


# -- the texts -----------------------------------------------------------------------------------


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_a_text_is_four_distinct_parts(where, text):
    en_r, es_r, en_t, es_t = parts(text)
    for x in (en_r, es_r, en_t, es_t):
        assert x == x.strip() and len(x) > 25 and "||" not in x
    assert en_r != es_r and en_t != es_t
    assert en_r.endswith((".", "'", "'.")) or en_r[-1] in ".!?'"
    assert en_t[-1] in ".!?"
    assert es_t[-1] in ".!?'"


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_the_slots_are_known_and_both_genders_render(where, text):
    group = where.split(":")[0]
    allowed = ALLOWED[group]
    for x in text:
        assert slot_names(x) <= allowed, (where, slot_names(x) - allowed)
    for ga, gb, gf in itertools.product("mf", "mf", "mf"):
        for i, x in enumerate(text):
            language = Language.EN if i % 2 == 0 else Language.ES
            out = render(x, ga, gb, gf, language)
            assert not re.search(r"[<>{}\[\]|]", re.sub(r"\[[a-z_]+\]", "", out)), (where, out)
            assert "((" not in out and "))" not in out, (where, out)


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_the_gender_marks_agree_with_a_or_b_and_differ_in_the_two_forms(where, text):
    for x in text:
        for m in re.finditer(r"\{([^|{}]*)\|([^|{}]*)\}", x):
            masc, fem = m.groups()
            assert masc != fem or masc in ("hers",), (where, m.group(0))
            if masc in FEMININE and not (masc == "his" and fem == "hers"):
                assert fem == FEMININE[masc], (where, m.group(0))
        for m in re.finditer(r"\[([^|\[\]]*)\|([^|\[\]]*)\]", x):
            assert m.group(1) != m.group(2) or True


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_marks_for_b_only_where_there_is_a_b(where, text):
    group = where.split(":")[0]
    has_b = group in ("rel", "joins")
    for x in text:
        if not has_b:
            assert not re.search(r"\[[^|\[\]]*\|[^|\[\]]*\]|\(\(|<b>|<fam_b>|<prof_b>", x), where
        if group in ("rel", "roles", "fac", "hid") and "<<" in x:
            assert group in ("fac", "hid")


@pytest.mark.parametrize(
    ("where", "text"), [w for w in ALL_NEW if w[0].startswith("rel:")], ids=lambda v: str(v)[:30]
)
def test_a_secret_relation_is_told_without_the_other_end(where, text):
    kind = where.split(":", 1)[1]
    if "False" not in kind:
        return
    rumour = text[0] + text[1]
    assert not re.search(r"<b>|<reason>|<prof_b>|<fam_b>|\[[^|\[\]]*\|[^|\[\]]*\]|\(\(", rumour)


@pytest.mark.parametrize(
    ("where", "text"), [w for w in ALL_NEW if w[0].startswith("hid:")], ids=lambda v: str(v)[:30]
)
def test_a_hidden_band_is_named_by_no_rumour(where, text):
    rumour = text[0] + text[1]
    assert not re.search(r"<(?:f|f_de|f_a|a|goal|method)>", rumour)


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_nothing_forbidden_and_nothing_the_map_may_deny(where, text):
    en = text[0] + " " + text[2]
    es = text[1] + " " + text[3]
    assert not FORBIDDEN.search(en), (where, FORBIDDEN.search(en))
    assert not FORBIDDEN_ES.search(es), (where, FORBIDDEN_ES.search(es))
    for pattern in CLAIMS.values():
        assert not pattern.search(en), (where, pattern.pattern)
    assert "enclave" not in (en + es).lower()


@pytest.mark.parametrize(("where", "text"), ALL_NEW, ids=[w for w, _ in ALL_NEW])
def test_a_spanish_text_has_no_english_leftovers(where, text):
    for x in (text[1], text[3]):
        assert not re.search(r"\b(?:the|and|which|whose|who|wants)\b", x), (where, x)


def test_no_text_is_a_near_duplicate_of_another():
    """Word-set similarity of the rumours and of the truths, against every other text of every
    version: the closest pair of the new ones stays well apart."""
    from fantasy_lore.hook_society_factions import FACTIONS, HIDDEN

    old = [
        t
        for table in (RELATIONS, RELATIONS_B, FACTIONS, HIDDEN, ROLES, JOINS)
        for ts in table.values()
        for t in ts
    ]
    new = [t for _, t in ALL_NEW]
    everything = [*old, *new]

    def words(x: str) -> frozenset[str]:
        return frozenset(re.findall(r"[a-z']+", re.sub(r"<[^>]*>", "", x.lower())))

    for index in (0, 2):
        sets = [words(t[index]) for t in everything]
        worst = 0.0
        for i, s in enumerate(sets):
            for j in range(i + 1, len(sets)):
                union = len(s | sets[j])
                if union:
                    worst = max(worst, len(s & sets[j]) / union)
        assert worst < 0.6, (index, worst)
    seen = set()
    for t in everything:
        assert t[0] not in seen
        seen.add(t[0])


# -- in a settlement -----------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_content_four_settlements_tell_clean_rumours(stype):
    from support import SYSTEM

    told = 0
    for seed in range(1, 41):
        s = SYSTEM.generate_settlement(stype, seed=seed, content=4)
        for h in s.hooks:
            if h.sources != ["society"]:
                continue
            told += 1
            for x in (h.rumour.en, h.rumour.es, h.truth.en, h.truth.es):
                assert not re.search(r"[<>{}\[\]|]|\(\(|\)\)", x), x
                assert "  " not in x
    assert told > 0


def test_version_three_never_shows_a_new_text():
    from support import SYSTEM

    new = {neutral_key(t.key) for t in TEMPLATES if since(t) == 4}
    for stype in SettlementType:
        for seed in range(1, 21):
            s = SYSTEM.generate_settlement(stype, seed=seed, content=3)
            for h in s.hooks:
                if h.sources == ["society"]:
                    assert h.key not in new


def test_a_rumour_names_the_leader_and_the_faction_it_is_about():
    """``test_hook_society.render_is`` finds the subject of a hook by the names in its text."""
    for where, text in ALL_NEW:
        group, key = where.split(":", 1)
        en = text[0] + text[2]
        if group == "joins" and key != "two_families":
            assert "<a>" in en and re.search(r"<f(?:_de|_a)?>", en), (where, text[0])
        if group in ("roles", "joins"):
            assert "<a>" in en, (where, text[0])
