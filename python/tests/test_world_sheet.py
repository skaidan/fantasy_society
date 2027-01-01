"""The burg's own sheet (Azgaar): coat of arms, meaning of the name, notes, markers, events.

The committed profile ``tests/data/sheet/lal-raz.json`` is what ``fantasy-city world`` writes for
the fixture world with a sheet put into burg 1 (``typescript/tests/azgaar/sheetWorld.ts``), so the
two packages agree on the contract. The notes can hold secrets: the tests look for them in every
copy for the players.
"""

import json
import os
import re
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator
from fantasy_lore.city_profile import ProfileError, parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export.tree import settlement_markdown, settlements_html
from fantasy_lore.formatting import settlement_full
from fantasy_lore.heraldry.arms import _CHARGES, blazon, plural_en, plural_es
from fantasy_lore.hooks.build import lore_text
from fantasy_lore.i18n import Language
from fantasy_lore.name_meaning import TOKENS, gloss
from fantasy_lore.world.info import WorldError, parse_world
from fantasy_lore.world.sheet import Arms, ArmsCharge, ArmsPart, Meaning, parse_sheet
from fantasy_lore.world.sheet_lore import MARKER_TYPES, sheet_rows

EN, ES = Language.EN, Language.ES
ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).parent / "data"
GOLDEN = Path(__file__).parent / "snapshots" / "world"
SCHEMA = json.loads(
    (ROOT / "data" / "city_profiles" / "city-profile.schema.json").read_text(encoding="utf-8")
)

NOTE_BURG = "CANARY-BURG-NOTE"
NOTE_STATE = "CANARY-STATE-NOTE"
NOTE_MARKER = "CANARY-MARKER-NOTE"


def profile() -> dict:
    """The committed profile with a sheet (a new dict each time)."""
    return json.loads((DATA / "sheet" / "lal-raz.json").read_text(encoding="utf-8"))


def with_sheet(**changes) -> dict:
    """The profile with some parts of its sheet replaced (None removes one)."""
    data = profile()
    for key, value in changes.items():
        if value is None:
            data["world"]["sheet"].pop(key, None)
        else:
            data["world"]["sheet"][key] = value
    return data


def generate(data: dict):
    return EnclaveGenerator().generate_settlement(profile=parse_city_profile(data))


def canary_profile() -> dict:
    """The profile with texts that can be looked for in every output."""
    data = profile()
    sheet = data["world"]["sheet"]
    sheet["notes"][0]["text"] = f"{NOTE_BURG}\nsecond line"
    sheet["notes"][2]["text"] = NOTE_STATE
    sheet["markers"][0]["note"] = NOTE_MARKER
    return data


# -- the contract: the schema and Python agree ----------------------------------------------------


def _schema_accepts(data) -> bool:
    jsonschema = pytest.importorskip("jsonschema")
    return jsonschema.Draft202012Validator(SCHEMA).is_valid(data)


def _python_accepts(data) -> bool:
    try:
        parse_city_profile(data)
    except ProfileError:
        return False
    return True


