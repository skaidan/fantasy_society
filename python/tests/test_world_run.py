"""``fantasy-lore world``: a folder of profiles written as one linked set of pages and an index.

The profiles are in ``tests/data/whole``: ``fantasy-city world`` wrote them from the small Azgaar
fixtures of the TypeScript tests, with the nearest burgs of each one.
"""

import json
import os
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path

import pytest
from support import check_golden

from fantasy_lore.cli import main
from fantasy_lore.i18n import Language
from fantasy_lore.world.run import RunError, run_world, safe_stem

DATA = Path(__file__).parent / "data" / "whole"
GOLDEN = Path(__file__).parent / "snapshots" / "whole"
SCHEMA_FILE = Path(__file__).resolve().parents[2] / "data" / "city_profiles"
EXTENSION = {"html": "html", "markdown": "md", "json": "json"}


def quiet(_line: str) -> None:
    return None


def run(out: Path, **kwargs):
    kwargs.setdefault("say", quiet)
    return run_world(DATA, out, **kwargs)


def copy_profiles(target: Path) -> Path:
    shutil.copytree(DATA, target)
    return target


def names(folder: Path) -> list[str]:
    return sorted(p.name for p in folder.iterdir())


def ties_of(folder: Path, stem: str) -> list[dict]:
    return json.loads((folder / f"{stem}.json").read_text(encoding="utf-8")).get("ties", [])


# -- what is written ----------------------------------------------------------------------------


@pytest.mark.parametrize("fmt", ["html", "markdown", "json"])
def test_one_page_per_burg_and_an_index(tmp_path, fmt):
    result = run(tmp_path / "out", fmt=fmt)
    ext = EXTENSION[fmt]
    states = ("blesia", "launland", "shas-nek", "thornland", "vicia")
    expected = [f"index.{ext}"] + [f"{p.stem}.{ext}" for p in DATA.glob("*.json")]
    provinces = (
        "blesia-condica", "blesia-osshishass", "launland-houndshire", "launland-millminster",
        "shas-nek-lal-raz", "thornland-edredia", "vicia-humile-forum", "vicia-vigdiszar",
    )  # fmt: skip
    expected += [f"province-{p}.{ext}" for p in provinces]
    expected = sorted(expected + [f"state-{s}.{ext}" for s in states])
    assert names(tmp_path / "out") == expected
    assert (result.written, result.errors, result.skipped) == (8, 0, 0)


def test_the_index_groups_by_state_with_the_capital_first(tmp_path):
    run(tmp_path, fmt="json", language=Language.EN, force=True)
    index = json.loads((tmp_path / "index.json").read_text(encoding="utf-8"))
    states = {s["name"]: s for s in index["states"]}
    assert set(states) >= {"Blesia", "Shas'nek", "Vicia"}
    assert states["Blesia"]["count"] == 2
    provinces = states["Blesia"]["provinces"]
    assert [p["name"] for p in provinces] == ["Condica", "Osshishass"]
    assert provinces[0]["settlements"][0]["capital"] is True
    assert [s["name"] for s in index["states"]] == sorted(states)


def test_a_page_links_back_to_the_index_and_to_the_towns_that_are_in_the_run(tmp_path):
    run(tmp_path, fmt="json")
    page = json.loads((tmp_path / "1-lal-raz.json").read_text(encoding="utf-8"))
    assert page["links"]["index"] == "index.json"
    files = {n["id"]: n["file"] for n in page["links"]["nearby"]}
    assert files[16] == "16-zassen.json"
    assert len(files) == 5


def test_a_state_run_links_only_to_towns_that_are_in_it(tmp_path):
    run(tmp_path, fmt="json", state="Shas'nek")
    assert "1-lal-raz.json" in names(tmp_path)
    assert "16-zassen.json" not in names(tmp_path)
    page = json.loads((tmp_path / "1-lal-raz.json").read_text(encoding="utf-8"))
    for link in page["links"]["nearby"]:
        assert (tmp_path / link["file"]).exists()


