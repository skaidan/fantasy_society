"""Phase 14: the Obsidian vault and the Foundry journal of a whole world (``world --format``)."""

import json
import re
from pathlib import Path

import pytest
from support import check_golden

from fantasy_lore.cli import main
from fantasy_lore.export_notes import build_notes, note_heads
from fantasy_lore.i18n import Language
from fantasy_lore.world_export import export_world
from fantasy_lore.world_run import RunError

DATA = Path(__file__).parent / "data" / "whole"
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "export_tools"
EN, ES = Language.EN, Language.ES
WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]")
UUID = re.compile(r"@UUID\[JournalEntry\.([^\]]+)\]\{")
SECRET = re.compile(r"### (?:Secret|Secreto)\n\n(.+)")


def quiet(_line: str) -> None:
    return None


def run(out: Path, fmt: str, languages=(EN,), **kwargs) -> dict[str, str]:
    export_world(DATA, out, fmt=fmt, languages=languages, say=quiet, **kwargs)
    return {
        p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
        for p in sorted(out.rglob("*"))
        if p.is_file()
    }


@pytest.fixture(scope="module")
def vault(tmp_path_factory):
    return run(tmp_path_factory.mktemp("o") / "v", "obsidian", (EN, ES))


@pytest.fixture(scope="module")
def journal(tmp_path_factory):
    return run(tmp_path_factory.mktemp("f") / "j", "foundry", (EN, ES))


def test_layout_has_an_index_states_towns_and_their_notes(vault):
    assert "en/Index.md" in vault and "es/Índice.md" in vault
    assert "en/Blesia/Blesia.md" in vault
    assert "en/Blesia/Ad Ostia/Ad Ostia.md" in vault
    assert any(p.startswith("en/Blesia/Ad Ostia/People/") for p in vault)
    assert any(p.startswith("es/Blesia/Ad Ostia/Gente/") for p in vault)
    assert any(p.startswith("es/Blesia/Ad Ostia/Facciones/") for p in vault)
    # one note per person of every town
    assert sum(1 for p in vault if p.startswith("en/") and "/People/" in p) > 50


@pytest.mark.parametrize("lang", ["en", "es"])
def test_no_wikilink_dangles_and_paths_are_unique(vault, lang):
    notes = {p[len(lang) + 1 : -3] for p in vault if p.startswith(f"{lang}/")}
    assert len({n.casefold() for n in notes}) == len(notes)
    count = 0
    for path, text in vault.items():
        if not path.startswith(f"{lang}/"):
            continue
        assert text.startswith("---\n")
        for target in WIKILINK.findall(text):
            assert target in notes, (path, target)
            count += 1
    assert count > 1000


def test_towns_link_to_each_other_and_to_the_people_at_both_ends(vault):
    text = vault["en/Blesia/Ad Ostia/Ad Ostia.md"]
    assert "## Linked towns" in text and "## Nearby towns in this world" in text
    assert "[[Shas'nek/Lal'raz/Lal'raz|Lal'raz]]" in text
    person = vault["en/Blesia/Ad Ostia/People/Ilmar Tannor.md"]
    assert "## Ties with other towns" in person
    assert "[[Shas'nek/Lal'raz/People/Ardeva Silsel|Ardeva Silsel]]" in person
    # and the other end links back
    back = vault["en/Shas'nek/Lal'raz/People/Ardeva Silsel.md"]
    assert "[[Blesia/Ad Ostia/People/Ilmar Tannor|Ilmar Tannor]]" in back
    spanish = vault["es/Blesia/Ad Ostia/Ad Ostia.md"]
    assert "## Poblaciones vinculadas" in spanish
    assert "Vínculos con otras poblaciones" in vault["es/Blesia/Ad Ostia/Gente/Ilmar Tannor.md"]


