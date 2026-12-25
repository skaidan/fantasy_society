"""The traits, wants and secrets of content versions 2 and 3: size, order and the rules of each text.

The options are written in ``society_traits_2``, ``society_wants_2`` and ``society_secrets_2``
(version 2) and in the same modules ending in ``_3`` (version 3). Versions 1 and 2 are untouched
(their counts and their order are pinned here); every option of versions 2 and 3 is
held to the rules that the code and the design put on a text of a person:

* a trait is a verb phrase in the third person, a want an infinitive phrase and a secret a verb
  phrase, in English and in Spanish (the English is what other code reads);
* nothing about age, family, wealth, the place or the settlement, no modern word, no real-world
  group, nothing sexual or cruel;
* nothing that reads or writes in a trait or a want (a person with the secret "has never learned
  to read well" must not contradict it), and never the secret itself;
* the words that other code reads keep their markers: grief, an illness or a silence carry the
  words of ``relation_render.FORBIDDEN``, a hidden past carries the words of ``world_ties``, a
  creditor carries "bought up the debts";
* no near-duplicate of another option, of version 1 or of version 2.
"""

import re
from collections import Counter

import pytest
from support import SYSTEM
from support import generate as gen

from fantasy_lore import SettlementType, content
from fantasy_lore.content import since
from fantasy_lore.relation_render import FORBIDDEN
from fantasy_lore.society import ILLITERATE, UNSEEN_RULER, agree
from fantasy_lore.society_traits import ROLE_TRAITS, TRAITS
from fantasy_lore.society_wants import MOTIVATIONS, ROLE_MOTIVATIONS, ROLE_SECRETS, SECRETS

TAGS = ("ruler", "guard", "priest", "trader", "healer", "soldier")
V1_COUNTS = {"traits": 61, "wants": 40, "secrets": 39}
V1_ROLE = {"traits": 6, "wants": 5, "secrets": 5}
# what content 2 added (pinned: version 2 is released and does not move)
V2_COUNTS = {"traits": 385, "wants": 292, "secrets": 311}
V2_ROLE = {
    "traits": dict.fromkeys(TAGS, 25),
    "wants": {"ruler": 23, "guard": 25, "priest": 21, "trader": 21, "healer": 21, "soldier": 21},
    "secrets": {"ruler": 21, "guard": 21, "priest": 21, "trader": 21, "healer": 20, "soldier": 21},
}

POOLS: dict[str, tuple[list, dict]] = {
    "traits": (TRAITS, ROLE_TRAITS),
    "wants": (MOTIVATIONS, ROLE_MOTIVATIONS),
    "secrets": (SECRETS, ROLE_SECRETS),
}


def new_options(kind: str, general: bool = True, roles: bool = True) -> list[tuple[str, str]]:
    """The options of versions 2 and 3 of a kind, as (English, Spanish)."""
    general_pool, by_role = POOLS[kind]
    pools = ([general_pool] if general else []) + (list(by_role.values()) if roles else [])
    return [(o[0], o[1]) for pool in pools for o in pool if since(o) > 1]


def everything() -> list[tuple[str, str, str]]:
    return [(kind, en, es) for kind in POOLS for en, es in new_options(kind)]


# -- size and order ------------------------------------------------------------------------------


def test_the_content_version_is_at_least_nine_and_versions_one_and_two_are_where_they_were():
    assert content.CONTENT_VERSION >= 9
    for kind, (general, by_role) in POOLS.items():
        assert len([o for o in general if since(o) == 1]) == V1_COUNTS[kind]
        assert len([o for o in general if since(o) == 2]) == V2_COUNTS[kind]
        for tag in TAGS:
            assert len([o for o in by_role[tag] if since(o) == 1]) == V1_ROLE[kind], (kind, tag)
            assert len([o for o in by_role[tag] if since(o) == 2]) == V2_ROLE[kind][tag], (
                kind,
                tag,
            )
        for pool in (general, *by_role.values()):  # append only: what a version sees is a prefix
            versions = [since(o) for o in pool]
            assert versions == sorted(versions)
            assert set(versions) <= {1, 2, 3}


