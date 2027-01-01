"""Society, step 1: names, texts, Spanish agreement, constraints, secrets and the lore."""

import json
import re

import pytest
from support import generate as gen
from support import hide_festival_secrets, hide_tells

from fantasy_lore import SettlementType
from fantasy_lore.cli import main
from fantasy_lore.enclave import _hide_factions, settlement_to_dict
from fantasy_lore.formatting import settlement_full, settlement_summary
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language
from fantasy_lore.places.stories import STORIES
from fantasy_lore.places.traits import TRAITS
from fantasy_lore.society import names as society_names
from fantasy_lore.society.build import agree
from fantasy_lore.society.constraints import CONSTRAINTS, constrained_texts
from fantasy_lore.society.family import ALONE_REASONS
from fantasy_lore.society.lore import people_section, secrets_section
from fantasy_lore.society.secrets import ROLE_SECRETS, SECRETS
from fantasy_lore.society.traits import ROLE_TRAITS
from fantasy_lore.society.traits import TRAITS as PERSON_TRAITS
from fantasy_lore.society.wants import MOTIVATIONS, ROLE_MOTIVATIONS

T = SettlementType
TAGS = ("ruler", "guard", "priest", "trader", "healer", "soldier")


# -- names -----------------------------------------------------------------------------------

KNOWN = {
    # names of well-known characters and people that a pool must not hold
    "gandalf", "frodo", "bilbo", "aragorn", "legolas", "gimli", "arwen", "elrond", "sauron",
    "geralt", "yennefer", "ciri", "triss", "jon", "arya", "sansa", "tyrion", "cersei", "daenerys",
    "merlin", "arthur", "lancelot", "zelda", "link", "ganon", "mario", "luigi", "harry", "hermione",
    "ron", "draco", "snape", "voldemort", "dumbledore", "luke", "leia", "yoda", "vader",
    "elminster", "drizzt", "raistlin", "caramon", "tanis", "eragon", "saphira", "dracula",
    "napoleon", "caesar", "cleopatra", "einstein", "newton", "darwin", "hitler", "stalin",
    "lincoln", "washington", "mozart", "bach", "beethoven", "cervantes", "picasso", "dali",
}  # fmt: skip
SHAPE = re.compile(r"^[A-Z][a-z]{3,10}$")


def test_the_name_pools_have_the_size_the_design_asks_for():
    assert len(society_names.FEMININE) >= 120
    assert len(society_names.MASCULINE) >= 120
    assert len(society_names.SURNAMES) >= 200


def test_names_are_unique_readable_and_not_from_fiction_or_offensive():
    pools = (
        society_names.FEMININE,
        society_names.MASCULINE,
        society_names.SURNAMES,
        society_names.FEMININE_14,
        society_names.MASCULINE_14,
        society_names.SURNAMES_14,
    )
    everything = [n for pool in pools for n in pool]
    assert len(everything) == len(set(everything)), "a name in two pools or twice in one"
    for name in everything:
        assert SHAPE.match(name), name
        low = name.lower()
        assert low not in KNOWN, name
        assert not any(bad in low for bad in ("w", "th", "sh", "ph", "gh", "ck", "kn")), name
        assert not any(bad in low for bad in society_names.REJECTED), name


# -- the pools of text -----------------------------------------------------------------------


def test_the_pools_of_text_have_the_size_the_design_asks_for():
    assert len(PERSON_TRAITS) >= 60
    assert len(MOTIVATIONS) >= 40
    assert len(SECRETS) + sum(len(v) for v in ROLE_SECRETS.values()) >= 40
    for tag in TAGS:
        assert len(ROLE_TRAITS[tag]) >= 5, tag
        assert len(ROLE_MOTIVATIONS[tag]) >= 3, tag
        assert len(ROLE_SECRETS[tag]) >= 3, tag


def all_pairs():
    yield from PERSON_TRAITS
    yield from MOTIVATIONS
    yield from SECRETS
    for pools in (ROLE_TRAITS, ROLE_MOTIVATIONS, ROLE_SECRETS):
        for pool in pools.values():
            yield from pool
    for _, _, reason in ALONE_REASONS:
        yield reason.en, reason.es