def test_an_unknown_state_is_a_usage_error_naming_the_states(tmp_path):
    with pytest.raises(RunError) as caught:
        run(tmp_path / "out", state="Nowhere")
    assert caught.value.code == 2
    assert "Blesia" in str(caught.value)


# -- every link resolves ------------------------------------------------------------------------


class Hrefs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "href" and value:
                self.hrefs.append(value)
            if key == "id" and value:
                self.ids.add(value)


def local_targets(text: str, fmt: str) -> tuple[list[str], set[str]]:
    if fmt == "html":
        parser = Hrefs()
        parser.feed(text)
        return parser.hrefs, parser.ids
    links = re.findall(r"\]\(([^)\s]+)\)", text)
    return links, set(re.findall(r'<a id="([^"]+)">', text))


@pytest.mark.parametrize("fmt", ["html", "markdown"])
@pytest.mark.parametrize("language", [Language.EN, Language.ES])
def test_every_local_link_resolves(tmp_path, fmt, language):
    run(tmp_path, fmt=fmt, language=language)
    count = 0
    for page in tmp_path.iterdir():
        hrefs, own_ids = local_targets(page.read_text(encoding="utf-8"), fmt)
        for href in hrefs:
            if re.match(r"[a-z]+:", href):
                continue
            count += 1
            file, _, fragment = href.partition("#")
            target = tmp_path / file if file else page
            assert target.exists(), f"{page.name}: {href}"
            if fragment:
                text = target.read_text(encoding="utf-8")
                ids = own_ids if target == page else local_targets(text, fmt)[1]
                assert fragment in ids, f"{page.name}: {href}"
    assert count > 20


def test_html_pages_are_static_without_script_or_remote_resources(tmp_path):
    run(tmp_path, fmt="html")
    for page in tmp_path.iterdir():
        text = page.read_text(encoding="utf-8").lower()
        assert "<script" not in text
        assert "http://" not in text and "https://" not in text


# -- ties are told in both towns ------------------------------------------------------------------


def test_each_tie_is_told_in_both_towns_with_the_same_kind(tmp_path):
    run(tmp_path, fmt="json")
    by_town = {p.stem: ties_of(tmp_path, p.stem) for p in DATA.glob("*.json")}
    ids = {int(stem.split("-")[0]): stem for stem in by_town}
    pairs = 0
    for stem, ties in by_town.items():
        mine = int(stem.split("-")[0])
        for tie in ties:
            other = by_town[ids[tie["town_id"]]]
            back = [t for t in other if t["town_id"] == mine and t["kind"] == tie["kind"]]
            assert back, f"{stem} -> {tie['town']} ({tie['kind']}) is not told back"
            pairs += 1
    assert pairs > 10


def test_no_town_has_more_than_four_ties_and_no_pair_more_than_two(tmp_path):
    run(tmp_path, fmt="json")
    for p in DATA.glob("*.json"):
        ties = ties_of(tmp_path, p.stem)
        assert len(ties) <= 4
        per_pair: dict[int, int] = {}
        for tie in ties:
            per_pair[tie["town_id"]] = per_pair.get(tie["town_id"], 0) + 1
        assert all(count <= 2 for count in per_pair.values())


def test_a_state_run_tells_the_same_ties_for_the_pairs_it_holds(tmp_path):
    run(tmp_path / "all", fmt="json")
    run(tmp_path / "one", fmt="json", state="Blesia")
    for stem in ("16-zassen", "2-ad-ostia"):
        whole = ties_of(tmp_path / "all", stem)
        one = ties_of(tmp_path / "one", stem)
        inside = {16, 2}
        assert [t for t in whole if t["town_id"] in inside] == [
            t for t in one if t["town_id"] in inside
        ]


def test_the_same_run_gives_the_same_bytes(tmp_path):
    run(tmp_path / "a", fmt="markdown", language=Language.ES)
    run(tmp_path / "b", fmt="markdown", language=Language.ES)
    for page in (tmp_path / "a").iterdir():
        assert page.read_bytes() == (tmp_path / "b" / page.name).read_bytes()