def test_the_pools_reach_the_targets_of_the_design():
    """docs/LORE_VARIANTS.md section 5: general options, and for each role that has a list."""
    targets = {"traits": (1250, 60), "wants": (950, 55), "secrets": (950, 54)}
    for kind, (general_target, role_target) in targets.items():
        general, by_role = POOLS[kind]
        assert len(general) >= general_target, kind
        for tag in TAGS:
            assert len(by_role[tag]) >= role_target, (kind, tag)


def test_content_one_sees_exactly_the_old_pools():
    for kind, (general, by_role) in POOLS.items():
        assert len(content.visible(general, 1)) == V1_COUNTS[kind]
        for tag in TAGS:
            assert len(content.visible(by_role[tag], 1)) == V1_ROLE[kind]


def test_content_two_sees_exactly_the_pools_of_version_two():
    for kind, (general, by_role) in POOLS.items():
        assert len(content.visible(general, 2)) == V1_COUNTS[kind] + V2_COUNTS[kind]
        for tag in TAGS:
            assert len(content.visible(by_role[tag], 2)) == V1_ROLE[kind] + V2_ROLE[kind][tag]


def test_a_line_of_the_blocks_is_one_pair_and_both_languages_differ():
    for kind, en, es in everything():
        assert en.strip() == en and es.strip() == es
        assert en and es and en != es, (kind, en)
        assert "||" not in en + es


# -- shape of each kind of text --------------------------------------------------------------------

IRREGULAR_START = {
    "never",
    "always",
    "still",
    "only",
    "often",
    "sometimes",
    "quietly",
    "secretly",
    "cannot",
    "will",
    "can",
    "would",
    "once",
    "has",
}
VERB_S = re.compile(r"^[a-z']+s$")  # speaks, laughs, has, does, goes, is
NOT_VERBS_IN_S = {"always", "perhaps", "less", "nobody", "sometimes", "this", "his", "as", "us"}
# infinitives ("wants to <this>") of English that end in an s
INFINITIVE_S = {
    "pass",
    "press",
    "dress",
    "cross",
    "miss",
    "bless",
    "possess",
    "discuss",
    "guess",
    "confess",
}
SPANISH_INFINITIVE = re.compile(r"^[a-záéíóúñü]*(ar|er|ir|ír|ér)(se|l[aeo]s?)?$")


def show(items) -> str:
    return "\n" + "\n".join(map(str, items))


def first_word(text: str) -> str:
    return re.sub(r"\{[^}]*\}", "", text).split()[0].lower().strip("\"'«»,")


# a secret may be told in the past ("once forged a signature"), as those of version 1 are
PAST = {
    "gave", "took", "saw", "left", "let", "lost", "kept", "broke", "swore", "told", "sold", "found",
    "brought", "bought", "met", "held", "was", "had", "did", "tore", "spoke", "stood", "paid", "hid",
    "cast", "stole", "chose", "began", "knew", "overheard", "set", "wrote", "made", "ran", "sent",
    "rewrote", "learned", "carried", "lent", "beat", "dragged", "dreamed", "lied", "fenced", "quarrelled",
}  # fmt: skip


def test_a_trait_and_a_secret_start_with_a_verb_in_the_third_person():
    bad = []
    for kind in ("traits", "secrets"):
        for en, es in new_options(kind):
            word = first_word(en)
            present = word in IRREGULAR_START or (VERB_S.match(word) and word not in NOT_VERBS_IN_S)
            past = kind == "secrets" and (word in PAST or word.endswith("ed"))
            if not (present or past):
                bad.append((kind, en))
            if SPANISH_INFINITIVE.match(first_word(es)):
                bad.append((kind, es))
    assert not bad, show(bad)