def test_no_text_is_repeated_and_every_pair_has_both_languages():
    for pools in (
        [PERSON_TRAITS, *ROLE_TRAITS.values()],
        [MOTIVATIONS, *ROLE_MOTIVATIONS.values()],
        [SECRETS, *ROLE_SECRETS.values()],
    ):
        texts = [en for pool in pools for en, _ in pool]
        assert len(texts) == len(set(texts))
        spanish = [es for pool in pools for _, es in pool]
        assert len(spanish) == len(set(spanish))
    for en, es in all_pairs():
        assert en.strip() and es.strip() and en != es


@pytest.mark.parametrize("gender", ["f", "m"])
def test_every_pair_renders_in_both_genders_without_marks_left(gender):
    for en, es in all_pairs():
        for text in (agree(en, gender), agree(es, gender)):
            assert not re.search(r"[{}|<>]", text), (text, gender)
            assert text == text.strip() and "  " not in text


def test_the_marks_pick_the_form_of_the_gender():
    assert agree("vive {solo|sola}", "f") == "vive sola"
    assert agree("vive {solo|sola}", "m") == "vive solo"
    assert agree("{his|her} way", "f") == "her way"


FAMILY_EN = re.compile(
    r"\b(spouse|wife|husband|widow\w*|children|family|families|mother|father|parents?|"
    r"brothers?|sisters?|siblings?|sons?|daughters?|grand\w+)\b",
    re.I,
)
FAMILY_ES = re.compile(
    r"\b(hijos?|hijas?|familia\w*|madre|padre|padres|hermanos?|hermanas?|esposa|esposo|"
    r"marido|viud[ao]|cónyuge|abuel[ao]s?|nietos?|enviud\w+)\b",
    re.I,
)


def speaks_of_family(en: str, es: str) -> bool:
    return bool(FAMILY_EN.search(en) or FAMILY_ES.search(es))


def test_the_texts_of_a_person_say_nothing_of_the_family():
    """The household is data; a text about "my children" could contradict it."""
    for en, es in all_pairs():
        if (en, es) in [(r.en, r.es) for _, _, r in ALONE_REASONS]:
            continue
        assert not speaks_of_family(en, es), (en, es)


def test_the_alone_reasons_that_speak_of_family_are_the_only_ones_and_fit_the_age():
    speaking = [
        (age, r.en) for age, _, r in ALONE_REASONS if "spouse" in r.en or "children" in r.en
    ]
    assert speaking, "the reasons mention a spouse or children"
    assert all(age >= 34 for age, _ in speaking)


def test_a_person_who_lives_alone_has_texts_that_do_not_speak_of_family(pool_for_people):
    seen = 0
    for s in pool_for_people:
        for f in s.society.families:
            if len(f.members) == 1:
                seen += 1
                p = next(x for x in s.society.people if x.family == f.id)
                for text in (p.trait, p.motivation, p.secret):
                    assert not speaks_of_family(text.en, text.es), (s.seed, text.en)
    assert seen > 10


@pytest.fixture(scope="module")
def pool_for_people():
    return [gen(stype, seed) for stype in T for seed in range(1, 61)]


def test_nothing_repeats_in_a_settlement_while_the_pool_has_more(pool_for_people):
    for s in pool_for_people:
        people = s.society.people
        for what in ("trait", "motivation", "secret"):
            texts = [getattr(p, what).en for p in people]
            assert len(texts) == len(set(texts)), (s.settlement_type, s.seed, what)


def test_every_person_has_the_three_texts_resolved_in_both_languages(pool_for_people):
    for s in pool_for_people:
        for p in s.society.people:
            for what in (p.trait, p.motivation, p.secret, p.profession):
                for text in (what.en, what.es):
                    assert text and not re.search(r"[{}|<>]", text), (p.id, text)


# -- the stories of the places ---------------------------------------------------------------

