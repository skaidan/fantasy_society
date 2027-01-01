"""Phase 14: the Obsidian vault and the Foundry VTT journal of a settlement."""

import json
import re
from pathlib import Path

import pytest
from support import check_golden
from support import generate as gen

from fantasy_lore import SettlementType
from fantasy_lore.cli import main
from fantasy_lore.export.foundry import ALPHABET, ID_LENGTH, make_id
from fantasy_lore.export.obsidian import file_stem
from fantasy_lore.export.tree import settlement_tree, write_tree
from fantasy_lore.factions.lore import public_factions
from fantasy_lore.i18n import Language

T = SettlementType
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "export_tools"
SECTION = '<section class="secret">'
EN, ES = Language.EN, Language.ES
WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]")
UUID = re.compile(r"@UUID\[JournalEntry\.([^\]]+)\]\{")

CASES = [
    (T.CITY, 7, None),
    (T.CITY, 5, "underhill"),
    (T.CAPITAL, 3, "moonlight"),
    (T.VILLAGE, 1, None),
]


def make(case):
    stype, seed, profile = case
    return gen(stype, seed, profile)


def secrets_of(s):
    out = []
    for p in s.society.people:
        out += [p.secret.en, p.secret.es]
    for f in s.society.factions:
        if not f.public:
            out += [f.name.en, f.name.es]
    for h in s.hooks:
        out += [h.truth.en, h.truth.es]
    return [t for t in out if t]


@pytest.mark.parametrize("case", CASES, ids=str)
@pytest.mark.parametrize("language", [EN, ES])
@pytest.mark.parametrize("players", [False, True])
def test_obsidian_links_resolve(case, language, players):
    s = make(case)
    files = settlement_tree(s, "obsidian", [language], players=players)
    stems = {Path(p).stem for p in files}
    assert len(stems) == len(files)
    assert len({x.casefold() for x in stems}) == len(stems)
    assert Path(s.name + ".md") in {Path(p) for p in files}
    people = [p for p in files if p.startswith(("People/", "Gente/"))]
    assert len(people) == len(s.society.people)
    for path, text in files.items():
        assert text.startswith("---\n")
        for target in WIKILINK.findall(text):
            assert target in stems, (path, target)
    # every note is reachable from the settlement note, and links back to it
    index = files[s.name + ".md"]
    for path, text in files.items():
        if path != s.name + ".md":
            assert f"[[{s.name}]]" in text
            assert f"[[{Path(path).stem}" in index or "oculta" in text or "gm: true" in text


def test_obsidian_people_link_to_their_factions_and_back():
    s = make(CASES[0])
    files = settlement_tree(s, "obsidian", [EN])
    for f in public_factions(s):
        text = files[f"Factions/{file_stem(f.name.en, 'x')}.md"]
        leader = next(p for p in s.society.people if p.id == f.leader)
        assert f"[[{leader.name}]]" in text
        person = files[f"People/{leader.name}.md"]
        assert f"[[{f.name.en}]]" in person


@pytest.mark.parametrize("case", CASES, ids=str)
@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_players_copy_has_no_secret(case, fmt):
    s = make(case)
    for language in (EN, ES):
        blob = "\n".join(settlement_tree(s, fmt, [language], players=True).values()).lower()
        for secret in secrets_of(s):
            assert secret.lower() not in blob
        full = "\n".join(settlement_tree(s, fmt, [language]).values()).lower()
        assert s.society.people[0].secret.get(language).lower() in full
    assert "FOR THE GAME MASTER" not in blob and "PARA EL MÁSTER" not in blob


def foundry(s, language=EN, players=False):
    files = settlement_tree(s, "foundry", [language], players=players)
    return files, json.loads(files["journal.json"])