def test_a_want_starts_with_an_infinitive_in_both_languages():
    bad = []
    for en, es in new_options("wants"):
        word = first_word(en)
        if word == "to" or (VERB_S.match(word) and word not in INFINITIVE_S):
            bad.append(en)
        spanish = re.sub(r"^(no|nunca) ", "", re.sub(r"\{[^}]*\}", "", es).strip())
        if not SPANISH_INFINITIVE.match(first_word(spanish)):
            bad.append(es)
    assert not bad, show(bad)


def test_no_option_is_a_sentence_of_its_own_or_too_long():
    bad = []
    for kind, en, es in everything():
        if en.endswith(".") or es.endswith(".") or ". " in en + es:
            bad.append((kind, "full stop", en))
        if len(en) > 175 or len(es) > 210 or len(en) < 18:
            bad.append((kind, "length", len(en), len(es), en))
        if not (en[0].islower() and es[0].lower() == es[0]):
            bad.append((kind, "capital", en))
    assert not bad, show(bad)


def test_every_option_agrees_in_both_genders_and_its_marks_match():
    mark = re.compile(r"\{([^|{}]*)\|([^|{}]*)\}")
    for kind, en, es in everything():
        assert len(mark.findall(en)) >= 0
        for gender in ("m", "f"):
            for text in (agree(en, gender), agree(es, gender)):
                assert not re.search(r"[{}|<>]", text), text
        # English pronouns of the person are always marked
        bare = mark.sub("", en)
        assert not re.search(r"\b(he|she|him|his|hers?|himself|herself)\b", bare), (kind, en)
        assert agree(en, "m") != agree(en, "f") or not mark.search(en)


# -- what a text may not say -------------------------------------------------------------------------

WORDS = {
    "the place or the settlement": r"town|towns|village|villages|city|cities|hamlet|castle|"
    r"fortress|harbou?r|tavern|taverns|inn|inns|market|markets|district|barracks|garrison|"
    r"settlement|burg|capital",
    "a form of government": r"mayor|king|queen|crown|throne|sheriff|council|councillors?",
    "age": r"child|children|kids?|boy|girl|teen\w*|infant|baby|toddler|elderly|aged|retire\w*|"
    r"youth|young|youngster|adolescen\w*",
    "wealth": r"rich|richest|wealthy|poor|poorer|poorest|penniless|destitute|impoverished",
    "a modern thing": r"okay|ok|phone|police\w*|boss|hobby|hobbies|stress\w*|internet|electric\w*|"
    r"battery|engine|bus|car|cars|plastic|radio|camera|weekend|holiday|holidays|"
    r"vacation|coffee|tobacco|cigar\w*|potato\w*|tomato\w*|maize|chocolate|umbrellas?|"
    r"pocket watch|computer|motor\w*|factory|factories|machine\w*",
    "a real-world group": r"church|churches|christ\w*|jews?|jewish|muslim\w*|islam\w*|catholic\w*|pope|"
    r"bible|saints?|roman\w*|vikings?|gypsy|gypsies|arabs?|chinese|african\w*|european\w*|"
    r"french|german\w*|spanish|indian\w*|nazi\w*|crusad\w*",
    "something sexual": r"sex\w*|naked|nude|lust\w*|erotic|rape\w*|seduc\w*|brothel\w*|whore\w*|"
    r"prostitut\w*|orgy|breasts?",
    "something cruel": r"tortur\w*|mutilat\w*|massacre\w*|slaughter\w*|behead\w*|execut\w*|"
    r"hanging|hanged|gut|guts|disembowel\w*|bleed\w*|flay\w*",
    "an insult": r"idiots?|morons?|cripples?|savages?|barbarians?|midgets?|retard\w*|lunatics?|"
    r"fat|ugly|stupid|slut\w*",
}
# secrets may say that a good or a place is somebody else's; a hidden past may be elsewhere
SECRETS_MAY_SAY = {"wealth", "a form of government"}