# Texts with a word of family that are about somebody else (a past keeper, a guest, the
# town): they say nothing about the household of whoever runs the place today.
OTHER_PEOPLE = [
    ("tavern", "story", "The tavern keeper's grandmother is"),
    ("smith", "story", "The smith's grandfather once forge"),
    ("smith", "story", "A clumsy apprentice once dropped a"),
    ("healer", "story", "The keeper's mother refused to cha"),
    ("healer", "story", "A child brought in barely breathin"),
    ("healer", "story", "The keeper's apprentice once mixed"),
    ("temple", "story", "A vow made here by two quarrelling"),
    ("temple", "story", "The priest's robe is patched with"),
    ("temple", "story", "A thief once hid in the rafters ov"),
    ("shrine", "story", "Its first keeper was a child who s"),
    ("shrine", "story", "A feud between two families was en"),
    ("grove", "story", "A lost child once wandered in at d"),
    ("scribe", "story", "A will drafted here once contained"),
    ("scribe", "story", "An apprentice once copied a map so"),
    ("library", "story", "A child once hid in the stacks for"),
    ("mage", "story", "A child's lost tooth was turned in"),
    ("travel", "story", "The first of its guides was a chil"),
    ("food", "story", "A feud between two families was re"),
    ("food", "story", "A child's bet that she could eat m"),
    ("stores", "story", "The first quartermaster is said to"),
    ("craft", "story", "A rival once tried to hire away th"),
    ("craft", "story", "An old bench in the corner is said"),
    ("smith", "trait", "An anvil older than the building s"),
    ("smith", "trait", "The apprentice sweeps the same pat"),
    ("shrine", "trait", "A carved face, worn almost smooth"),
    ("grove", "trait", "Strips of cloth hang from the low"),
    ("stables", "trait", "The ostler knows each animal by it"),
]
FAMILY_CUE = re.compile(
    r"\b(owners|family|families|children|child|daughters?|sons?|spouse|wife|husband|household|"
    r"mother|father|brothers?|sisters?|widow\w*|heirs?|parents?|siblings?|grand\w+|"
    r"apprentices?|alone)\b"
)


def test_every_story_or_trait_that_speaks_of_a_household_is_constrained_or_accounted_for():
    for texts, kind in ((STORIES, "story"), (TRAITS, "trait")):
        for family, pool in texts.items():
            for en, _es in pool:
                if not FAMILY_CUE.search(en):
                    continue
                keyed = any(
                    f == family and k == kind and en.startswith(start)
                    for (f, k, start) in CONSTRAINTS
                )
                listed = any(
                    f == family and k == kind and en.startswith(start)
                    for (f, k, start) in OTHER_PEOPLE
                )
                assert keyed or listed, (family, kind, en)


def test_every_constraint_matches_exactly_one_text():
    for (family, kind, start), _flag in CONSTRAINTS.items():
        pool = (STORIES if kind == "story" else TRAITS)[family]
        assert sum(en.startswith(start) for en, _ in pool) == 1, (family, start)
    assert len(constrained_texts()) == len(CONSTRAINTS)


GENDERED_ES = re.compile(
    r"\b(tabernero|tabernera|posadero|posadera|herrero|herrera|curandero|curandera|"
    r"boticario|boticaria|hechicero|hechicera|banquero|banquera|bibliotecario|bibliotecaria|"
    r"cocinero|cocinera|mesonero|mesonera|encargado|encargada|propietario|propietaria|"
    r"sacerdote|sacerdotisa|cervecero|cervecera|panadero|panadera|tendero|tendera)\b",
    re.I,
)
PAST_ES = re.compile(
    r"(primer[ao]?s? (dueñ[ao]|encargad[ao]|bibliotecari[ao]|escriba)|de dueño a dueño|"
    r"los dueños|su antiguo dueño)",
    re.I,
)


def test_the_spanish_of_the_places_never_names_the_keeper_with_a_gendered_noun():
    for texts in (STORIES, TRAITS):
        for pool in texts.values():
            for _en, es in pool:
                es = PAST_ES.sub("", es)
                assert not GENDERED_ES.search(es), es
                assert not re.search(r"\b(el|la) (dueñ[oa]|encargad[oa])\b", es), es


# -- the lore and the secrets ----------------------------------------------------------------


def secret_texts(s):
    return [(p.secret.en, p.secret.es) for p in s.society.people]