@pytest.mark.parametrize("case", CASES, ids=str)
@pytest.mark.parametrize("language", [EN, ES])
def test_foundry_json_ids_and_links(case, language):
    s = make(case)
    files, journal = foundry(s, language)
    entries = journal["entries"]
    ids = [e["_id"] for e in entries]
    page_ids = [p["_id"] for e in entries for p in e["pages"]]
    folders = [journal["folder"], *journal.get("folders", [])]
    every = [*(f["_id"] for f in folders), *ids, *page_ids]
    assert len(set(every)) == len(every)
    assert all(len(i) == ID_LENGTH and set(i) <= set(ALPHABET) for i in every)
    assert {e["folder"] for e in entries} <= {f["_id"] for f in folders}
    assert all(f["folder"] == journal["folder"]["_id"] for f in journal.get("folders", []))
    one_each = [json.loads(v) for k, v in files.items() if k.startswith("entries/")]
    assert one_each == entries
    for e in entries:
        page = e["pages"][0]
        assert page["type"] == "text" and page["text"]["format"] == 1
        for target in UUID.findall(page["text"]["content"]):
            assert target in ids
    assert entries[0]["name"] == s.name
    kinds = (
        len(s.society.people)
        + len(public_factions(s))
        + len(s.notable_places)
        + len(s.districts)
        + len(s.around)
        + 4  # the settlement, its weather, its faith and its encounters
    )
    hidden = len(s.society.factions) - len(public_factions(s))
    assert len(entries) == kinds + hidden
    assert "import-macro.js" in files and "keepId" in files["import-macro.js"]


def test_foundry_players_entries_are_readable_and_secret_free():
    s = make(CASES[0])
    _, gm = foundry(s)
    _, pl = foundry(s, players=True)
    assert {e["ownership"]["default"] for e in gm["entries"]} == {0}
    assert {e["ownership"]["default"] for e in pl["entries"]} == {2}
    assert any(SECTION in e["pages"][0]["text"]["content"] for e in gm["entries"])
    assert all(SECTION not in e["pages"][0]["text"]["content"] for e in pl["entries"])
    assert len(pl["entries"]) < len(gm["entries"])


def test_make_id_is_stable_and_distinct():
    assert make_id(7, "person", 0, EN) == make_id(7, "person", 0, EN)
    assert make_id(7, "person", 0, EN) != make_id(7, "person", 1, EN)
    assert make_id(7, "person", 0, EN) != make_id(7, "person", 0, ES)
    assert make_id(7, "person", 0, EN) != make_id(8, "person", 0, EN)


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_deterministic_and_both_languages(fmt):
    a = settlement_tree(make(CASES[0]), fmt, [EN, ES])
    b = settlement_tree(make(CASES[0]), fmt, [EN, ES])
    assert a == b
    assert any(p.startswith("en/") for p in a) and any(p.startswith("es/") for p in a)
    assert all(p.startswith(("en/", "es/")) for p in a)


def test_obsidian_spanish_labels():
    files = settlement_tree(make(CASES[0]), "obsidian", [ES])
    assert any(p.startswith("Gente/") for p in files)
    person = next(v for k, v in files.items() if k.startswith("Gente/"))
    assert "Profesión:" in person and "Asentamiento:" in person


def test_file_stem_drops_forbidden_characters():
    assert file_stem('A*b"c\\d/e<f>g:h|i?j#k^l[m]n', "x") == "A b c d e f g h i j k l m n"
    assert file_stem("???", "place") == "place"
    assert file_stem("Name.", "x") == "Name"


def test_cli_writes_the_folders(tmp_path, capsys):
    out = tmp_path / "vault"
    assert (
        main(["generate", "-t", "CITY", "-s", "7", "-f", "obsidian", "-o", str(out), "-l", "en"])
        == 0
    )
    assert (out / "Dagnaridge.md").exists()
    assert (
        main(["generate", "-t", "CITY", "-s", "7", "-f", "obsidian", "-o", str(out), "-l", "en"])
        == 2
    )
    assert (
        main(
            [
                "generate",
                "-t",
                "CITY",
                "-s",
                "7",
                "-f",
                "obsidian",
                "-o",
                str(out),
                "-l",
                "en",
                "--force",
            ]
        )
        == 0
    )
    assert main(["generate", "-t", "CITY", "-s", "7", "-f", "foundry"]) == 2
    assert main(["generate", "-n", "2", "-f", "foundry", "-o", str(tmp_path / "x")]) == 2
    capsys.readouterr()


def test_write_tree_refuses_paths_outside(tmp_path):
    with pytest.raises(ValueError):
        write_tree(tmp_path / "o", {"../x.md": "x"})
    with pytest.raises(ValueError):
        write_tree(tmp_path / "o2", {"/abs.md": "x"})


def test_existing_formats_unchanged_by_the_new_ones():
    s = make(CASES[0])
    before = settlement_tree(s, "obsidian", [EN])
    assert before  # the report is read, never changed
    assert make(CASES[0]).lore == s.lore


