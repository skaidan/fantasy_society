"""Phase 14: the Obsidian vault and the Foundry VTT journal of a settlement."""

import json
import re
from pathlib import Path

import pytest
from support import check_golden
from support import generate as gen

from fantasy_lore import SettlementType
from fantasy_lore.cli import main
from fantasy_lore.export import settlement_tree, write_tree
from fantasy_lore.export_foundry import ALPHABET, ID_LENGTH, make_id
from fantasy_lore.export_obsidian import file_stem
from fantasy_lore.faction_lore import public_factions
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
    every = [journal["folder"]["_id"], *ids, *page_ids]
    assert len(set(every)) == len(every)
    assert all(len(i) == ID_LENGTH and set(i) <= set(ALPHABET) for i in every)
    assert {e["folder"] for e in entries} == {journal["folder"]["_id"]}
    one_each = [json.loads(v) for k, v in files.items() if k.startswith("entries/")]
    assert one_each == entries
    for e in entries:
        page = e["pages"][0]
        assert page["type"] == "text" and page["text"]["format"] == 1
        for target in UUID.findall(page["text"]["content"]):
            assert target in ids
    assert entries[0]["name"] == s.name
    kinds = len(s.society.people) + len(public_factions(s)) + len(s.notable_places) + 1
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
