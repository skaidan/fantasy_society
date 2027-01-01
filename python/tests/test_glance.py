"""People at a glance: every living named person has a look, a voice and a habit."""

import json

import pytest

from fantasy_lore import EnclaveGenerator, Language, SettlementType
from fantasy_lore.formatting import settlement_full
from fantasy_lore.glance import build as gl
from fantasy_lore.i18n import LANGUAGES

SIZES = {
    "BUILD FACE HAIR CLOTHES MARK CARRIED": 120,
    "VOICE": 80,
    "SAYINGS": 30,
    "HABIT": 100,
}


def _make(stype: SettlementType, seed: int, **options):
    return EnclaveGenerator().generate_settlement(stype, seed=seed, **options)


def _named(s) -> list:
    """Every listed person, once for each list they are in."""
    society = s.society
    found = list(society.people)
    for group in (*society.families, *society.census):
        found += group.members
    return found


def _glances(s) -> list:
    return list({id(p.glance): p.glance for p in _named(s)}.values())


@pytest.fixture(scope="module")
def village():
    return _make(SettlementType.VILLAGE, 3, census=True)


@pytest.fixture(scope="module")
def capital():
    return _make(SettlementType.CAPITAL, 1)


def test_volume_of_the_pieces() -> None:
    for names, least in SIZES.items():
        assert sum(len(gl.pieces(n)) for n in names.split()) >= least, names


@pytest.mark.parametrize("stype", list(SettlementType))
def test_everybody_named_has_the_three_traits(stype) -> None:
    s = _make(stype, 7)
    for person in _named(s):
        glance = person.glance
        for text in (glance.look, glance.voice, glance.habit):
            assert text.en and text.es, person.name
            assert "{" not in text.en + text.es


def test_a_person_keeps_the_traits_in_every_list(village) -> None:
    society = village.society
    ids = {p.id: p.glance for p in society.people}
    for family in society.families:
        for m in family.members:
            if m.person:
                assert m.glance is ids[m.person]
    listed = {(f.id, m.name): m.glance for f in society.families for m in f.members}
    shared = [(h.id, m) for h in society.census for m in h.members if (h.id, m.name) in listed]
    assert shared
    assert all(m.glance is listed[h, m.name] for h, m in shared)


def test_the_census_does_not_change_the_others(village) -> None:
    plain = _make(SettlementType.VILLAGE, 3)
    assert [p.glance for p in plain.society.people] == [p.glance for p in village.society.people]


@pytest.mark.parametrize("trait", ["look", "voice", "habit"])
def test_nobody_shares_a_trait(village, capital, trait) -> None:
    for s in (village, capital):
        texts = [getattr(g, trait).en for g in _glances(s)]
        assert len(set(texts)) == len(texts)


def test_more_people_than_plain_voices(village) -> None:
    assert len(_glances(village)) > len(gl.pieces("VOICE"))


def test_conditions() -> None:
    cold = gl.person_tags(gl.Who("a", "f", 30, "poor", occupation="smith"), {"cold"})
    mild = gl.person_tags(gl.Who("a", "m", 30, "noble", "worship", "priest"), set())
    child = gl.person_tags(gl.Who("a", "m", 6, "noble", "ruler", "smith"), set())
    assert {"cold", "smith", "poor", "f", "adult"} <= cold
    assert {"rich", "noble", "priest", "role_worship"} <= mild
    assert not {"smith", "role_ruler", "adult"} & child and "child" in child

    def fitting(block, tags):
        return {p.en for p in gl.pieces(block) if p.fits(tags)}

    furs = "a fur collar turned up to the ears"
    assert furs in fitting("CLOTHES", cold) and furs not in fitting("CLOTHES", mild)
    assert "a scorched leather apron" in fitting("CLOTHES", cold) - fitting("CLOTHES", mild)
    assert "rings on most fingers" in fitting("CLOTHES", mild) - fitting("CLOTHES", cold)


def test_no_furs_in_the_heat() -> None:
    furs = [p.en for p in gl.pieces("CLOTHES") if ("cold",) in p.need]
    seen = 0
    for seed in range(12):
        s = _make(SettlementType.VILLAGE, seed)
        if "cold" in gl.climate_tags(s):
            continue
        seen += 1
        assert not any(f in g.look.en for g in _glances(s) for f in furs)
    assert seen