def _broken_sheets() -> list[tuple[str, dict]]:
    cases: list[tuple[str, dict]] = []

    def broken(label, change):
        data = profile()
        change(data["world"]["sheet"])
        cases.append((label, data))

    def twice(items, times):
        return [items[0]] * times

    broken("sheet extra field", lambda s: s.update(mood="grim"))
    broken("arms without field", lambda s: s["arms"].pop("field"))
    broken("arms field empty", lambda s: s["arms"].update(field=""))
    broken("arms field with a space", lambda s: s["arms"].update(field="a b"))
    broken("arms field with a newline", lambda s: s["arms"].update(field="azure\n"))
    broken("arms field angle", lambda s: s["arms"].update(field="<b>"))
    broken("arms field number", lambda s: s["arms"].update(field=5))
    broken("arms field too long", lambda s: s["arms"].update(field="a" * 81))
    broken("arms extra", lambda s: s["arms"].update(shield="heater"))
    broken("division without kind", lambda s: s["arms"]["division"].pop("kind"))
    broken("division bad line", lambda s: s["arms"]["division"].update(line="wa vy"))
    broken("division extra", lambda s: s["arms"]["division"].update(x=1))
    broken(
        "four ordinaries",
        lambda s: s["arms"].update(ordinaries=twice(s["arms"]["ordinaries"], 4)),
    )
    broken("ordinary without tincture", lambda s: s["arms"]["ordinaries"][0].pop("tincture"))
    broken("charges not a list", lambda s: s["arms"].update(charges={}))
    broken("seven charges", lambda s: s["arms"].update(charges=twice(s["arms"]["charges"], 7)))
    broken("charge count zero", lambda s: s["arms"]["charges"][0].update(count=0))
    broken("charge count 17", lambda s: s["arms"]["charges"][0].update(count=17))
    broken("charge count float", lambda s: s["arms"]["charges"][0].update(count=1.5))
    broken("charge count bool", lambda s: s["arms"]["charges"][0].update(count=True))
    broken("charge count missing", lambda s: s["arms"]["charges"][0].pop("count"))
    broken("charge missing", lambda s: s["arms"]["charges"][0].pop("charge"))
    broken("meaning pattern unknown", lambda s: s["meaning"].update(pattern="owner-generic"))
    broken("meaning pattern missing", lambda s: s["meaning"].pop("pattern"))
    broken("meaning too few words", lambda s: s["meaning"].update(tokens=["red"]))
    broken("meaning too many words", lambda s: s["meaning"].update(tokens=["a", "b", "c"]))
    broken("meaning compound with two", lambda s: s["meaning"].update(pattern="compound"))
    broken("meaning capital word", lambda s: s["meaning"].update(tokens=["Red", "meadow"]))
    broken("meaning proper name", lambda s: s["meaning"].update(tokens=["~Lozzho", "bridge"]))
    broken("meaning word newline", lambda s: s["meaning"].update(tokens=["red\n", "meadow"]))
    broken("meaning word number", lambda s: s["meaning"].update(tokens=[1, "meadow"]))
    broken("notes not a list", lambda s: s.update(notes={}))
    broken("six notes", lambda s: s.update(notes=twice(s["notes"], 6)))
    broken("note about unknown", lambda s: s["notes"][0].update(about="river"))
    broken("note text empty", lambda s: s["notes"][0].update(text=""))
    broken("note text long", lambda s: s["notes"][0].update(text="x" * 1501))
    broken("note text control", lambda s: s["notes"][0].update(text="a\u0007b"))
    broken("note text tab", lambda s: s["notes"][0].update(text="a\tb"))
    broken("note text delete", lambda s: s["notes"][0].update(text="a\x7fb"))
    broken("note extra", lambda s: s["notes"][0].update(name="x"))
    broken("note without about", lambda s: s["notes"][0].pop("about"))
    broken("four markers", lambda s: s.update(markers=twice(s["markers"], 4)))
    broken("marker without name", lambda s: s["markers"][0].pop("name"))
    broken("marker type capital", lambda s: s["markers"][0].update(type="Inns"))
    broken("marker type newline", lambda s: s["markers"][0].update(type="inns\n"))
    broken("marker note long", lambda s: s["markers"][0].update(note="x" * 401))
    broken("marker name control", lambda s: s["markers"][0].update(name="a\nb"))
    broken("marker extra", lambda s: s["markers"][0].update(cell=3))
    broken("six events", lambda s: s.update(events=twice(s["events"], 6)))
    broken("event year float", lambda s: s["events"][0].update(year=1.5))
    broken("event year string", lambda s: s["events"][0].update(year="622"))
    broken("event year huge", lambda s: s["events"][0].update(year=10**10))
    broken("event without name", lambda s: s["events"][0].pop("name"))
    broken("event name newline", lambda s: s["events"][0].update(name="a\nb"))
    broken("event extra", lambda s: s["events"][0].update(type="battle"))
    cases.append(
        ("sheet not an object", {**profile(), "world": {**profile()["world"], "sheet": []}})
    )
    return cases


def test_the_committed_profile_passes_the_schema_and_python():
    assert _schema_accepts(profile())
    assert _python_accepts(profile())


@pytest.mark.parametrize(("label", "data"), _broken_sheets(), ids=[c[0] for c in _broken_sheets()])
def test_a_broken_sheet_gets_the_same_verdict_from_the_schema_and_python(label, data):
    assert not _schema_accepts(data), f"the schema accepts {label}"
    assert not _python_accepts(data), f"python accepts {label}"


