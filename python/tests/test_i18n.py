"""The bilingual lore: the catalog, the Spanish text and its parity with the English one."""

import logging
import re

import pytest
from support import generate

from fantasy_lore import tables
from fantasy_lore.enclave import EnclaveGenerator, settlement_to_dict
from fantasy_lore.formatting import settlement_full, settlement_summary
from fantasy_lore.i18n import Language, LocalizedText, entry_text, join_es, translate
from fantasy_lore.models import (
    CapitalDetails,
    CityDetails,
    Entry,
    FortificationDetails,
    Settlement,
    SettlementType,
    VillageDetails,
)
from fantasy_lore.prose import variants as prose_more
from fantasy_lore.prose.es import adversity_phrase
from fantasy_lore.society.names import FEMININE, MASCULINE, SURNAMES
from fantasy_lore.translations_es import CATALOG, CONTEXTUAL

SEEDS = range(1, 301)
TOKEN = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")

# English words that are also correct Spanish (or proper names the rulebook keeps)
SHARED_WORDS = {
    # cognates of the professions and the label prose of content version 11
    "magnate", "clan", "cantor", "preceptor", "factor", "inventor", "canon", "formidable",
    "cordial", "laurel", "note", "total",
    # the invented names of the patrons of the festivals, the same in both languages
    "tamsin", "orrel",
    # Spanish verb forms that read as English words
    "ignore", "lame",
    "a", "altar", "animal", "base", "capital", "central", "control", "criminal", "cultural",
    "delta", "dice", "error", "etc", "extra", "formal", "funeral", "habitual", "hay", "imperial",
    "local", "lore", "multicultural", "natural", "neutral", "no", "noble", "normal", "original",
    "popular", "vote", "divide",
    "pie", "plazas", "red", "regional", "regular", "rival", "sale", "sea", "sheriff", "tundra",
    "villa", "vital",
    # cognates that the hooks use
    "cargo", "cruel", "decide", "inspector", "legal", "protector", "real", "triple",
    # cognates that the rumours of content version 4 use
    "actor", "auditor", "benefactor", "collar", "debate", "director", "gas", "ideas",
    "impostor", "incorruptible", "irregular", "mentor", "mental", "metal", "mineral", "nobles",
    "notable", "personal", "sentimental", "solar", "superior", "terrible", "trivial",
    "visible", "vulnerable", "material", "grave",
    # cognates that the names of the factions of content version 10 use
    "club", "graves", "tender", "lee", "robe", "tales", "pillar", "tutor", "temple", "lance", "ante", "figure", "elixir", "harrow", "stern", "varro", "corvin", "orrin", "nell", "tam",
    # cognates that the people use ("verse" is a noun in English and "to see oneself" in Spanish; "son" is a child in English and the verb "to be" in Spanish;
    # "use" and "den" are English words and Spanish subjunctives; "soles" is the soles of boots
    # in English and suns in Spanish; "describe" is the same verb in both)
    "son", "oligarca", "final", "paces", "general", "come", "mayor", "idea", "perfume", "plan", "ritual", "particular", "use", "den", "verse",
    "soles", "describe",
    # cognates and words that read the same in both languages that the notable places of version 8
    # use ("pan" is bread, "sin" is "without", "taller" is a workshop, "me" is "to me", "lean"
    # is "they read")
    "atlas", "considerable", "gong", "lean", "mantel", "me", "mural", "nave", "pan", "panel",
    "pedal", "simple", "sin", "taller",
}  # fmt: skip
ENGLISH_STOPWORDS = {
    "the", "and", "of", "with", "is", "are", "for", "from", "its", "this", "that", "under",
    "which", "by", "in", "at", "an", "has", "have", "was", "or", "to",
}  # fmt: skip


def _tokens(text: str) -> set[str]:
    return {t.lower() for t in TOKEN.findall(text)}


def _strings(value: object) -> list[str]:
    """Every string of a table: labels, descriptions, list items and dict keys."""
    if isinstance(value, Entry):
        return [s for s in (value.label, value.description) if s]
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for k, v in value.items() for s in (*_strings(k), *_strings(v))]
    if isinstance(value, (list, tuple)):
        return [s for item in value for s in _strings(item)]
    return []


# -- the catalog ----------------------------------------------------------------


def test_english_is_returned_as_is() -> None:
    assert translate("Very High", Language.EN) == "Very High"
    assert translate("anything at all", Language.EN, "size") == "anything at all"