@pytest.mark.parametrize("stype", list(T))
def test_the_people_follow_the_places_and_come_before_the_rumours(stype):
    for seed in (3, 7, 42):
        s = gen(stype, seed)
        for language, heading, places, rumours in (
            (Language.EN, "PEOPLE:", "NOTABLE PLACES:", "RUMOURS:"),
            (Language.ES, "GENTE:", "LUGARES DESTACADOS:", "RUMORES:"),
        ):
            lore = s.lore.get(language)
            assert heading in lore, (stype, seed)
            assert lore.index(places) < lore.index(heading) < lore.index(rumours)
            for person in s.society.people:
                assert person.name in lore
            assert people_section(s, language) in lore


@pytest.mark.parametrize("stype", list(T))
def test_a_secret_is_never_in_the_lore_nor_in_the_full_report(stype):
    for seed in (3, 7, 42):
        s = gen(stype, seed)
        for language in Language:
            for text in (s.lore.get(language), settlement_full(s, language)):
                for en, es in secret_texts(s):
                    assert (en if language is Language.EN else es) not in text
            assert "SECRETS:" not in s.lore.get(language)
            assert "SECRETOS:" not in s.lore.get(language)


@pytest.mark.parametrize("stype", list(T))
def test_the_secrets_are_in_the_game_master_section_by_name(stype):
    s = gen(stype, 7)
    for language, master, heading in (
        (Language.EN, "FOR THE GAME MASTER", "SECRETS:"),
        (Language.ES, "PARA EL MÁSTER", "SECRETOS:"),
    ):
        text = lore_text(s, language)
        assert master in text and heading in text
        assert text.index(master) < text.index(heading)
        # after the truths of the rumours
        for hook in s.hooks:
            assert text.index(hook.truth.get(language)) < text.index(heading)
        block = secrets_section(s, language)
        assert block in text
        for p in s.society.people:
            assert f"- {p.name} (" in block
            secret = p.secret.get(language)
            assert secret[:1].upper() + secret[1:] in block
        assert heading not in lore_text(s, language, players=True)
        for p in s.society.people:
            assert p.secret.get(language) not in lore_text(s, language, players=True)


def _cli(capsys, *args):
    assert main(["generate", *args]) == 0
    return capsys.readouterr().out


@pytest.mark.parametrize("stype", list(T))
@pytest.mark.parametrize("fmt", ["lore", "full", "json"])
@pytest.mark.parametrize("lang", ["en", "es", "both"])
def test_players_leaves_no_secret_in_any_format(capsys, stype, fmt, lang):
    base = ["--type", stype.value, "--seed", "42", "--format", fmt, "--lang", lang]
    s = gen(stype, 42)
    master = _cli(capsys, *base)
    players = _cli(capsys, *base, "--players")
    shown = list(Language) if fmt == "json" or lang == "both" else [Language(lang)]
    for p in s.society.people:
        for language in shown:
            secret = p.secret.get(language)
            told = secret if fmt == "json" else secret[:1].upper() + secret[1:]
            assert told in master
            assert secret not in players
        # the secret is in no other language either
        assert p.secret.en not in players and p.secret.es not in players
    if fmt == "json":
        assert '"secret"' in master and '"secret"' not in players
    assert "SECRETS:" not in players and "SECRETOS:" not in players
    # the people themselves are still there
    assert all(p.name in players for p in s.society.people)


def test_the_secrets_are_in_the_master_copy_of_the_lore_and_the_json(capsys):
    s = gen(T.VILLAGE, 7)
    master = _cli(capsys, "--type", "village", "--seed", "7", "--format", "lore", "--lang", "both")
    for p in s.society.people:
        assert p.secret.en[:1].upper() + p.secret.en[1:] in master
        assert p.secret.es[:1].upper() + p.secret.es[1:] in master


def test_a_batch_follows_players_too(capsys):
    out = _cli(capsys, "--type", "city", "--seed", "5", "-n", "3", "-f", "json")
    batch = json.loads(out)
    assert all("secret" in p for entry in batch for p in entry["society"]["people"])
    out = _cli(capsys, "--type", "city", "--seed", "5", "-n", "3", "-f", "json", "--players")
    batch = json.loads(out)
    assert batch and all(
        "secret" not in p and "name" in p for entry in batch for p in entry["society"]["people"]
    )
    for fmt in ("lore", "full"):
        text = _cli(capsys, "--type", "city", "--seed", "5", "-n", "3", "-f", fmt, "--players")
        for k in range(3):
            s = gen(T.CITY, 5 + k)
            assert all(p.secret.en not in text for p in s.society.people)