def test_edge_sheets_get_the_same_verdict():
    def edit(change):
        data = profile()
        change(data["world"]["sheet"])
        return data

    accepted = [
        edit(lambda s: s.clear()),
        edit(lambda s: s.pop("notes")),
        edit(lambda s: s.update(notes=[])),
        edit(lambda s: s["arms"].update(field="chequy-or-purpure-small")),
        edit(lambda s: s["arms"].update(field="tenné")),
        edit(lambda s: s["arms"].pop("division")),
        edit(lambda s: s["arms"].update(charges=[], ordinaries=[])),
        edit(lambda s: s["arms"]["charges"][0].update(count=16)),
        edit(lambda s: s["arms"]["charges"][0].update(count=2.0)),
        edit(lambda s: s["notes"][0].update(text="x" * 1500)),
        edit(lambda s: s["notes"][0].update(text="a\nb\n\nc")),
        edit(lambda s: s["markers"][0].update(note="line\nline", name="x" * 120)),
        edit(lambda s: s["events"][0].update(year=-999999999)),
        edit(lambda s: s["meaning"].update(pattern="feature", tokens=["fort"])),
        edit(lambda s: s["meaning"].update(pattern="compound", tokens=["old", "isle", "city"])),
        edit(lambda s: s["meaning"].update(tokens=["red", "man's land"])),
    ]
    for data in accepted:
        assert _schema_accepts(data) is True
        assert _python_accepts(data) is True


def test_a_sheet_is_parsed_into_data():
    sheet = parse_world(profile()["world"]).sheet
    assert sheet is not None
    assert sheet.arms == Arms(
        "azure",
        ArmsPart("perFess", "or", "wavy"),
        (ArmsPart("fess", "argent", "straight"),),
        (ArmsCharge("drakkar", "or", 3),),
    )
    assert sheet.meaning == Meaning("modifier-generic", ("red", "meadow"))
    assert [n.about for n in sheet.notes] == ["burg", "province", "state", "culture"]
    assert [m.name for m in sheet.markers] == ["The Red Boar", "Odd One"]
    assert sheet.markers[1].type is None and sheet.markers[1].note is None
    assert [(e.year, e.name) for e in sheet.events] == [
        (-5, "Older Fight"),
        (622, "Battle of the Ford"),
    ]
    assert not sheet.is_empty()
    assert parse_sheet({}).is_empty()


def test_a_world_error_names_the_field_of_the_sheet():
    data = profile()["world"]
    data["sheet"]["arms"]["charges"][0]["count"] = 0
    with pytest.raises(WorldError, match=r"world\.sheet\.arms\.charges\[0\]\.count"):
        parse_world(data)


# -- the words of heraldry --------------------------------------------------------------------------


def arms(field="azure", division=None, ordinaries=(), charges=()):
    return Arms(field, division, tuple(ordinaries), tuple(charges))


def test_the_blazon_of_the_example_in_both_languages():
    a = arms(charges=[ArmsCharge("drakkar", "or", 1)])
    assert blazon(a, EN) == "azure, a drakkar or"
    assert blazon(a, ES) == "de azur, un drakkar de oro"


def test_a_blazon_with_everything():
    a = arms(
        "gules",
        ArmsPart("perPale", "argent", "wavy"),
        [ArmsPart("chief", "azure"), ArmsPart("bordure", "or", "engrailed")],
        [ArmsCharge("anchor", "sable", 3), ArmsCharge("wolfRampant", "or", 2)],
    )
    assert blazon(a, EN) == (
        "per pale wavy gules and argent, a chief azure, a bordure engrailed or, "
        "three anchors sable, two wolves rampant or"
    )
    assert blazon(a, ES) == (
        "partido ondado de gules y plata, un jefe de azur, una bordura engrelada de oro, "
        "tres anclas de sable, dos lobos rampantes de oro"
    )


def test_a_pattern_field_and_a_semy():
    assert blazon(arms("chequy-or-purpure-small"), EN) == "chequy or and purpure"
    assert blazon(arms("chequy-or-purpure-small"), ES) == "ajedrezado de oro y púrpura"
    semy = arms("semy_of_estoile-purpure-argent-small", charges=[ArmsCharge("sword", "or", 1)])
    assert blazon(semy, EN) == "purpure semy of estoiles argent, a sword or"
    assert blazon(semy, ES) == "de púrpura sembrado de estrellas de plata, una espada de oro"
    assert blazon(arms("vairEnPointe-azure-argent"), EN) == "vair en pointe azure and argent"