@pytest.mark.parametrize("what", sorted(WORDS))
def test_no_new_text_says(what):
    pattern = re.compile(rf"\b({WORDS[what]})\b", re.I)
    bad = [
        (kind, en)
        for kind, en, _es in everything()
        if not (kind == "secrets" and what in SECRETS_MAY_SAY)
        and pattern.search(re.sub(r"\{[^}]*\}", "", en))
    ]
    assert not bad, show(bad)


SPANISH_WORDS = re.compile(
    r"\b(ciudad|pueblo|aldea|castillo|fortaleza|taberna|posada|mercado|distrito|cuartel|"
    r"guarnición|murallas?|alcalde|rey|reina|corona|trono|niños?|niñas?|jóvenes?|"
    r"cristian\w+|judí\w+|musulm\w+|iglesia|santos?|sexo|desnud\w+)\b",
    re.I,
)


def test_no_new_spanish_text_says_what_the_english_may_not():
    bad = [
        (kind, es)
        for kind, _en, es in everything()
        if SPANISH_WORDS.search(re.sub(r"\{[^}]*\}", "", es))
    ]
    assert not bad, show(bad)


LITERACY = re.compile(
    r"\b(read|reads|reading|readers?|write|writes|writing|written|wrote|ink|letters?|books?|"
    r"ledgers?|pages?|quills?|pens?|scrolls?|notebooks?|diary|journals?|papers?|script|poems?|"
    r"manuscripts?|signs?|signed|signatures?|seals?|sealed|documents?|records?|inscriptions?|"
    r"accounts?|library|alphabet|spell(ing)?|maps?)\b",
    re.I,
)
LITERACY_ES = re.compile(
    r"\b(lee|leer|lectura|escrib\w+|libros?|tinta|páginas?|"
    r"cuaderno|diario|firma\w*|sello|documento\w*|registro\w*|mapas?)\b",
    re.I,
)


def test_a_trait_or_a_want_never_reads_or_writes():
    """A person with the secret "has never learned to read well" would be contradicted."""
    bad = []
    for kind in ("traits", "wants"):
        for en, es in new_options(kind):
            if LITERACY.search(re.sub(r"\{[^}]*\}", "", en)) or LITERACY_ES.search(
                re.sub(r"\{[^}]*\}", "", es)
            ):
                bad.append((kind, en))
    assert not bad, show(bad)


def test_no_new_secret_is_the_illiterate_secret_or_means_it():
    means = re.compile(
        r"(never|cannot|can't|unable|not).{0,25}(learn\w*|know|able).{0,12}(read|write)|illiterate",
        re.I,
    )
    for en, _es in new_options("secrets"):
        assert ILLITERATE not in en and not means.search(en), en


def test_no_trait_or_want_names_a_death_or_an_illness_of_the_person():
    pattern = re.compile(
        r"\b(dead|died|dies|dying|death|deaths|grave|graves|burial|funerals?|corpses?|"
        r"ghosts?|mourn\w*|widow\w*|killed|kills?|murder\w*|slain|illness\w*|diseases?|plague|"
        r"fevers?|cough\w*|consumption|ailments?|ailing|infirm\w*|wasting)\b",
        re.I,
    )
    bad = [(k, en) for k in ("traits", "wants") for en, _ in new_options(k) if pattern.search(en)]
    assert not bad, show(bad)


# -- the markers that other code reads -----------------------------------------------------------------

LOVE = FORBIDDEN["love"]
SECRECY = FORBIDDEN["shared_secret"]


def test_a_secret_about_grief_or_an_illness_carries_the_words_that_rule_out_a_love_bond():
    """``allows("love")`` reads these words: a person who hides an illness or a grief is not
    given a lover by the relations and ties."""
    concept = re.compile(
        r"\b(dead|died|dies|dying|death|deaths|grave|graves|burial|funerals?|corpses?|"
        r"ghosts?|mourn\w*|killed|murder\w*|slain|illness|diseases?|plague|fevers?|cough\w*|"
        r"consumption|ailments?|ailing|infirm\w*|wasting)\b",
        re.I,
    )
    found = [en for en, _es in new_options("secrets") if concept.search(en)]
    assert not [en for en in found if not any(w in en for w in LOVE)], show(found)
    assert len(found) >= 10