def test_the_players_get_a_harmless_habit() -> None:
    s = _make(SettlementType.CAPITAL, 1)
    hidden = [p for p in s.society.people if p.glance.plain]
    assert hidden
    tells = {p.en for p in gl.pieces("TELLS")}
    for p in hidden:
        assert p.glance.habit.en in tells and p.glance.plain.en not in tells
    system = EnclaveGenerator()
    master = system.export_to_json(s)
    players = system.export_to_json(s, players=True)
    assert '"plain"' not in master + players
    assert any(t in master for t in tells)
    assert not any(t in players for t in tells)
    for language in LANGUAGES:
        text = settlement_full(s, language, players=True)
        for p in hidden:
            assert p.glance.habit.get(language) not in text
            assert p.glance.plain.get(language) in text
    data = json.loads(players)["society"]
    assert set(data["people"][0]["glance"]) == {"look", "voice", "habit"}
    assert data["families"][0]["members"][0]["glance"]["look"]["es"]


def test_spanish_agrees_with_the_person() -> None:
    line = "suena {ronco|ronca}"
    assert gl._agree(line, "f") == "suena ronca"
    assert gl._agree(line, "m") == "suena ronco"
    for block in ("VOICE", "CHILD_VOICE"):
        for p in gl.pieces(block):
            assert p.es.count("{") == p.es.count("|")


def test_report_labels(capital) -> None:
    for language, label in ((Language.EN, "Look: "), (Language.ES, "Aspecto: ")):
        text = settlement_full(capital, language)
        assert text.count(label) == len(capital.society.people)
        others = [m for f in capital.society.families for m in f.members if not m.person]
        for m in others:
            glance = m.glance
            line = "; ".join(t.get(language) for t in (glance.look, glance.tone, glance.habit))
            assert line in text


def test_one_line_and_no_sample_for_who_is_not_a_key_character(village) -> None:
    keys = {id(p.glance) for p in village.society.people}
    for glance in _glances(village):
        if id(glance) not in keys:
            assert glance.voice == glance.tone


def test_no_look_occupies_the_same_twice(village, capital) -> None:
    blocks = "BUILD FACE HAIR CLOTHES MARK CARRIED CHILD_BODY CHILD_CLOTHES CHILD_CARRIED"
    blocks += " BABY_BODY BABY_CLOTHES BABY_CARRIED"
    takes = {}
    for name in blocks.split():
        for piece in gl.pieces(name):
            assert piece.takes, piece.en
            takes[piece.en] = piece.takes
    towns = [village, capital, *(_make(SettlementType.CITY, seed) for seed in range(8))]
    for s in towns:
        for glance in _glances(s):
            rest, found = glance.look.en, []
            while rest:
                part = max((en for en in takes if rest.startswith(en)), key=len)
                found.append(takes[part])
                rest = rest[len(part) :].removeprefix(", ")
            assert len(found) == 3
            assert sum(map(len, found)) == len(frozenset().union(*found)), glance.look.en


WORN = (
    "patch", "mended", "caked", "rag", "sack", "frayed at the hem", "straw hat frayed", "button missing",
    "someone else", "too big", "rope belt", "clogs", "wooden toggles", "fingerless", "out of shape",
    "polished by wear", "kindling", "different colour", "handed down", "hand-me-down", "old stains",
    "badly cut", "heel of bread", "chapped", "cracked, earth",
)  # fmt: skip
FINE = ("velvet", "marten", "silver snuffbox", "painted silk", "ivory", "rings on most")


def test_rulers_and_nobles_wear_nothing_worn() -> None:
    seen = 0
    for stype in SettlementType:
        for seed in range(8):
            s = _make(stype, seed)
            standing = {f.id: f.standing for f in s.society.families}
            for p in s.society.people:
                if p.role == "ruler" or standing[p.family] == "noble":
                    seen += 1
                    assert not any(w in p.glance.look.en for w in WORN), p.glance.look.en
                if standing[p.family] == "poor" and p.role != "ruler":
                    assert not any(w in p.glance.look.en for w in FINE), p.glance.look.en
    assert seen > 40


def test_no_sample_line_is_said_twice(capital) -> None:
    said = [g.voice.en.split("“")[1] for g in _glances(capital) if "“" in g.voice.en]
    assert said and len(set(said)) == len(said)