def test_a_division_with_a_pattern_field():
    a = arms("barry-or-vert", ArmsPart("perFess", "azure", "straight"))
    assert blazon(a, EN) == "per fess, barry or and vert, and azure"
    assert blazon(a, ES) == "cortado, fajado de oro y sinople, y de azur"


def test_the_gender_and_number_of_spanish_are_right():
    def say(charge, count, tincture="or"):
        return blazon(arms(charges=[ArmsCharge(charge, tincture, count)]), ES)

    assert say("anchor", 1) == "de azur, un ancla de oro"  # a tonic a takes "un"
    assert say("anchor", 2) == "de azur, dos anclas de oro"
    assert say("tower", 1) == "de azur, una torre de oro"
    assert say("serpent", 1) == "de azur, una serpiente de oro"
    assert say("lionRampant", 3) == "de azur, tres leones rampantes de oro"
    assert say("crossMaltese", 4) == "de azur, cuatro cruces de Malta de oro"
    assert say("eagleTwoHeads", 2) == "de azur, dos águilas bicéfalas de oro"
    assert say("eagle", 1) == "de azur, un águila de oro"
    assert say("hand", 2) == "de azur, dos manos de oro"
    assert say("peacock", 2) == "de azur, dos pavos reales de oro"
    assert say("lionHeadErased", 3) == "de azur, tres cabezas de león arrancadas de oro"
    assert say("pegasus", 2) == "de azur, dos pegasos de oro"
    assert say("fleurDeLis", 3) == "de azur, tres flores de lis de oro"
    assert say("hourglass", 2) == "de azur, dos relojes de arena de oro"
    assert say("sabresCrossed", 2) == "de azur, dos pares de sables cruzados de oro"
    assert say("spiral", 1) == "de azur, una espiral de oro"


def test_the_gender_of_the_ordinaries_and_their_lines():
    def say(kind, line=None):
        return blazon(arms(ordinaries=[ArmsPart(kind, "or", line)]), ES)

    assert say("fess", "wavy") == "de azur, una faja ondada de oro"
    assert say("pale", "wavy") == "de azur, un palo ondado de oro"
    assert say("saltire") == "de azur, un aspa de oro"
    assert say("flaunches") == "de azur, un par de flancos de oro"


def test_english_articles_and_plurals():
    def say(charge, count):
        return blazon(arms(charges=[ArmsCharge(charge, "or", count)]), EN)

    assert say("anchor", 1) == "azure, an anchor or"
    assert say("hourglass", 1) == "azure, an hourglass or"
    assert say("unicornRampant", 1) == "azure, a unicorn rampant or"
    assert say("owl", 1) == "azure, an owl or"
    assert say("fly", 3) == "azure, three flies or"
    assert say("wolfPassant", 2) == "azure, two wolves passant or"
    assert say("crossPattee", 2) == "azure, two crosses pattée or"
    assert say("inescutcheonKite", 2) == "azure, two inescutcheons or"
    assert say("fleurDeLis", 3) == "azure, three fleurs-de-lis or"
    assert say("scale", 2) == "azure, two pairs of scales or"
    assert blazon(arms(ordinaries=[ArmsPart("orle", "or")]), EN) == "azure, an orle or"
    assert plural_en("box") == "boxes"
    assert plural_en("city") == "cities"
    assert plural_en("key") == "keys"
    assert plural_es("león") == "leones"
    assert plural_es("luz") == "luces"
    assert plural_es("rey") == "reyes"
    assert plural_es("rosa") == "rosas"
    assert plural_es("jabalí") == "jabalíes"
    assert plural_es("compás") == "compases"


def test_a_term_without_words_is_left_out_never_shown_raw():
    a = arms(charges=[ArmsCharge("notACharge", "or", 1), ArmsCharge("key", "or", 1)])
    assert blazon(a, EN) == "azure, a key or"
    assert blazon(a, ES) == "de azur, una llave de oro"
    odd_tincture = arms(charges=[ArmsCharge("key", "weirdTincture", 1), ArmsCharge("key", "or", 1)])
    assert blazon(odd_tincture, EN) == "azure, a key or"
    odd_ordinary = arms(
        ordinaries=[ArmsPart("nonsense", "or")], charges=[ArmsCharge("key", "or", 1)]
    )
    assert blazon(odd_ordinary, EN) == "azure, a key or"
    # a line it does not know is dropped, the ordinary stays
    assert blazon(arms(ordinaries=[ArmsPart("fess", "or", "madeUp")]), EN) == "azure, a fess or"