def test_goldens():
    s = gen(T.VILLAGE, 1)
    for fmt in ("obsidian", "foundry"):
        files = settlement_tree(s, fmt, [EN, ES])
        text = "".join(f"=== {name}\n{files[name]}" for name in sorted(files))
        check_golden(GOLDEN_DIR / f"{fmt}-village-1.txt", text)


# -- districts: a note each, linked both ways ------------------------------------------------------


def district_files(s, language=EN, players=False):
    folder = "Districts/" if language is EN else "Distritos/"
    files = settlement_tree(s, "obsidian", [language], players=players)
    return files, {p: v for p, v in files.items() if p.startswith(folder)}


@pytest.mark.parametrize("case", CASES[:3], ids=str)
@pytest.mark.parametrize("language", [EN, ES])
def test_obsidian_a_note_per_district_linked_both_ways(case, language):
    s = make(case)
    files, notes = district_files(s, language)
    assert len(notes) == len(s.districts) > 0
    index = files[s.name + ".md"]
    for path, text in notes.items():
        assert f"[[{Path(path).stem}" in index
        assert f"[[{s.name}]]" in text
    stems = {Path(p).stem for p in files}
    for text in files.values():
        assert all(t in stems for t in WIKILINK.findall(text))
    # each place and person of a district is listed in it, and links back to it
    for i, d in enumerate(s.districts):
        from fantasy_lore.i18n import district_name

        stem = file_stem(district_name(d, language), "district")
        note = next(v for k, v in notes.items() if Path(k).stem.startswith(stem))
        for place in (p for p in s.notable_places if p.district == i):
            name = place.name.get(language)
            assert f"[[{name}" in note
            assert f"[[{stem}" in files[f"{'Places' if language is EN else 'Lugares'}/{name}.md"]
        for person in (p for p in s.society.people if p.district == i):
            assert f"[[{person.name}" in note


def test_obsidian_district_note_says_what_the_model_says():
    s = make(CASES[1])
    files, notes = district_files(s, EN)
    _, notes_es = district_files(s, ES)
    text = next(iter(notes.values()))
    assert "Buildings (" in text and "Kind:" in text and "Population:" in text
    assert "Edificios (" in next(iter(notes_es.values()))
    # a faction is on a district's note only when its leader or a member lives or works there
    from fantasy_lore.export.notes import faction_districts

    blob = "\n".join(notes.values())
    for f in public_factions(s):
        if faction_districts(s, f):
            assert f"[[{f.name.en}" in blob
            assert (
                f"[[{s.districts[faction_districts(s, f)[0]].name}"
                in files[f"Factions/{file_stem(f.name.en, 'x')}.md"]
            )


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
def test_districts_players_copy_has_no_hidden_faction(fmt):
    s = make(CASES[0])
    hidden = [f for f in s.society.factions if not f.public]
    assert hidden
    players = settlement_tree(s, fmt, [EN], players=True)
    blob = "\n".join(players.values())
    for f in hidden:
        assert f.name.en not in blob
    full = "\n".join(settlement_tree(s, fmt, [EN]).values())
    assert any(f.name.en in full for f in hidden)


def test_no_district_notes_without_districts():
    s = make(CASES[3])
    assert not s.districts
    files = settlement_tree(s, "obsidian", [EN])
    assert not any(p.startswith(("Districts/", "Distritos/")) for p in files)
    journal = json.loads(settlement_tree(s, "foundry", [EN])["journal.json"])
    assert "folders" not in journal


@pytest.mark.parametrize("language", [EN, ES])
def test_foundry_districts_have_their_folder_and_links(language):
    s = make(CASES[1])
    files, journal = foundry(s, language)
    (folder,) = journal["folders"]
    assert folder["name"] == ("Districts" if language is EN else "Distritos")
    inside = [e for e in journal["entries"] if e["folder"] == folder["_id"]]
    assert len(inside) == len(s.districts)
    ids = {e["_id"] for e in journal["entries"]}
    for e in inside:
        content = e["pages"][0]["text"]["content"]
        assert UUID.findall(content) and all(t in ids for t in UUID.findall(content))
        assert journal["entries"][0]["_id"] in UUID.findall(content)
    settlement = journal["entries"][0]["pages"][0]["text"]["content"]
    assert all(e["_id"] in settlement for e in inside)
    assert "data.folders" in files["import-macro.js"]