def test_the_section_has_its_own_heading_in_every_format(tmp_path):
    for fmt, language, heading in (
        ("markdown", Language.EN, "TIES WITH OTHER TOWNS"),
        ("markdown", Language.ES, "LAZOS CON OTRAS POBLACIONES"),
        ("html", Language.EN, "TIES WITH OTHER TOWNS"),
        ("html", Language.ES, "LAZOS CON OTRAS POBLACIONES"),
    ):
        out = tmp_path / f"{fmt}-{language.value}"
        run(out, fmt=fmt, language=language)
        text = (out / f"16-zassen.{EXTENSION[fmt]}").read_text(encoding="utf-8")
        assert heading in text, (fmt, language)


# -- secrets are the game master's -------------------------------------------------------------


def secrets_of(folder: Path) -> list[dict]:
    found = []
    for p in DATA.glob("*.json"):
        found += [t for t in ties_of(folder, p.stem) if t.get("secret")]
    return found


def test_the_game_masters_copy_may_hold_tie_secrets_and_the_players_copy_never(tmp_path):
    run(tmp_path / "gm", fmt="json")
    run(tmp_path / "pl", fmt="json", players=True)
    gm = secrets_of(tmp_path / "gm")
    assert gm, "the fixture world has at least one secret"
    assert secrets_of(tmp_path / "pl") == []
    for fmt in ("markdown", "html"):
        for language in (Language.EN, Language.ES):
            out = tmp_path / f"p-{fmt}-{language.value}"
            run(out, fmt=fmt, language=language, players=True)
            text = "\n".join(p.read_text(encoding="utf-8") for p in out.iterdir())
            for tie in gm:
                secret = tie["secret"][language.value]
                assert secret not in text
                assert secret.split(".")[0] not in text
            assert "For the game master" not in text and "Para el máster" not in text


def test_the_game_masters_copy_marks_the_secret(tmp_path):
    run(tmp_path, fmt="markdown", language=Language.EN)
    text = "\n".join(p.read_text(encoding="utf-8") for p in tmp_path.iterdir())
    assert "For the game master" in text


# -- output directory --------------------------------------------------------------------------


def test_an_existing_empty_directory_is_fine(tmp_path):
    (tmp_path / "out").mkdir()
    assert run(tmp_path / "out", fmt="json").written == 8