def test_the_arms_that_cannot_be_said_are_not_said_at_all():
    assert blazon(arms("unknownTincture"), EN) is None
    assert blazon(arms("chequy-or-unknown"), EN) is None
    assert blazon(arms("semy_of_unknown-or-azure"), EN) is None
    assert blazon(arms("or-azure-argent"), EN) is None
    # nothing is left of what the arms had besides the field: no plain field that would lie
    assert blazon(arms(charges=[ArmsCharge("notACharge", "or", 1)]), EN) is None
    assert blazon(arms(charges=[ArmsCharge("pique", "or", 1)]), ES) is None  # no Spanish word
    assert blazon(arms(charges=[ArmsCharge("pique", "or", 1)]), EN) == "azure, a pique or"
    assert blazon(arms("gemelles-or-purpure"), ES) is None
    assert blazon(arms(), EN) == "azure"
    assert blazon(arms(), ES) == "de azur"


def test_every_charge_line_has_english_and_well_formed_words():
    assert len(_CHARGES) > 300
    for key, forms in _CHARGES.items():
        assert forms[EN] is not None, key
        for noun in forms.values():
            if noun is not None:
                assert noun.singular and noun.plural and "{" not in noun.singular, key
                assert "*" not in noun.singular and "*" not in noun.plural, key


# -- the meaning of the name -----------------------------------------------------------------------


def test_the_meaning_in_english_and_spanish():
    red = Meaning("modifier-generic", ("red", "meadow"))
    assert gloss(red, EN) == "red meadow"
    assert gloss(red, ES) == "prado rojo"
    assert gloss(Meaning("modifier-generic", ("fox", "village")), ES) == "aldea del zorro"
    assert gloss(Meaning("modifier-generic", ("honey", "village")), ES) == "aldea de la miel"
    assert gloss(Meaning("modifier-generic", ("west", "field")), ES) == "campo del oeste"
    assert gloss(Meaning("modifier-generic", ("black", "town")), ES) == "villa negra"
    assert gloss(Meaning("modifier-generic", ("low", "sands")), ES) == "arenas bajas"
    assert gloss(Meaning("modifier-generic", ("lower", "farm")), ES) == "granja inferior"
    seven = Meaning("modifier-generic", ("seven", "well"))
    assert gloss(seven, EN) == "seven wells"
    assert gloss(seven, ES) == "siete pozos"
    assert gloss(Meaning("feature", ("fort",)), EN) == "the fort"
    assert gloss(Meaning("feature", ("fort",)), ES) == "el fuerte"
    assert gloss(Meaning("feature", ("ferry",)), ES) == "la barca"
    island = Meaning("compound", ("old", "island", "city"))
    assert gloss(island, EN) == "old island city"
    assert gloss(island, ES) == "ciudad de la isla vieja"
    honey = Meaning("compound", ("honey", "spring", "city"))
    assert gloss(honey, ES) == "ciudad del manantial de la miel"
    sands = Meaning("compound", ("salt", "sands", "village"))
    assert gloss(sands, ES) == "aldea de las arenas de la sal"
    nine = Meaning("compound", ("nine", "crag", "town"))
    assert gloss(nine, ES) == "villa de nueve peñascos"
    assert gloss(nine, EN) == "nine crags town"


def test_a_word_without_a_translation_gives_no_spanish_sentence():
    odd = Meaning("modifier-generic", ("zzyzx", "meadow"))
    assert gloss(odd, EN) == "zzyzx meadow"
    assert gloss(odd, ES) is None
    assert gloss(Meaning("compound", ("red", "meadow", "zzyzx")), ES) is None
    assert gloss(Meaning("feature", ("zzyzx",)), ES) is None
    # an adjective cannot be the thing named
    assert gloss(Meaning("modifier-generic", ("red", "green")), ES) is None


def test_the_word_table_is_well_formed():
    assert len(TOKENS) >= 170
    for word, token in TOKENS.items():
        assert word == word.lower() and token.kind in {"n", "a", "d", "u"} and token.word, word
        assert token.gender in "mf", word


# -- the lore ---------------------------------------------------------------------------------------