def test_spanish_lookup_and_context() -> None:
    assert translate("Coast", Language.ES) == "Costa"
    assert translate("Good", Language.ES, "condition") == "Bueno"  # el estado
    assert translate("Good", Language.ES, "morale") == "Buena"  # la moral
    assert translate("Good", Language.ES, "wealth") == "Buena"  # la riqueza
    assert translate("Small", Language.ES, "size") == "Pequeño"
    assert translate("Small", Language.ES, "garrison_size") == "Pequeña"
    assert translate("Moderate", Language.ES, "crime_rate") == "Moderada"
    assert translate("Moderate", Language.ES, "law_enforcement") == "Moderadas"
    assert translate("Mixed", Language.ES, "leadership") == "Mixto"
    assert translate("Mixed", Language.ES, "demographics") == "Mixta"
    assert translate("Desert", Language.ES, "location") == "Desierto"
    assert translate("Desert", Language.ES, "visitor_flow") == "Desierta"
    assert translate("Library", Language.ES, "landmark") == "Biblioteca"
    assert translate("Library", Language.ES, "shop") == "Librería"
    assert translate("Rich", Language.ES, "wealth") == "Acaudalada"
    assert translate("Rich", Language.ES, "district_character") == "acomodado"


def test_missing_translation_warns_and_keeps_the_text(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        assert translate("Zeppelin Dock", Language.ES) == "Zeppelin Dock"
    assert any("missing translation" in r.getMessage() for r in caplog.records)


def test_localized_text() -> None:
    text = LocalizedText(en="a", es="b")
    assert text.get(Language.EN) == "a"
    assert text.get(Language.ES) == "b"
    assert not LocalizedText()


def test_join_es() -> None:
    assert join_es(["a"]) == "a"
    assert join_es(["a", "b"]) == "a y b"
    assert join_es(["a", "b", "c"]) == "a, b y c"
    assert join_es(["a", "incursión"]) == "a e incursión"
    assert join_es(["a", "hierro"]) == "a y hierro"
    assert join_es(["a", "hipódromo"]) == "a e hipódromo"


def test_every_string_of_tables_py_is_translated() -> None:
    contextual = {english for english, _ in CONTEXTUAL}
    names = [n for n in dir(tables) if n.isupper()]
    assert len(names) > 60
    missing = {
        (name, s)
        for name in names
        for s in _strings(getattr(tables, name))
        if s not in CATALOG and s not in contextual
    }
    assert not missing, f"untranslated strings in tables.py: {sorted(missing)}"


def test_contextual_entries_have_a_plain_fallback() -> None:
    assert {english for english, _ in CONTEXTUAL} <= set(CATALOG)


def test_spanish_catalog_has_no_obvious_english_leftovers() -> None:
    for english, spanish in CATALOG.items():
        assert spanish.strip() == spanish and spanish, english
        words = _tokens(spanish) - SHARED_WORDS
        assert not words & ENGLISH_STOPWORDS, (english, spanish)


# -- generated settlements -----------------------------------------------------


@pytest.fixture(scope="module", params=list(SettlementType), ids=lambda t: t.name)
def settlements(request: pytest.FixtureRequest) -> list[Settlement]:
    """The settlements of one type: the tests that use them run once for each type."""
    return [generate(request.param, seed) for seed in SEEDS]


@pytest.mark.parametrize("part", range(3))  # the seeds are dealt in three, to spread the work
@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
def test_no_missing_translation_in_generated_output(
    caplog: pytest.LogCaptureFixture, stype: SettlementType, part: int
) -> None:
    with caplog.at_level(logging.WARNING):
        for seed in SEEDS[part::3]:
            s = generate(stype, seed)
            settlement_full(s, Language.ES)
            settlement_summary(s, Language.ES)
    missing = [r.getMessage() for r in caplog.records if "missing translation" in r.getMessage()]
    assert not missing, sorted(set(missing))


FOUNDER_NAME = re.compile(rf"\b(?:{'|'.join(FEMININE + MASCULINE)}) (?:{'|'.join(SURNAMES)})\b")


def _without_names(s: Settlement, text: str) -> str:
    """Without the name of the settlement and the invented names of its people (the same in
    both languages by design)."""
    text = text.replace(s.name, "")
    names = {m.name for f in s.society.families for m in f.members}
    names |= {f.surname for f in s.society.families}
    for name in sorted(names, key=len, reverse=True):
        text = text.replace(name, "")
    # the founder in the short history, a person of long ago with a given name and a surname
    return FOUNDER_NAME.sub("", text)


def test_spanish_lore_has_no_leftover_english(settlements: list[Settlement]) -> None:
    for s in settlements:
        for text in (s.lore.es, settlement_full(s, Language.ES)):
            # the name is the same in both languages by design, and may hold English words
            words = _tokens(_without_names(s, text))
            assert not words & ENGLISH_STOPWORDS, (s.name, s.seed, words & ENGLISH_STOPWORDS)
            # words that read the same in both languages must be known cognates
            same = _tokens(_without_names(s, s.lore.en)) & words - SHARED_WORDS
            assert not same, (s.settlement_type.name, s.seed, same)


def _numbers(text: str) -> list[str]:
    return sorted(re.findall(r"\d+", text))


def _sections(text: str) -> int:
    return len(re.findall(r"^[A-ZÁÉÍÓÚÑ &]{4,}:", text, flags=re.M))


def _listed(s: Settlement) -> list[tuple[str, str]]:
    """(item, context) of every list whose items the lore of ``s`` names."""
    d = s.details
    stype = s.settlement_type
    items: list[tuple[str, str]] = []
    if stype is SettlementType.CAPITAL:
        assert isinstance(d, CapitalDetails)
        items += [(i, "government_building") for i in d.government_buildings]
        items += [(i, "landmark") for i in d.landmarks]
        return items  # shops, services and worship are only counted in the capital lore
    shops = s.shops[:10] if stype is SettlementType.CITY else s.shops
    if stype is SettlementType.FORTIFICATION:
        assert isinstance(d, FortificationDetails)
        shops = s.shops[:2]
        items += [(i, "military_feature") for i in d.military_features[:3]]
        items += [(i, "support_feature") for i in d.support_features]
        items += [(s.worship_places[0], "worship")]
    else:
        items += [(i, "worship") for i in s.worship_places]
    if isinstance(d, CityDetails):
        items += [(i, "landmark") for i in d.landmarks]
    return [*items, *((i, "shop") for i in shops), *((i, "service") for i in s.services)]


def test_both_languages_carry_the_same_facts(settlements: list[Settlement]) -> None:
    for s in settlements:
        en, es = s.lore.en, s.lore.es
        assert _numbers(en) == _numbers(es), (s.settlement_type.name, s.seed)
        assert _sections(en) == _sections(es), (s.settlement_type.name, s.seed)
        spanish = es.lower()
        for item, context in _listed(s):
            options = [translate(item, Language.ES, context)]
            if s.settlement_type is SettlementType.FORTIFICATION:  # content 11: more phrases
                for table in (
                    "FORTIFICATION_FEATURES",
                    "FORTIFICATION_PROVISIONS",
                    "FORTIFICATION_WORSHIP",
                ):
                    options += prose_more.MORE_ES[table].get(item, ())
            assert any(o.lower() in spanish for o in options), (s.seed, item)
        if isinstance(s.details, VillageDetails):
            assert str(len(s.details.adversities)) in es or not s.details.adversities
            for adversity in s.details.adversities:
                assert adversity_phrase(adversity, s).lower() in spanish
        if isinstance(s.details, CityDetails):
            for district in s.districts:
                assert translate(district.name, Language.ES, "district") in es


def test_spanish_lore_is_written_with_accents_and_enye() -> None:
    missing = set("ÓÜÑñáéíóú")
    for seed in SEEDS:
        for stype in SettlementType:
            missing -= set(generate(stype, seed).lore.es)
            if not missing:
                return  # every character has been seen: no need for the other settlements
    assert not missing


def test_generated_names_are_the_same_in_both_languages(system: EnclaveGenerator) -> None:
    headings = {
        SettlementType.TRADING_POST: ("Trading Post", "Puesto comercial"),
        SettlementType.VILLAGE: ("Village", "Pueblo"),
        SettlementType.VILLA: ("Villa", "Villa"),
        SettlementType.CITY: ("City", "Ciudad"),
        SettlementType.CAPITAL: ("Capital", "Capital"),
        SettlementType.FORTIFICATION: ("Fortification", "Fortificación"),
    }
    for stype, (en, es) in headings.items():
        s = system.generate_settlement(stype, seed=42)
        assert s.lore.en.startswith(f"{en}: {s.name}")
        assert s.lore.es.startswith(f"{es}: {s.name}")
        assert s.name in settlement_full(s, Language.ES)
        assert "#" not in s.name


def test_user_given_names_are_never_translated(system: EnclaveGenerator) -> None:
    for stype in SettlementType:
        s = system.generate_settlement(stype, name="Eldoria", seed=42)
        assert s.name == "Eldoria"
        assert "Eldoria" in s.lore.en
        assert "Eldoria" in s.lore.es
        assert "ENCLAVE: Eldoria" in settlement_full(s, Language.ES)
    # a name that looks like a type word in another language is kept as well
    s = system.generate_settlement(SettlementType.CITY, name="Ciudad #5", seed=42)
    assert s.name == "Ciudad #5" and "Ciudad: Ciudad #5" in s.lore.es


@pytest.mark.usefixtures("first_wording")
def test_both_languages_come_from_the_same_rolls(system: EnclaveGenerator) -> None:
    # the English lore is exactly what the generator wrote before the Spanish one existed
    s = system.generate_settlement(SettlementType.FORTIFICATION, seed=42)
    assert s.lore.en.startswith(
        f"Fortification: {s.name} - Long-standing well-established fortification"
    )
    assert s.lore.es.startswith(
        f"Fortificación: {s.name} - Fortificación consolidada con una larga trayectoria"
    )
    assert "67" in s.lore.en and "67" in s.lore.es


def test_json_carries_both_languages(system: EnclaveGenerator) -> None:
    for stype in SettlementType:
        s = system.generate_settlement(stype, seed=7)
        data = settlement_to_dict(s)
        assert data["lore"] == {"en": s.lore.en, "es": s.lore.es}
        assert data["lore"]["es"] != data["lore"]["en"]
        # every other field stays canonical English data
        assert data["location"]["label"] == s.location.label
        assert data["name"] == s.name


def test_spanish_report_is_complete(settlements: list[Settlement]) -> None:
    # every hundredth settlement of the list of all the types (the types, in order, one after
    # the other), here the ones that belong to this type
    offset = list(SettlementType).index(settlements[0].settlement_type) * len(SEEDS)
    step = len(SEEDS) // 3
    for s in settlements[(-offset) % step :: step]:
        english, spanish = settlement_full(s), settlement_full(s, Language.ES)
        assert english.count("\n") + 1 == spanish.count("\n") + 1
        assert _numbers(english.split("NARRATIVE")[0]) == _numbers(spanish.split("RELATO")[0])
        assert "SETTLEMENT" not in spanish and "ENCLAVE" in spanish
        # the labels of the report are aligned whatever their length
        for line in spanish.split("MODIFICADORES")[0].splitlines():
            match = re.match(r"^  ([^\s:][^:]*):( +)\S", line)
            if match and not line.startswith(("    ", "  - ")):
                assert len(match.group(1)) + 1 + len(match.group(2)) == 27, line


def test_entry_text_styles() -> None:
    entry = Entry("Low", "Rare crime")
    assert entry_text(entry, Language.EN) == "Low - Rare crime"
    assert entry_text(entry, Language.ES, "crime_rate") == "Baja - Delincuencia escasa"
    assert entry_text(entry, Language.ES, "crime_rate", style="paren") == (
        "Baja (Delincuencia escasa)"
    )


def _labels(table: list) -> set[str]:
    """Every Entry label inside a (possibly nested) weighted table."""

    def walk(node: object) -> list[str]:
        if isinstance(node, Entry):
            return [node.label]
        if isinstance(node, (tuple, list)):
            return [label for child in node for label in walk(child)]
        return []

    return set(walk(table))


def test_every_table_label_has_a_spanish_phrase() -> None:
    from fantasy_lore.prose import es as p

    labelled = [
        (p.TRADING_POST_VISITORS_ES, tables.TRADING_POST_VISITOR_FLOW),
        (p.TRADING_POST_CONDITION_ES, tables.TRADING_POST_CONDITION),
        (p.TRADING_POST_ATTITUDE_ES, tables.TRADING_POST_ATTITUDE),
        (p.VILLAGE_PRODUCTION_ES, tables.VILLAGE_PRODUCTION),
        (p.VILLAGE_DEMOGRAPHICS_ES, tables.VILLAGE_DEMOGRAPHICS),
        (p.VILLAGE_DENSITY_ES, tables.VILLAGE_POPULATION_DENSITY),
        (p.VILLAGE_WEALTH_ES, tables.VILLAGE_WEALTH),
        (p.VILLAGE_ATTITUDE_ES, tables.VILLAGE_ATTITUDE),
        (p.VILLAGE_ADVERSITY_KINDS_ES, tables.VILLAGE_ADVERSITY_KINDS),
        (p.VILLAGE_ADVERSITY_SEVERITY_ES, tables.VILLAGE_ADVERSITY_SEVERITY),
        (p.FORTIFICATION_SIZE_ES, tables.FORTIFICATION_SIZE),
        (p.FORTIFICATION_AGE_ES, tables.FORTIFICATION_AGE),
        (p.FORTIFICATION_PURPOSE_ES, tables.FORTIFICATION_PURPOSE),
        (p.FORTIFICATION_COMMAND_ES, tables.FORTIFICATION_COMMANDER_TYPE),
        (p.FORTIFICATION_CONDITION_ES, tables.FORTIFICATION_CONDITION),
        (p.FORTIFICATION_MORALE_ES, tables.FORTIFICATION_MORALE),
        (p.FORTIFICATION_RELATIONS_ES, tables.FORTIFICATION_RELATIONS),
    ]
    from fantasy_lore.prose import en as e

    labelled += [
        (p.FORTIFICATION_GARRISON_ES, tables.FORTIFICATION_GARRISON),
        (p.FORTIFICATION_SPECIALTY_ES, tables.FORTIFICATION_SPECIALTY),
        (p.FORTIFICATION_VISITORS_ES, tables.FORTIFICATION_VISITOR_FLOW),
        (p.FORTIFICATION_CRIME_ES, tables.FORTIFICATION_CRIME_RATE),
        (p.FORTIFICATION_WEALTH_ES, tables.FORTIFICATION_WEALTH),
        (e.TRADING_POST_VISITORS_EN, tables.TRADING_POST_VISITOR_FLOW),
        (e.TRADING_POST_CONDITION_EN, tables.TRADING_POST_CONDITION),
        (e.TRADING_POST_ATTITUDE_EN, tables.TRADING_POST_ATTITUDE),
        (e.VILLAGE_PRODUCTION_EN, tables.VILLAGE_PRODUCTION),
        (e.VILLAGE_DEMOGRAPHICS_EN, tables.VILLAGE_DEMOGRAPHICS),
        (e.VILLAGE_DENSITY_EN, tables.VILLAGE_POPULATION_DENSITY),
        (e.VILLAGE_WEALTH_EN, tables.VILLAGE_WEALTH),
        (e.VILLAGE_ATTITUDE_EN, tables.VILLAGE_ATTITUDE),
        (e.VILLAGE_ADVERSITY_KINDS_EN, tables.VILLAGE_ADVERSITY_KINDS),
        (e.VILLAGE_ADVERSITY_SEVERITY_EN, tables.VILLAGE_ADVERSITY_SEVERITY),
        (e.FORTIFICATION_SIZE_EN, tables.FORTIFICATION_SIZE),
        (e.FORTIFICATION_AGE_EN, tables.FORTIFICATION_AGE),
        (e.FORTIFICATION_PURPOSE_EN, tables.FORTIFICATION_PURPOSE),
        (e.FORTIFICATION_GARRISON_EN, tables.FORTIFICATION_GARRISON),
        (e.FORTIFICATION_COMMAND_EN, tables.FORTIFICATION_COMMANDER_TYPE),
        (e.FORTIFICATION_SPECIALTY_EN, tables.FORTIFICATION_SPECIALTY),
        (e.FORTIFICATION_CONDITION_EN, tables.FORTIFICATION_CONDITION),
        (e.FORTIFICATION_MORALE_EN, tables.FORTIFICATION_MORALE),
        (e.FORTIFICATION_RELATIONS_EN, tables.FORTIFICATION_RELATIONS),
        (e.FORTIFICATION_VISITORS_EN, tables.FORTIFICATION_VISITOR_FLOW),
        (e.FORTIFICATION_CRIME_EN, tables.FORTIFICATION_CRIME_RATE),
        (e.FORTIFICATION_WEALTH_EN, tables.FORTIFICATION_WEALTH),
    ]
    for phrases, table in labelled:
        missing = _labels(table) - set(phrases)
        assert not missing, missing

    features = set(tables.FORTIFICATION_MILITARY_FEATURES) | set(
        tables.FORTIFICATION_SUPPORT_FEATURES
    )
    assert features <= set(p.FORTIFICATION_FEATURES_ES)
    provisions = set(tables.FORTIFICATION_SERVICES) | set(tables.FORTIFICATION_SHOPS)
    assert provisions <= set(p.FORTIFICATION_PROVISIONS_ES)
    assert set(tables.FORTIFICATION_WORSHIP_PLACES) <= set(p.FORTIFICATION_WORSHIP_ES)


def test_spanish_heading_states_the_type_for_every_name(system: EnclaveGenerator) -> None:
    auto = system.generate_settlement(SettlementType.VILLAGE, seed=5)
    assert auto.lore.es.startswith(f"Pueblo: {auto.name}")
    named = system.generate_settlement(SettlementType.VILLAGE, name="Robledal", seed=5)
    assert named.lore.es.startswith("Pueblo: Robledal")