def test_a_secret_that_is_kept_from_everybody_carries_the_words_of_a_shared_secret():
    """``allows("shared_secret")`` reads these words: a person who tells nobody is not given a
    secret to share."""
    concept = re.compile(
        r"\b(told|tells?|confided|confides|admitted|revealed|reveals?)\b.{0,30}"
        r"\b(nobody|anyone|anybody|no one|a soul)\b",
        re.I,
    )
    found = [en for en, _es in new_options("secrets") if concept.search(en)]
    assert not [en for en in found if not any(w in en for w in SECRECY)], show(found)
    assert len(found) >= 8


def test_a_creditor_carries_the_words_that_rule_out_a_debt_with_a_source():
    concept = re.compile(
        r"\b(lends?|lending|collects?|collecting|calls? in|buys? up|bought up|holds? a debt)\b.{0,70}"
        r"\b(money|debts?|loans?|mortgages?)\b",
        re.I,
    )
    found = [en for en, _es in new_options("secrets") if concept.search(en)]
    assert not [en for en in found if "bought up the debts" not in en], show(found)
    assert len(found) >= 3
    owing = [
        en for k in ("wants", "traits") for en, _ in new_options(k) if re.search(r"\bowing\b", en)
    ]
    assert not [en for en in owing if "without owing a favour" not in en], show(owing)


def test_a_hidden_past_carries_the_words_that_rule_out_old_friends_and_kin():
    """``world_ties`` reads "was somebody else in another place": such a person has no cousin
    and no old friend in the next town."""
    marker = "was somebody else in another place"
    concept = re.compile(
        r"\b(false name|another name|assumed name|new name|alias|new identity|disguis\w+|"
        r"pretends? to be|impersonat\w+|former life|old life|another life|new life)\b",
        re.I,
    )
    marked = [en for en, _ in new_options("secrets") if marker in en]
    assert len(marked) >= 20
    assert all(en.startswith(marker) for en in marked)
    named = [en for en, _es in new_options("secrets") if concept.search(en)]
    assert not [en for en in named if marker not in en], show(named)


def test_a_ruler_nobody_sees_is_never_given_a_public_habit():
    """The hook ``leader_crown`` forbids the habits of ``UNSEEN_RULER``; a ruler (and the general
    traits that a ruler may draw) must not show in public in other words either."""
    public = re.compile(
        r"\b(petitioners?|in public|publicly|crowds?|audiences?|processions?|parade\w*|"
        r"speeches|rally|rallies)\b",
        re.I,
    )
    pool = [en for en, _ in new_options("traits")]
    assert not [en for en in pool if public.search(en)], show(pool)
    assert not any(en.startswith(prefix) for en in pool for prefix in UNSEEN_RULER)


# -- no near-duplicates ------------------------------------------------------------------------------

STOP = {"a", "an", "the", "of", "to", "and", "in", "on", "at", "for", "with", "is", "as", "it"}


def normal(text: str) -> str:
    text = re.sub(r"\{([^|{}]*)\|[^|{}]*\}", r"\1", text)
    return " ".join(re.findall(r"[a-záéíóúñü]+", text.lower()))


def words(text: str) -> frozenset[str]:
    return frozenset(w for w in normal(text).split() if w not in STOP)