def test_a_non_empty_directory_is_refused_and_left_alone(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (out / "keep.txt").write_text("mine", encoding="utf-8")
    with pytest.raises(RunError):
        run(out)
    assert names(out) == ["keep.txt"]


def test_force_writes_into_a_non_empty_directory_and_deletes_nothing(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (out / "keep.txt").write_text("mine", encoding="utf-8")
    (out / "old.html").write_text("old", encoding="utf-8")
    run(out, fmt="json", force=True)
    assert (out / "keep.txt").read_text(encoding="utf-8") == "mine"
    assert (out / "old.html").read_text(encoding="utf-8") == "old"
    assert (out / "index.json").exists()


def test_the_output_may_not_be_a_file(tmp_path):
    target = tmp_path / "file"
    target.write_text("x", encoding="utf-8")
    with pytest.raises(RunError):
        run(target)
    assert target.read_text(encoding="utf-8") == "x"


@pytest.mark.skipif(os.name == "nt", reason="symbolic links need privileges on Windows")
def test_a_link_in_the_output_is_not_followed(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    outside = tmp_path / "outside.json"
    outside.write_text("safe", encoding="utf-8")
    (out / "index.json").symlink_to(outside)
    with pytest.raises(RunError):
        run(out, fmt="json", force=True)
    assert outside.read_text(encoding="utf-8") == "safe"


# -- foreign names ------------------------------------------------------------------------------

HOSTILE = '<img src=x onerror=alert(1)> ../../evil {a|b} [x](http://e.com) "q" & é'


def hostile_folder(tmp_path: Path) -> Path:
    folder = copy_profiles(tmp_path / "profiles")
    for p in folder.glob("*.json"):
        data = json.loads(p.read_text(encoding="utf-8"))
        data["name"] = HOSTILE if p.name.startswith("16-") else data.get("name")
        if p.name.startswith("16-"):
            data["world"]["state"]["name"] = HOSTILE
            data["world"]["province"]["name"] = HOSTILE
        else:
            for near in data["world"].get("nearby", []):
                if near["id"] == 16:
                    near["name"] = HOSTILE
                    near["state"] = HOSTILE
        p.write_text(json.dumps(data), encoding="utf-8")
    return folder


@pytest.mark.parametrize("fmt", ["html", "markdown", "json"])
def test_hostile_names_are_escaped_and_never_become_file_names(tmp_path, fmt):
    folder = hostile_folder(tmp_path)
    out = tmp_path / "out"
    run_world(folder, out, fmt=fmt, say=quiet)
    assert not (tmp_path / "evil").exists()
    for page in out.iterdir():
        assert re.fullmatch(
            r"([0-9]+|state|province)(-[a-z0-9]+)*\.(html|md|json)|index\.(html|md|json)", page.name
        )
    index = (out / f"index.{EXTENSION[fmt]}").read_text(encoding="utf-8")
    pages = "\n".join(p.read_text(encoding="utf-8") for p in out.iterdir())
    if fmt == "html":
        assert "<img" not in pages
        assert "&lt;img" in index
    elif fmt == "markdown":
        # the front matter holds the name in a quoted YAML string, which is safe as it is
        pages = re.sub(r"\A---\n.*?\n---\n", "", pages, flags=re.S)
        pages = re.sub(r"\n---\nname: .*?\n---\n", "\n", pages, flags=re.S)
        assert not re.search(r"(?<!\\)<img", pages)
        assert not re.search(r"(?<!\\)\]\(http://e\.com\)", pages)


def test_a_name_with_no_letters_still_gets_a_safe_file_name():
    taken: set[str] = set()
    assert safe_stem("7-%%%", 7, "<<>>", taken) == "7-burg"
    taken.add("7-burg")
    assert safe_stem("7-%%%", 7, "<<>>", taken) != "7-burg"
    assert safe_stem("12-ad-ostia", 12, "Ad Ostia", set()) == "12-ad-ostia"
    assert safe_stem("../../x", 5, "Name", set()).startswith("5-")


# -- a broken profile ---------------------------------------------------------------------------


def test_a_broken_profile_is_reported_and_skipped_with_exit_code_one(tmp_path, capsys):
    folder = copy_profiles(tmp_path / "profiles")
    (folder / "99-broken.json").write_text("{not json", encoding="utf-8")
    code = main(["world", str(folder), "-o", str(tmp_path / "out"), "-f", "json"])
    captured = capsys.readouterr()
    assert code == 1
    assert "99-broken" in captured.err
    assert (tmp_path / "out" / "index.json").exists()
    assert len(names(tmp_path / "out")) == 22  # the burgs, the provinces, the states and the index


def test_cli_exit_codes_and_progress_on_stderr(tmp_path, capsys):
    assert main(["world", str(DATA), "-o", str(tmp_path / "out"), "-f", "json"]) == 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "8 settlements written" in captured.err
    assert main(["world", str(DATA), "-o", str(tmp_path / "out"), "-f", "json"]) != 0
    assert main(["world", str(DATA / "nothing"), "-o", str(tmp_path / "x")]) != 0


# -- a small golden world, in both languages ------------------------------------------------------


@pytest.mark.parametrize("language", [Language.EN, Language.ES])
@pytest.mark.parametrize("fmt", ["markdown", "html"])
def test_the_golden_world(tmp_path, fmt, language):
    out = tmp_path / "out"
    run(out, fmt=fmt, language=language)
    for page in sorted(out.iterdir()):
        check_golden(GOLDEN / f"{language.value}-{fmt}" / page.name, page.read_text("utf-8"))


def test_the_golden_json_world(tmp_path):
    out = tmp_path / "out"
    run(out, fmt="json")
    for page in sorted(out.iterdir()):
        check_golden(GOLDEN / "json" / page.name, page.read_text("utf-8"))
