"""Content version 9: the frames of the people, the factions and the places follow the order of
each settlement, and there are many more of them.

Before version 9 a frame was chosen by position, so the first person of every settlement opened
the same way. From version 9 on the options are walked in an order that depends on the settlement
(its seed and name) and on the slot, with no random stream. Versions 1 to 8 are not touched.
"""

import re
from collections import Counter
from types import SimpleNamespace

import pytest
from support import SYSTEM

from fantasy_lore import SettlementType, content, faction_lore, places, society_lore
from fantasy_lore.content import counted, framed, framed_order, since, using_content, visible
from fantasy_lore.hooks import lore_text
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.models import NotablePlace
from fantasy_lore.society import agree

EN, ES = Language.EN, Language.ES

# (English list, Spanish list) of every counted frame
PAIRS = {
    "people.opening": (society_lore.OPENINGS_EN, society_lore.OPENINGS_ES),
    "people.trait": (society_lore.TRAIT_EN, society_lore.TRAIT_ES),
    "people.want": (society_lore.WANT_EN, society_lore.WANT_ES),
    "people.home": (society_lore.HOME_EN, society_lore.HOME_ES),
    "people.alone": (society_lore.ALONE_EN, society_lore.ALONE_ES),
    "factions.opening": (faction_lore.OPENINGS_EN, faction_lore.OPENINGS_ES),
    "factions.goal": (faction_lore.GOAL_EN, faction_lore.GOAL_ES),
    "factions.members": (faction_lore.MEMBERS_EN, faction_lore.MEMBERS_ES),
    "factions.members.one": (faction_lore.MEMBERS_ONE_EN, faction_lore.MEMBERS_ONE_ES),
    "places.opening": (places.OPENING_EN, places.OPENING_ES),
    "places.opening.named": (places.NAMED_OPENING_EN, places.NAMED_OPENING_ES),
    "places.where": (places.WHERE_EN, places.WHERE_ES),
    "places.stand": (places.STAND_EN, places.STAND_ES),
    "places.also": (places.ALSO_EN, places.ALSO_ES),
}
for _level in range(1, 6):
    PAIRS[f"factions.strength.{_level}"] = (
        faction_lore.STRENGTH_EN[_level],
        faction_lore.STRENGTH_ES[_level],
    )

MARKS = re.compile(r"[{}<>]")


def test_before_version_nine_the_helper_is_the_counted_frame():
    for lists in PAIRS.values():
        for options in lists:
            for version in range(1, 9):
                for number in range(40):
                    assert framed(options, number, "any key", version) == counted(
                        options, number, version
                    )
                assert framed_order(options, "any key", version) == list(visible(options, version))
    for orders in (society_lore.ORDERS, faction_lore.ORDERS):
        for version in range(1, 9):
            assert framed_order(orders, "k", version) == list(visible(orders, version))


def test_the_order_is_a_stable_function_of_the_key_and_uses_every_option_once():
    options = [f"option {i}" for i in range(12)]
    first = framed_order(options, "12345/Brenwick/people.opening", 9)
    assert first == framed_order(options, "12345/Brenwick/people.opening", 9)
    assert sorted(first) == sorted(options)
    assert first != framed_order(options, "12345/Brenwick/people.trait", 9)
    assert first != framed_order(options, "12346/Brenwick/people.opening", 9)
    # a fixed value: the order must not change from one release or machine to the next
    assert framed_order(["a", "b", "c", "d"], "pin", 9) == ["c", "b", "a", "d"]
    for number in range(40):  # neighbours never repeat until the list is used up
        window = [framed(options, number + k, "k", 9) for k in range(12)]
        assert len(set(window)) == 12


def test_the_default_version_is_nine_and_it_hides_nothing_of_the_new_frames():
    assert content.CONTENT_VERSION == 9
    for name, lists in PAIRS.items():
        for options in lists:
            assert len(visible(options, 9)) == len(options), name
            assert len(visible(options, 8)) < len(options) or name.endswith("members.one"), name


@pytest.mark.parametrize("name", sorted(PAIRS))
def test_the_english_and_spanish_lists_stay_aligned_in_every_version(name):
    en, es = PAIRS[name]
    for version in range(1, 10):
        assert len(visible(en, version)) == len(visible(es, version)), (name, version)
    assert [since(o) for o in en] == [since(o) for o in es]
    assert len(set(en)) == len(en) and len(set(es)) == len(es)