@pytest.mark.usefixtures("first_wording")
def test_the_lore_tells_the_arms_the_meaning_the_markers_and_the_battles():
    s = generate(profile())
    en, es = s.lore.en, s.lore.es
    assert (
        "Its coat of arms is blazoned per fess wavy azure and or, a fess argent, "
        "three drakkars or." in en
    )
    assert 'The name Lal\'raz means "red meadow".' in en
    assert "The world map marks The Red Boar (inn) and Odd One here." in en
    assert "The chronicle records battles here: Older Fight (-5); Battle of the Ford (622)." in en
    assert (
        "Su escudo se blasona cortado ondado de azur y oro, una faja de plata, "
        "tres drakkares de oro." in es
    )
    assert 'El nombre Lal\'raz significa "prado rojo".' in es
    assert "El mapa del mundo señala aquí The Red Boar (posada) y Odd One." in es
    assert "La crónica recoge batallas aquí: Older Fight (-5); Battle of the Ford (622)." in es


def test_the_world_section_has_the_rows_of_the_sheet():
    s = generate(profile())
    assert s.world is not None
    rows = dict(sheet_rows(s.world, EN))
    assert rows["Coat of arms"].startswith("per fess wavy azure and or")
    assert rows["Name meaning"] == "red meadow"
    assert rows["Markers"] == "The Red Boar (inn); Odd One"
    assert rows["Chronicle"] == "-5: Older Fight; 622: Battle of the Ford"
    assert dict(sheet_rows(s.world, ES))["Escudo de armas"].startswith("cortado ondado de azur")
    full = settlement_full(s, EN)
    assert "    Coat of arms: per fess wavy azure and or" in full
    assert "    Chronicle: -5: Older Fight; 622: Battle of the Ford" in full
    assert "    Escudo de armas: cortado ondado" in settlement_full(s, ES)


def test_a_single_battle_is_told_in_the_singular():
    s = generate(with_sheet(events=[{"year": 622, "name": "Battle of the Ford"}]))
    assert "The chronicle records a battle here: Battle of the Ford (622)." in s.lore.en
    assert "La crónica recoge una batalla aquí: Battle of the Ford (622)." in s.lore.es


@pytest.mark.usefixtures("first_wording")
def test_the_marker_kind_is_left_out_when_the_name_says_it():
    markers = [
        {"name": "Pepji Library", "type": "libraries"},
        {"name": "X", "type": "unknown-kind"},
    ]
    s = generate(with_sheet(markers=markers))
    assert "marks Pepji Library and X here." in s.lore.en
    assert "señala aquí Pepji Library (biblioteca) y X." in s.lore.es


def test_the_marker_table_covers_the_kinds_azgaar_generates():
    assert len(MARKER_TYPES) >= 38
    assert all(en and es for en, es in MARKER_TYPES.values())


@pytest.mark.usefixtures("first_wording")
def test_the_meaning_is_left_out_of_spanish_when_a_word_is_missing():
    s = generate(with_sheet(meaning={"pattern": "modifier-generic", "tokens": ["zzyzx", "meadow"]}))
    assert 'The name Lal\'raz means "zzyzx meadow".' in s.lore.en
    assert "significa" not in s.lore.es
    assert s.world is not None
    assert "Significado del nombre" not in dict(sheet_rows(s.world, ES))


@pytest.mark.usefixtures("first_wording")
def test_the_arms_that_cannot_be_said_in_spanish_are_left_out_of_that_text():
    arms_data = {"field": "azure", "charges": [{"charge": "pique", "tincture": "or", "count": 1}]}
    s = generate(with_sheet(arms=arms_data))
    assert "coat of arms is blazoned azure, a pique or" in s.lore.en
    assert "escudo" not in s.lore.es


# -- the notes are the game master's -----------------------------------------------------------------


def _every_copy(s, players: bool) -> dict[str, str]:
    copies = {
        "lore.en": lore_text(s, EN, players=players),
        "lore.es": lore_text(s, ES, players=players),
        "full.en": settlement_full(s, EN, players=players),
        "full.es": settlement_full(s, ES, players=players),
        "markdown": settlement_markdown(s, players=players),
        "html": settlements_html([s], players=players),
        "json": json.dumps(settlement_to_dict(s, players=players), ensure_ascii=False),
    }
    if players:
        copies["json.export"] = EnclaveGenerator().export_to_json(s, players=True)
    else:
        copies["json.export"] = EnclaveGenerator().export_to_json(s)
    return copies