def test_the_same_name_in_two_towns_does_not_clash(tmp_path):
    """A twin of a town (same seed, so the same people; same name and state) gets its id in the
    folder name, and every person is reachable by a path of its own."""
    folder = tmp_path / "twin"
    folder.mkdir()
    for name in ("3-millminster.json", "2-ad-ostia.json"):
        (folder / name).write_text((DATA / name).read_text(encoding="utf-8"), encoding="utf-8")
    profile = json.loads((DATA / "3-millminster.json").read_text(encoding="utf-8"))
    profile["world"]["id"] = 77
    profile["world"]["nearby"] = []
    (folder / "77-millminster.json").write_text(json.dumps(profile), encoding="utf-8")
    out = tmp_path / "v"
    export_world(folder, out, fmt="obsidian", say=quiet)
    files = {p.relative_to(out).as_posix(): p for p in out.rglob("*.md")}
    first = [p for p in files if p.startswith("Launland/Millminster (3)/People/")]
    second = [p for p in files if p.startswith("Launland/Millminster (77)/People/")]
    assert first and len(first) == len(second)
    assert {Path(p).name for p in first} == {Path(p).name for p in second}
    notes = {p[:-3] for p in files}
    for path in files.values():
        for target in WIKILINK.findall(path.read_text(encoding="utf-8")):
            assert target in notes, target
    assert "[[Launland/Millminster (77)/Millminster|" in files["Index.md"].read_text(
        encoding="utf-8"
    )
    # in Foundry the same people have different ids in the two towns
    export_world(folder, tmp_path / "f", fmt="foundry", say=quiet)
    ids = []
    for path in (tmp_path / "f" / "burgs").glob("*.json"):
        ids += [e["_id"] for e in json.loads(path.read_text(encoding="utf-8"))["entries"]]
    assert len(ids) == len(set(ids))


def test_players_copy_has_no_secret(tmp_path, vault):
    players = run(tmp_path / "p", "obsidian", (EN, ES), players=True)
    blob = "\n".join(players.values()).lower()
    assert "for the game master" not in blob and "para el máster" not in blob
    assert "gm: true" not in blob
    secrets = []
    for text in vault.values():
        secrets += SECRET.findall(text)
    assert len(secrets) > 100
    for secret in secrets:
        assert secret.lower() not in blob
    assert "Secret ties" not in blob
    # hidden factions have no note and no link
    assert len(players) < len(vault)


def test_foundry_players_copy_has_no_secret(tmp_path, journal):
    players = run(tmp_path / "p", "foundry", (EN, ES), players=True)
    secret = 'class=\\"secret\\"'  # inside a JSON string
    assert secret not in "".join(players.values())
    assert secret in "".join(journal.values())
    assert all('"default": 2' in t for p, t in players.items() if p.endswith(".json"))


def test_foundry_ids_are_unique_and_every_link_resolves(journal):
    ids: list[str] = []
    for lang in ("en", "es"):
        entry_ids: set[str] = set()
        folder_ids: set[str] = set()
        texts = []
        for path, text in journal.items():
            if not path.startswith(f"{lang}/") or not path.endswith(".json"):
                continue
            data = json.loads(text)
            for folder in data.get("folders", []):
                folder_ids.add(folder["_id"])
                ids.append(folder["_id"])
            for entry in data["entries"]:
                entry_ids.add(entry["_id"])
                ids += [entry["_id"], *(p["_id"] for p in entry["pages"])]
                texts.append(entry["pages"][0]["text"]["content"])
        for entry_text in texts:
            for target in UUID.findall(entry_text):
                assert target in entry_ids, target
        data = json.loads(journal[f"{lang}/index.json"])
        parents = {f["folder"] for f in data["folders"]} - {None}
        assert parents <= folder_ids
        for path, text in journal.items():
            if path.startswith(f"{lang}/burgs/"):
                assert {e["folder"] for e in json.loads(text)["entries"]} <= folder_ids
    assert len(ids) == len(set(ids))
    assert "en/import-macro.js" in journal and "es/burgs/2-ad-ostia.json" in journal


def test_a_state_writes_only_its_towns(tmp_path):
    files = run(tmp_path / "s", "obsidian", state="Launland")
    assert "Launland/Launland.md" in files and not any(p.startswith("Blesia/") for p in files)
    notes = {p[:-3] for p in files}
    for text in files.values():
        for target in WIKILINK.findall(text):
            assert target in notes, target
    index = files["Index.md"]
    assert "Millminster" in index and "Ad Ostia" not in index
    with pytest.raises(RunError):
        export_world(DATA, tmp_path / "x", fmt="obsidian", state="Nowhere", say=quiet)


def test_deterministic(tmp_path):
    for fmt in ("obsidian", "foundry"):
        a = run(tmp_path / f"a-{fmt}", fmt, (EN,), state="Vicia")
        b = run(tmp_path / f"b-{fmt}", fmt, (EN,), state="Vicia")
        assert a == b and a