@pytest.mark.parametrize("name", sorted(PAIRS))
def test_each_slot_has_many_frames_in_version_nine(name):
    en, _ = PAIRS[name]
    assert len(en) >= (6 if name.startswith("places.") else 8), name


def _placeholders(text: str) -> set[str]:
    return {a or b for a, b in re.findall(r"<(\w+)>|\{(\w+)\}", text)}


@pytest.mark.parametrize("name", sorted(PAIRS))
def test_a_new_frame_keeps_the_placeholders_of_its_old_neighbours(name):
    old = [_placeholders(o) for options in PAIRS[name] for o in options if since(o) == 1]
    allowed = set().union(*old)
    for options in PAIRS[name]:
        for option in options:
            if since(option) > 1:
                assert _placeholders(option) <= allowed, (name, option)


SLOTS = {
    "name": "Mara Venn",
    "age": "43",
    "stage": "STAGE",
    "He": "She",
    "trait": "counts the coins twice",
    "Trait": "Counts the coins twice",
    "want": "pay a debt",
    "surname": "Venn",
    "standing": "merchants",
    "at": " in the Harbor",
    "list": "her husband and two sons",
    "kind": "a guild of craftsfolk",
    "leader": "Orin Vale",
    "prof": "smith",
    "pred": "is the sheriff",
    "aprof": "a smith",
    "goal": "set one price",
}


@pytest.mark.parametrize("gender", ["m", "f"])
@pytest.mark.parametrize("name", sorted(PAIRS))
def test_every_frame_renders_in_both_languages_and_genders_with_no_mark_left(name, gender):
    for options in PAIRS[name]:
        for option in options:
            text = option
            for key, value in SLOTS.items():
                text = text.replace(f"<{key}>", value)
            text = agree(text, gender)
            if name.startswith("places."):
                text = text.format(
                    name="X", a_kind="a tavern", A_kind="A tavern", d="the Harbor",
                    D="The Harbor", P="X", El="El", el="el", **{"del": "del"},
                )  # fmt: skip
            assert not MARKS.search(text), (name, option, text)
            assert text.strip() and "  " not in text and " ." not in text, (name, option)


# -- the predicates of the people -----------------------------------------------------------------


def _place(kind, name_en, name_es, group="shop"):
    return NotablePlace(
        kind=kind,
        group=group,
        name=LocalizedText(name_en, name_es),
        trait=LocalizedText("t", "t"),
        story=LocalizedText("s", "s"),
    )


PLACES = [
    _place("Shrine", "Shrine of the Soft Gate", "Santuario de la Puerta Suave", "worship"),
    _place("Temple", "Temple of the Star", "Templo de la Estrella", "worship"),
    _place("Tavern", "The Drunken Stag", "El Ciervo Borracho"),
]
# (role, index into PLACES or None): every branch of the predicate
BRANCHES = [
    ("ruler", None),
    ("councillor", None),
    ("informal_leader", None),
    ("law", None),
    ("officer", None),
    ("worship", None),
    ("worship", 0),
    ("keeper", 0),
    ("worship", 1),
    ("keeper", 2),
]


def _pred(role, index, gender, language, variant):
    person = SimpleNamespace(
        profession=LocalizedText("sheriff", "alguacil"),
        gender=gender,
        place=index,
        role=role,
    )
    s = SimpleNamespace(name="Brenwick", notable_places=PLACES, seed=7)
    return society_lore._pred(person, s, language, variant)


@pytest.mark.parametrize("gender", ["m", "f"])
@pytest.mark.parametrize(("role", "index"), BRANCHES)
def test_every_predicate_renders_with_no_mark_left_and_in_both_languages_alike(role, index, gender):
    with using_content(9):
        out = {
            lang: {agree(_pred(role, index, gender, lang, v), gender) for v in range(60)}
            for lang in Language
        }
    assert len(out[EN]) == len(out[ES]) >= (2 if role != "informal_leader" else 5)
    for texts in out.values():
        assert all(not MARKS.search(t) and t.strip() for t in texts)
    with using_content(9):
        new = {_pred(role, index, gender, EN, v) for v in range(60)}
    with using_content(8):
        old = {_pred(role, index, gender, EN, v) for v in range(60)}
    assert old <= new and len(old) < len(new)


def test_the_predicates_have_many_frames_in_version_nine():
    with using_content(9):
        sizes = [
            len({_pred(role, index, "m", EN, v) for v in range(60)}) for role, index in BRANCHES
        ]
    assert min(sizes) >= 5 and max(sizes) >= 10


