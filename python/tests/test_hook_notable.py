"""The hooks that name a notable place: forms of the name, limits, exclusions and wording."""

import re

import pytest
from support import generate

from fantasy_lore import SettlementType
from fantasy_lore.content import since
from fantasy_lore.hook_notable import NOTABLE, place_of, place_slots
from fantasy_lore.hooks import CATALOG, PLACE_LIMIT, generate_hooks
from fantasy_lore.i18n import Language, LocalizedText, with_article_es
from fantasy_lore.models import NotablePlace
from fantasy_lore.places import ENTRIES, PREFIXES, _name_pair, family_of

SEEDS = range(1, 61)
FAMILIES = {t.place_family for t in NOTABLE}


def _place(kind: str, name_en: str, name_es: str) -> NotablePlace:
    empty = LocalizedText("", "")
    return NotablePlace(kind, "shop", LocalizedText(name_en, name_es), empty, empty)


def test_there_are_fifteen_to_twenty_place_hooks_covering_the_main_families():
    assert 15 <= len([t for t in NOTABLE if since(t) == 1]) <= 20  # content 4 adds more
    assert all(t.sources == ("notable_places",) and t.place_family for t in NOTABLE)
    required = {
        "tavern", "inn", "smith", "healer", "temple", "shrine", "bank", "mage", "scribe",
        "stables", "food", "craft", "guards", "intrigue",
    }  # fmt: skip
    assert required <= FAMILIES
    assert "library" in FAMILIES
    assert all(family in {family_of(kind) for kind in ENTRIES} for family in FAMILIES)
    assert {t.key for t in NOTABLE} <= {t.key for t in CATALOG}


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_a_place_hook_needs_a_place_of_its_family(stype):
    for seed in SEEDS:
        s = generate(stype, seed)
        present = {family_of(p.kind) for p in s.notable_places}
        for template in NOTABLE:
            available = template.matched_sources(s) is not None
            assert available == (template.place_family in present)
        for hook in s.hooks:
            if hook.key.startswith("np_"):
                template = next(t for t in NOTABLE if t.key == hook.key)
                assert template.place_family in present
                assert hook.sources == ["notable_places"]


def test_the_limit_of_place_hooks_per_settlement():
    assert PLACE_LIMIT[SettlementType.CITY] == PLACE_LIMIT[SettlementType.CAPITAL] == 2
    for stype in SettlementType:
        for seed in SEEDS:
            s = generate(stype, seed)
            named = [h for h in s.hooks if h.key.startswith("np_")]
            assert len(named) <= PLACE_LIMIT[stype], (stype, seed)
            families = [next(t for t in NOTABLE if t.key == h.key).place_family for h in named]
            assert len(families) == len(set(families))


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_most_settlements_with_a_covered_place_get_a_place_hook(stype):
    covered = got = 0
    for seed in range(1, 121):
        s = generate(stype, seed)
        if any(family_of(p.kind) in FAMILIES for p in s.notable_places):
            covered += 1
            got += any(h.key.startswith("np_") for h in s.hooks)
    assert covered and got * 2 >= covered, stype


def test_the_generic_hooks_are_the_four_known_ones():
    generic = {t.key: set(t.families) for t in CATALOG if t.families and not t.place_family}
    assert set(generic) == {"place_inn", "place_tavern", "place_healer", "place_worship"}


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_a_generic_hook_never_comes_with_a_hook_about_the_same_kind_of_place(stype):
    for seed in range(1, 201):
        s = generate(stype, seed)
        kinds = [
            next(t for t in CATALOG if t.key == h.key) for h in s.hooks if h.sources != ["society"]
        ]
        for i, a in enumerate(kinds):
            for b in kinds[i + 1 :]:
                assert not set(a.families) & set(b.families), (stype, seed, a.key, b.key)


# -- the forms of the name ---------------------------------------------------------------------

PLURAL_TITLES = (("The Two Ravens", "Los Dos Cuervos"), ("The Open Doors", "Las Puertas Abiertas"))


def _every_place():
    for kind in ENTRIES:
        for en, es in (("The Blue Cauldron", "El Caldero Azul"), *PLURAL_TITLES):
            yield kind, en, es
        if kind in PREFIXES:
            en, es = _name_pair(kind, 0)
            yield kind, en, es


def _named(name, text):
    """Whether a Spanish text names the place: its article may be lowered or contracted."""
    article, _, rest = name.partition(" ")
    if article in ("El", "La", "Los", "Las"):
        return rest in text
    return name in text