def test_the_notes_are_in_the_game_masters_copy():
    s = generate(canary_profile())
    for name, text in _every_copy(s, players=False).items():
        assert NOTE_BURG in text, name
        assert NOTE_STATE in text, name
        assert NOTE_MARKER in text, name
    assert "From the notes of the world:" in lore_text(s, EN)
    assert "De las notas del mundo:" in lore_text(s, ES)
    assert "About the burg: “CANARY-BURG-NOTE\n  second line”" in lore_text(s, EN)
    assert "About the state (Shas'nek Theocracy): “CANARY-STATE-NOTE”" in lore_text(s, EN)
    assert "Sobre el marcador The Red Boar: «CANARY-MARKER-NOTE»" in lore_text(s, ES)


def test_the_notes_are_never_in_a_copy_for_the_players():
    s = generate(canary_profile())
    secrets = (NOTE_BURG, NOTE_STATE, NOTE_MARKER, "second line", "Province note", "Culture note")
    for name, text in _every_copy(s, players=True).items():
        for secret in secrets:
            assert secret not in text, (name, secret)
        assert "notes of the world" not in text and "notas del mundo" not in text, name
    data = settlement_to_dict(s, players=True)
    assert "notes" not in data["world"]["sheet"]
    assert all("note" not in m for m in data["world"]["sheet"]["markers"])


def test_what_is_public_stays_in_the_players_copy():
    s = generate(canary_profile())
    for name, text in _every_copy(s, players=True).items():
        for public in ("The Red Boar", "Battle of the Ford", "Older Fight"):
            assert public in text, (name, public)
    assert "drakkar" in lore_text(s, EN, players=True)
    assert "prado rojo" in lore_text(s, ES, players=True)


def test_the_notes_are_never_used_in_another_sentence():
    s = generate(canary_profile())
    for narrative in (s.lore.en, s.lore.es):
        for secret in (NOTE_BURG, NOTE_STATE, NOTE_MARKER):
            assert secret not in narrative
    spoken = [h.rumour.en + h.rumour.es + h.truth.en + h.truth.es for h in s.hooks]
    spoken.append(json.dumps(settlement_to_dict(s)["society"], ensure_ascii=False))
    spoken.append(json.dumps(settlement_to_dict(s)["notable_places"], ensure_ascii=False))
    for text in spoken:
        for secret in (NOTE_BURG, NOTE_STATE, NOTE_MARKER):
            assert secret not in text


def test_the_json_keeps_the_sheet_and_drops_what_is_empty():
    s = generate(canary_profile())
    sheet = settlement_to_dict(s)["world"]["sheet"]
    assert set(sheet) == {"arms", "meaning", "notes", "markers", "events"}
    assert sheet["notes"][0] == {"about": "burg", "text": f"{NOTE_BURG}\nsecond line"}
    bare = generate(with_sheet(notes=None, markers=None, events=None))
    kept = settlement_to_dict(bare)["world"]["sheet"]
    assert set(kept) == {"arms", "meaning"}
    assert set(kept["arms"]) == {"field", "division", "ordinaries", "charges"}
    plain = with_sheet(meaning=None, notes=None, markers=None, events=None)
    plain["world"]["sheet"]["arms"] = {"field": "or"}
    assert settlement_to_dict(generate(plain))["world"]["sheet"] == {"arms": {"field": "or"}}


# -- hostile text ----------------------------------------------------------------------------------


HOSTILE = [
    '<script>alert("x")</script> & "quotes" \'single\'',
    "# Not a heading\n## still not\n- not a list\n+ nor this\n1. nor that",
    "[click](javascript:alert(1)) ![img](http://evil.test/x.png)",
    "**bold** _under_ `code` ~~strike~~ <b>tag</b> <img src=x onerror=alert(1)>",
    "---\nname: injected\n---",
    "a | table | row |\n|---|---|",
    "*" * 40 + "\n" + "\\" * 10,
    '</section><section class="master"><h1>x</h1>',
]


@pytest.mark.parametrize("hostile", HOSTILE)
def test_a_hostile_note_is_escaped_in_html_and_markdown(hostile):
    data = profile()
    sheet = data["world"]["sheet"]
    sheet["notes"][0]["text"] = hostile
    sheet["markers"][0]["note"] = hostile
    sheet["markers"][0]["name"] = hostile.replace("\n", " ")[:120]
    sheet["events"][0]["name"] = hostile.replace("\n", " ")[:120]
    s = generate(data)
    html = settlements_html([s])
    assert "<script" not in html and "<img" not in html and "<b>" not in html
    assert html.count("<h1>") == 2  # one title per language, none from the text
    # one master section per language: the text did not open another one
    assert html.count('<section class="master">') == 2
    assert html.count("<section") == html.count("</section>")
    markdown = settlement_markdown(s)
    lines = markdown.split("\n")
    headings = [line for line in lines if line.startswith("#")]
    assert not any("Not a heading" in h or "still not" in h for h in headings)
    assert "\nname: injected" not in markdown
    # every markup character of the text is escaped with a backslash
    assert not re.search(r"(?<!\\)\]\(javascript:", markdown)
    assert not re.search(r"(?<!\\)<(script|img|b)\b", markdown)
    assert "\n- not a list" not in markdown and "\n+ nor this" not in markdown