def test_a_town_has_the_same_path_in_a_state_and_in_the_world(tmp_path, vault):
    files = run(tmp_path / "s", "obsidian", state="Blesia")
    for path in files:
        assert f"en/{path}" in vault


def test_note_heads_are_the_notes_of_build_notes():
    from support import generate as gen

    from fantasy_lore import SettlementType

    s = gen(SettlementType.CITY, 7, None)
    for language in (EN, ES):
        for players in (False, True):
            notes = build_notes(s, language, players=players)
            assert note_heads(s, language, players=players) == tuple(
                (n.key, n.kind, n.title) for n in notes.notes
            )


def test_cli(tmp_path, capsys):
    out = tmp_path / "v"
    args = ["world", str(DATA), "-o", str(out), "-f", "obsidian", "--state", "Thornland"]
    assert main(args) == 0
    assert (out / "Index.md").exists()
    assert main(args) == 2  # not empty
    assert main([*args, "--force", "-l", "both"]) == 0
    assert (out / "es" / "Índice.md").exists()
    assert main(["world", str(DATA), "-o", str(tmp_path / "h"), "-l", "both"]) == 2
    capsys.readouterr()


def test_goldens(vault, journal):
    pick = sorted(p for p in vault if p.count("/") <= 2 and p.endswith(".md"))
    assert "en/Index.md" in pick
    text = "".join(f"=== {name}\n{vault[name]}" for name in pick)
    check_golden(GOLDEN_DIR / "obsidian-world-index.txt", text)
    data = json.loads(journal["en/index.json"])
    check_golden(GOLDEN_DIR / "foundry-world-index.txt", json.dumps(data, indent=2) + "\n")


def _mapped_world(tmp_path: Path) -> Path:
    """A folder with one burg that has a map (so districts) and one that has none."""
    folder = tmp_path / "mapped"
    folder.mkdir()
    (folder / "2-ad-ostia.json").write_text(
        (DATA / "2-ad-ostia.json").read_text(encoding="utf-8"), encoding="utf-8"
    )
    base = json.loads((DATA / "3-millminster.json").read_text(encoding="utf-8"))
    mapped = json.loads(
        (DATA.parents[2].parent / "data" / "city_profiles" / "underhill.json").read_text("utf-8")
    )
    mapped["world"] = {**base["world"], "nearby": []}
    (folder / "3-millminster.json").write_text(json.dumps(mapped), encoding="utf-8")
    return folder


def test_districts_get_notes_in_the_world_vault(tmp_path):
    folder = _mapped_world(tmp_path)
    files = run_folder(folder, tmp_path / "v", "obsidian", (EN, ES))
    for lang, name in (("en", "Districts"), ("es", "Distritos")):
        mine = [p for p in files if f"/{name}/" in p and p.startswith(f"{lang}/")]
        assert mine and all("/Ad Ostia/" not in p for p in mine)  # none for the mapless burg
        assert not any(p.startswith(f"{lang}/") and p.endswith(f"/{name}") for p in files)
        notes = {p[len(lang) + 1 : -3] for p in files if p.startswith(f"{lang}/")}
        for p in mine:
            assert all(t in notes for t in WIKILINK.findall(files[p])), p
        town = next(
            p for p in files if p.startswith(f"{lang}/") and p.endswith("/Underhill/Underhill.md")
        )
        linked = {x for x in WIKILINK.findall(files[town]) if f"/{name}/" in x}
        assert linked == {p[len(lang) + 1 : -3] for p in mine}
    journal = run_folder(folder, tmp_path / "f", "foundry", (EN,))
    entries = []
    for path, text in journal.items():
        if path.startswith("burgs/") or path == "index.json":
            entries += json.loads(text)["entries"]
    ids = {e["_id"] for e in entries}
    assert len(ids) == len(entries)
    for e in entries:
        for target in UUID.findall(e["pages"][0]["text"]["content"]):
            assert target in ids


def run_folder(folder: Path, out: Path, fmt: str, languages=(EN,)) -> dict[str, str]:
    export_world(folder, out, fmt=fmt, languages=languages, say=quiet)
    return {
        p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
        for p in sorted(out.rglob("*"))
        if p.is_file()
    }