def test_the_forms_of_the_name_follow_the_kind_in_both_languages():
    for kind, en, es in _every_place():
        slots = place_slots(_place(kind, en, es))
        assert slots[Language.EN]["place"] in (en, f"the {en}")
        forms = slots[Language.ES]
        if kind in PREFIXES:
            word = es.split()[0]
            feminine = word in ("Catedral", "Capilla")
            assert forms["place"] == f"{'la' if feminine else 'el'} {es}"
            assert forms["of_place"] == f"{'de la' if feminine else 'del'} {es}"
            assert forms["in_place"] == f"en {forms['place']}"
            assert forms["to_place"] == f"{'a la' if feminine else 'al'} {es}"
            assert slots[Language.EN]["place"] == f"the {en}"
        else:
            assert forms["place"] == es
            assert forms["of_place"] == with_article_es("de", es)
            assert forms["in_place"] == f"en {es}"
            assert forms["to_place"] == with_article_es("a", es)
            assert slots[Language.EN]["place"] == en


def test_prefixed_names_take_the_article_and_titles_stay_as_written():
    cathedral = place_slots(_place("Cathedral", *_name_pair("Cathedral", 0)))
    assert cathedral[Language.ES]["of_place"].startswith("de la Catedral de ")
    assert cathedral[Language.EN]["place"].startswith("the Cathedral of ")
    chapel = place_slots(_place("Chapel", *_name_pair("Chapel", 0)))
    assert chapel[Language.ES]["place"].startswith("la Capilla de ")
    altar = place_slots(_place("Altar", *_name_pair("Altar", 0)))
    assert altar[Language.ES]["of_place"].startswith("del Altar de ")
    temple = place_slots(_place("Temple", *_name_pair("Temple", 0)))
    assert temple[Language.ES]["of_place"].startswith("del Templo de ")
    title = place_slots(_place("Tavern", "The Blue Cauldron", "El Caldero Azul"))
    assert title[Language.ES]["of_place"] == "del Caldero Azul"
    assert title[Language.ES]["in_place"] == "en El Caldero Azul"
    assert title[Language.EN]["place"] == "The Blue Cauldron"


@pytest.mark.parametrize("template", NOTABLE, ids=lambda t: t.key)
def test_every_hook_renders_with_every_prefix_and_with_plural_titles(template):
    kinds = [k for k in ENTRIES if family_of(k) == template.place_family]
    assert kinds
    for kind in kinds:
        names = [("The Blue Cauldron", "El Caldero Azul"), *PLURAL_TITLES]
        if kind in PREFIXES:
            names.append(_name_pair(kind, 0))
        for en, es in names:
            slots = place_slots(_place(kind, en, es))
            for variant in template.variants:
                for text_en, text_es in (variant.rumour, variant.truth):
                    for text in (
                        text_en.format(**slots[Language.EN]),
                        text_es.format(**slots[Language.ES]),
                    ):
                        assert "{" not in text and "}" not in text
                assert en in variant.rumour[0].format(**slots[Language.EN])
                assert _named(es, variant.rumour[1].format(**slots[Language.ES]))


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_the_name_of_the_place_is_in_the_rumour_in_both_languages(stype):
    for seed in SEEDS:
        s = generate(stype, seed)
        for hook in s.hooks:
            if hook.key.startswith("np_"):
                template = next(t for t in NOTABLE if t.key == hook.key)
                place = place_of(s, template.place_family)
                assert place.name.en in hook.rumour.en
                assert _named(place.name.es, hook.rumour.es)


# -- wording -----------------------------------------------------------------------------------

# Whoever runs a place can be anyone: the hooks speak of customers, objects and rivals instead
KEEPER_EN = r"\b(owner|keeper|innkeeper|proprietor|landlord|landlady|barkeep|he|she|his|her|him)\b"
KEEPER_ES = r"\b(dueñ[oa]s?|posader[oa]s?|taberner[oa]s?|propietari[oa]s?|regent\w+)\b"


def test_the_place_hooks_never_say_who_runs_the_place():
    for template in NOTABLE:
        for variant in template.variants:
            for pair in (variant.rumour, variant.truth):
                for text, pattern in zip(pair, (KEEPER_EN, KEEPER_ES), strict=True):
                    assert not re.search(pattern, text.lower()), (template.key, text)


def test_a_slot_never_opens_a_sentence_and_the_texts_avoid_the_clumsy_infinitive():
    for template in NOTABLE:
        for variant in template.variants:
            for text in (*variant.rumour, *variant.truth):
                assert not text.startswith("{"), (template.key, text)
                assert not re.search(r"[.!?] \{", text), (template.key, text)
                assert not re.search(r"\bse puede\b", text), (template.key, text)


def test_the_stream_of_the_place_hooks_is_stable():
    s = generate(SettlementType.CITY, 7)
    assert generate_hooks(s) == [h for h in s.hooks if h.sources != ["society"]]