def closest_pairs(texts: list[str], limit: int = 5) -> list[tuple[float, str, str]]:
    """The most alike pairs by the share of words they have in common (Jaccard)."""
    sets = [words(t) for t in texts]
    index: dict[str, list[int]] = {}
    for i, s in enumerate(sets):
        for w in s:
            index.setdefault(w, []).append(i)
    best: list[tuple[float, str, str]] = []
    for i, s in enumerate(sets):
        seen: Counter[int] = Counter()
        for w in s:
            if len(index[w]) > 60:  # a very common word says nothing
                continue
            for j in index[w]:
                if j > i:
                    seen[j] += 1
        for j, shared in seen.items():
            score = shared / len(s | sets[j])
            if score >= 0.4:
                best.append((score, texts[i], texts[j]))
    return sorted(best, reverse=True)[:limit]


@pytest.mark.parametrize("kind", sorted(POOLS))
def test_no_option_repeats_another_one_in_english_or_in_spanish(kind):
    general, by_role = POOLS[kind]
    options = [(o[0], o[1]) for pool in (general, *by_role.values()) for o in pool]
    for column in (0, 1):
        counted = Counter(normal(o[column]) for o in options)
        assert [t for t, n in counted.items() if n > 1] == []


@pytest.mark.parametrize("kind", sorted(POOLS))
def test_no_option_is_almost_the_same_as_another(kind):
    """The closest pairs share at most 60% of their words (version 1 included)."""
    general, by_role = POOLS[kind]
    texts = [o[0] for pool in (general, *by_role.values()) for o in pool]
    close = closest_pairs(texts, 3)
    assert not close or close[0][0] < 0.6, close


# -- the people of a settlement ---------------------------------------------------------------------------

FIELDS = {"traits": "trait", "wants": "motivation", "secrets": "secret"}


def rendered(kind: str, version: int) -> set[str]:
    """The English texts a person can have from the options added in ``version``."""
    general, by_role = POOLS[kind]
    return {
        agree(o[0], gender)
        for pool in (general, *by_role.values())
        for o in pool
        if since(o) == version
        for gender in "mf"
    }


@pytest.mark.parametrize("part", range(3))  # the seeds are dealt in three, to spread the work
@pytest.mark.parametrize("version", [1, 2])
@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_each_content_version_draws_only_the_texts_it_has(stype, version, part):
    one, two = ({k: rendered(k, v) for k in POOLS} for v in (1, 2))
    allowed = one if version == 1 else {k: one[k] | two[k] for k in POOLS}
    for seed in range(1, 120)[part::3]:
        people = SYSTEM.generate_settlement(stype, seed=seed, content=version).society.people
        for person in people:
            for kind, field in FIELDS.items():
                assert getattr(person, field).en in allowed[kind], (version, stype, seed, kind)


def test_content_three_draws_the_new_texts():
    shown = Counter()
    three = {k: rendered(k, 3) for k in POOLS}
    for seed in range(1, 120):
        for stype in SettlementType:
            for person in gen(stype, seed).society.people:
                for kind, field in FIELDS.items():
                    shown[kind] += getattr(person, field).en in three[kind]
        if len(shown) == len(FIELDS) and all(count > 400 for count in shown.values()):
            return  # every kind has enough: more settlements cannot lower the counts
    assert all(count > 400 for count in shown.values()), shown


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_a_reading_role_never_has_the_illiterate_secret(stype):
    for seed in range(1, 80):
        for person in gen(stype, seed).society.people:
            if person.role in ("ruler", "councillor", "law", "officer", "worship"):
                assert ILLITERATE not in person.secret.en


def test_there_are_more_than_five_hundred_people_to_check():
    seen = 0
    for seed in range(1, 80):
        for stype in SettlementType:
            seen += len(gen(stype, seed).society.people)
        if seen > 500:
            return
    raise AssertionError(seen)


def test_nobody_in_a_settlement_shares_a_text_with_somebody_else():
    for stype in SettlementType:
        for seed in range(1, 40):
            people = gen(stype, seed).society.people
            for field in FIELDS.values():
                texts = [getattr(p, field).en for p in people]
                assert len(set(texts)) == len(texts), (stype, seed, field)