# -- real settlements ----------------------------------------------------------------------------


def _record(monkeypatch):
    """Everything the lore draws through ``framed``: (slot, number, chosen), per settlement."""
    log: list[tuple[str, int, str]] = []
    real = content.framed

    def spy(options, number, key, version=None):
        chosen = real(options, number, key, version)
        log.append((key.split("/", 2)[-1], number, chosen))
        return chosen

    for module in (society_lore, faction_lore, places):
        monkeypatch.setattr(module, "framed", spy)
    return log


TYPES = list(SettlementType)


def _lore(seed, version, language):
    s = SYSTEM.generate_settlement(TYPES[seed % len(TYPES)], seed=seed, content=version)
    return s, lore_text(s, language)


def test_the_first_frames_of_a_paragraph_list_are_not_always_the_same(monkeypatch):
    firsts: dict[str, Counter[str]] = {
        "people.opening": Counter(),
        "factions.opening": Counter(),
        "places": Counter(),
    }
    log = _record(monkeypatch)
    for seed in range(200):
        log.clear()
        s = SYSTEM.generate_settlement(TYPES[seed % len(TYPES)], seed=seed, content=9)
        lore_text(s, EN)
        done = set()
        for slot, number, chosen in log:
            if slot.startswith("places.opening"):
                # the section opens with the first frame of the order that may begin it
                if "places" not in done and chosen not in places.NOT_FIRST:
                    done.add("places")
                    firsts["places"][chosen] += 1
            elif slot in firsts and number == 0 and slot not in done:
                done.add(slot)
                firsts[slot][chosen] += 1
    for slot, counter in firsts.items():
        total = sum(counter.values())
        assert total >= 100, slot
        assert counter.most_common(1)[0][1] / total < 0.25, (slot, counter.most_common(3))


def test_no_frame_repeats_between_neighbours_until_the_list_is_used_up(monkeypatch):
    log = _record(monkeypatch)
    for seed in range(60):
        log.clear()
        s = SYSTEM.generate_settlement(TYPES[seed % len(TYPES)], seed=seed, content=9)
        lore_text(s, EN)
        by_slot: dict[str, list[tuple[int, str]]] = {}
        for slot, number, chosen in log:
            by_slot.setdefault(slot, []).append((number, chosen))
        for slot, calls in by_slot.items():
            if slot.startswith(("people.pred", "people.order", "factions.order")):
                continue
            ordered = sorted(set(calls))
            for (n1, a), (n2, b) in zip(ordered, ordered[1:], strict=False):
                if n2 == n1 + 1:
                    assert a != b, (seed, slot, n1)


def test_a_place_section_never_opens_with_a_continuation():
    heads = {re.sub(r"\{\w+\} ?", "", f.split("{name}")[0]).strip() for f in places.NOT_FIRST}
    checked = 0
    for seed in range(120):
        s = SYSTEM.generate_settlement(TYPES[seed % len(TYPES)], seed=seed, content=9)
        for language in Language:
            with using_content(9):
                found = places.place_paragraphs(
                    s.notable_places, language, s.districts, content.settlement_key(s)
                )
            if found:
                checked += 1
                assert not any(found[0].startswith(h) for h in heads), (seed, found[0])
    assert checked > 100


def test_settlements_get_different_orders():
    keys = [f"{seed}/Name/people.opening" for seed in range(50)]
    orders = {tuple(framed_order(society_lore.OPENINGS_EN, k, 9)) for k in keys}
    assert len(orders) > 40


@pytest.mark.parametrize("language", list(Language))
def test_version_nine_texts_are_clean(language):
    for seed in range(0, 140, 7):
        _, text = _lore(seed, 9, language)
        assert not re.search(r"<\w+>|\{[^}]*\}", text), seed
        assert "  " not in text.replace("\n  ", "\n")


@pytest.mark.parametrize("version", range(1, 9))
def test_an_older_version_gives_the_text_it_always_gave(monkeypatch, version):
    for seed in range(0, 70, 7):
        s = SYSTEM.generate_settlement(TYPES[seed % len(TYPES)], seed=seed, content=version)
        for language in Language:
            text = lore_text(s, language)
            for module in (society_lore, faction_lore, places):
                monkeypatch.setattr(
                    module,
                    "framed",
                    lambda options, number, key, v=None: counted(options, number, v),
                )
            assert lore_text(s, language) == text
            monkeypatch.undo()