def test_a_hostile_marker_name_in_the_players_copy_is_escaped_too():
    data = profile()
    data["world"]["sheet"]["markers"][0]["name"] = "<script>alert(1)</script>"
    s = generate(data)
    assert "<script>" not in settlements_html([s], players=True)
    assert r"\<script\>" in settlement_markdown(s, players=True)


# -- what the sheet does not touch -------------------------------------------------------------------


def test_an_empty_sheet_changes_nothing_at_all():
    plain = profile()
    del plain["world"]["sheet"]
    empty = profile()
    empty["world"]["sheet"] = {}
    a, b = generate(plain), generate(empty)
    for lang in (EN, ES):
        assert settlement_full(a, lang) == settlement_full(b, lang)
        assert lore_text(a, lang) == lore_text(b, lang)
    assert settlement_to_dict(a) == settlement_to_dict(b)
    assert EnclaveGenerator().export_to_json(a) == EnclaveGenerator().export_to_json(b)


def test_the_sheet_adds_and_never_overrides_or_rolls():
    plain = profile()
    del plain["world"]["sheet"]
    a, b = generate(plain), generate(profile())
    da, db = settlement_to_dict(a), settlement_to_dict(b)
    for key in da:
        if key in ("lore", "world"):
            continue
        assert da[key] == db[key], key
    assert {k: v for k, v in db["world"].items() if k != "sheet"} == da["world"]
    assert [h.rumour for h in a.hooks] == [h.rumour for h in b.hooks]
    assert [h.truth for h in a.hooks] == [h.truth for h in b.hooks]
    for lang in ("en", "es"):
        old, new = getattr(a.lore, lang), getattr(b.lore, lang)
        assert len(new) > len(old)


@pytest.mark.usefixtures("first_wording")
def test_the_sheet_works_without_the_rest_of_the_world():
    data = profile()
    data["world"] = {
        "generator": "azgaar",
        "version": "1.162.0",
        "port": False,
        "capitalOfState": False,
        "sheet": data["world"]["sheet"],
    }
    s = generate(data)
    assert "Its coat of arms is blazoned" in s.lore.en
    assert "WORLD" in settlement_full(s, EN)


def test_the_web_page_keeps_the_notes_for_the_game_master_only():
    from fantasy_lore import web  # noqa: PLC0415

    text = json.dumps(canary_profile())
    players = web.render(text, "markdown", "en", True, False)
    assert "Coat of arms" in players
    assert NOTE_BURG not in players
    assert NOTE_BURG in web.render(text, "markdown", "en", False, False)


# -- the goldens -------------------------------------------------------------------------------------


def _outputs() -> dict[str, str]:
    s = generate(profile())
    system = EnclaveGenerator()
    return {
        "sheet.json": system.export_to_json(s),
        "sheet.players.json": system.export_to_json(s, players=True),
        "sheet.full.txt": settlement_full(s, EN),
        "sheet.full.es.txt": settlement_full(s, ES),
        "sheet.players.full.txt": settlement_full(s, EN, players=True),
        "sheet.players.full.es.txt": settlement_full(s, ES, players=True),
    }


@pytest.mark.parametrize("file", list(_outputs()))
def test_the_sheet_goldens(file):
    text = _outputs()[file].replace("\r\n", "\n")
    path = GOLDEN / file
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        return
    assert path.exists(), f"{file} is missing; run with UPDATE_SNAPSHOTS=1"
    assert text == path.read_text(encoding="utf-8").replace("\r\n", "\n"), file


def test_the_existing_goldens_have_no_sheet():
    for path in GOLDEN.glob("*.json"):
        if path.name.startswith("sheet"):
            continue
        world = json.loads(path.read_text(encoding="utf-8")).get("world", {})
        assert "sheet" not in world, path.name