def test_the_json_players_copy_is_the_full_json_without_the_secrets():
    s = gen(T.CITY, 3)
    full = settlement_to_dict(s)
    players = settlement_to_dict(s, players=True)
    for p in full["society"]["people"]:
        assert p["secret"]["en"] and p["secret"]["es"]
        del p["secret"]
    for hook in full["hooks"]:
        del hook["truth"]
    _hide_factions(full["society"])
    hide_festival_secrets(full)
    hide_tells(full, s)
    assert players == full
    json.dumps(players)


def test_the_summary_and_the_full_report_list_people_and_families_without_secrets():
    for stype in T:
        s = gen(stype, 42)
        for language, people, families in (
            (Language.EN, "PEOPLE", "FAMILIES"),
            (Language.ES, "GENTE", "FAMILIAS"),
        ):
            full = settlement_full(s, language)
            assert people in full and families in full
            for f in s.society.families:
                assert f.surname in full
            summary = settlement_summary(s, language)
            assert all(p.secret.get(language) not in summary for p in s.society.people)


def test_the_society_is_in_the_json_with_the_documented_fields():
    data = settlement_to_dict(gen(T.CITY, 42))
    person = data["society"]["people"][0]
    assert {
        "id", "name", "gender", "age", "family", "profession", "role", "trait", "motivation",
        "secret", "district", "place",
    } <= set(person)  # fmt: skip
    family = data["society"]["families"][0]
    assert {"id", "surname", "standing", "head", "members", "district", "note"} <= set(family)
    assert {"name", "gender", "age", "kinship", "person"} <= set(family["members"][0])


# -- the rumours that a key character could contradict ---------------------------------------


def _family_rules(s):
    return any(h.key == "leader_family" for h in s.hooks)


@pytest.mark.parametrize("part", range(3))  # the seeds 1..399, dealt in three to spread the work
@pytest.mark.parametrize("stype", list(T))
def test_with_a_family_that_rules_the_ruler_has_an_adult_heir_and_is_not_young(stype, part):
    for seed in range(1, 400)[part::3]:
        s = gen(stype, seed)
        if not _family_rules(s):
            continue
        ruler = next(p for p in s.society.people if p.role in ("ruler", "councillor"))
        family = next(f for f in s.society.families if f.id == ruler.family)
        assert ruler.age >= 40
        assert (
            any(m.kinship == "child" and m.age >= 18 for m in family.members)
            or len(family.members) > 1
        )


def test_a_family_that_rules_is_found_in_at_least_three_settlements():
    seen = 0
    for stype in T:
        for seed in range(1, 400):
            seen += _family_rules(gen(stype, seed))
            if seen >= 3:
                return
    raise AssertionError(seen)


def test_a_reading_role_never_has_the_illiterate_secret():
    seen = 0
    for stype in T:
        for seed in range(1, 120):
            s = gen(stype, seed)
            for p in s.society.people:
                seen += 1
                if p.role in ("ruler", "councillor", "law", "officer", "worship"):
                    assert "never learned to read" not in p.secret.en, (stype, seed)
    assert seen > 1000


def _nobody_sees_the_ruler(s):
    return any(h.key == "leader_crown" for h in s.hooks)


@pytest.mark.parametrize("stype", list(T))
def test_a_ruler_nobody_sees_has_no_public_habits(stype):
    for seed in range(1, 400):
        s = gen(stype, seed)
        if not _nobody_sees_the_ruler(s):
            continue
        for p in s.society.people:
            if p.role == "ruler":
                assert "receives petitioners standing" not in p.trait.en
                assert "goes out alone at dawn" not in p.trait.en


def test_a_ruler_nobody_sees_is_found_in_at_least_three_settlements():
    seen = 0
    for stype in T:
        for seed in range(1, 400):
            seen += _nobody_sees_the_ruler(gen(stype, seed))
            if seen >= 3:
                return
    raise AssertionError(seen)
