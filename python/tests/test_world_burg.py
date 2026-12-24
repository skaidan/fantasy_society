"""The page of one burg (``burg_page``, ``fantasy_lore.web.render_world``) is the file that
``fantasy-lore world`` writes for it, byte for byte, without running the whole world."""

import json
from pathlib import Path

import pytest

from fantasy_lore import web
from fantasy_lore.i18n import Language
from fantasy_lore.world_run import RunError, burg_page, load_entries, run_world

DATA = Path(__file__).parent / "data" / "whole"
EXTENSION = {"html": "html", "markdown": "md", "json": "json"}
IDS = [1, 2, 3, 16, 20, 30, 69, 94]


def quiet(_line: str) -> None:
    return None


def written(tmp_path: Path, fmt: str, lang: Language, **kwargs) -> dict[int, str]:
    """Every page of a run of the command, by burg id."""
    out = tmp_path / f"run{len(list(tmp_path.iterdir()))}"
    run_world(DATA, out, fmt=fmt, language=lang, say=quiet, **kwargs)
    pages = {}
    for path in DATA.glob("*.json"):
        file = out / f"{path.stem}.{EXTENSION[fmt]}"
        if file.exists():
            pages[int(path.stem.split("-")[0])] = file.read_text(encoding="utf-8")
    return pages


@pytest.mark.parametrize("fmt", ["html", "markdown", "json"])
@pytest.mark.parametrize("lang", [Language.EN, Language.ES])
def test_every_burg_page_is_the_page_of_the_run(tmp_path, fmt, lang):
    entries, problems = load_entries(DATA, quiet)
    assert problems == 0
    expected = written(tmp_path, fmt, lang)
    assert sorted(expected) == IDS
    for burg_id in IDS:
        assert burg_page(entries, burg_id, fmt=fmt, language=lang) == expected[burg_id]


def test_players_coherent_and_content_are_the_runs(tmp_path):
    entries, _ = load_entries(DATA, quiet)
    for kwargs in ({"players": True}, {"coherent": True}, {"content": 1}, {"content": 7}):
        expected = written(tmp_path, "markdown", Language.ES, **kwargs)
        for burg_id in (3, 20):
            assert (
                burg_page(entries, burg_id, fmt="markdown", language=Language.ES, **kwargs)
                == (expected[burg_id])
            )


def test_a_state_limits_the_ties_and_the_links_as_the_run_does(tmp_path):
    entries, _ = load_entries(DATA, quiet)
    for state in ("Launland", "vicia"):
        expected = written(tmp_path, "html", Language.EN, state=state)
        assert expected
        for burg_id, page in expected.items():
            assert burg_page(entries, burg_id, fmt="html", state=state) == page
    whole = written(tmp_path, "html", Language.EN)
    # a state of three burgs has fewer links than the world: the pages differ
    assert burg_page(entries, 3, fmt="html", state="Launland") != whole[3]


def test_refusals_are_the_runs():
    entries, _ = load_entries(DATA, quiet)
    with pytest.raises(RunError, match="no burg 999"):
        burg_page(entries, 999)
    with pytest.raises(RunError, match="no burg of a state named 'Nowhere'"):
        burg_page(entries, 3, state="Nowhere")
    with pytest.raises(RunError, match="no burg 1 of the state 'Launland'"):
        burg_page(entries, 1, state="Launland")
    with pytest.raises(ValueError, match="content version 99 does not exist"):
        burg_page(entries, 3, content=99)


def files_json(skip: int | None = None) -> str:
    return json.dumps(
        [
            {"name": path.name, "profile": json.loads(path.read_text(encoding="utf-8"))}
            for path in sorted(DATA.glob("*.json"))
            if skip is None or not path.name.startswith(f"{skip}-")
        ]
    )


def test_the_bridge_loads_a_world_and_renders_a_burg():
    assert web.load_world(files_json()) == 8
    entries, _ = load_entries(DATA, quiet)
    assert web.render_world(20, "html", "es", False, False, None, None) == burg_page(
        entries, 20, fmt="html", language=Language.ES
    )
    assert web.render_world(3, "json", "en", True, False, 3, "Launland") == burg_page(
        entries, 3, fmt="json", players=True, content=3, state="Launland"
    )


def test_the_bridge_refuses_with_the_commands_messages():
    web.load_world(files_json())
    with pytest.raises(web.RenderError, match="no burg 999 in the world"):
        web.render_world(999, "html", "en")
    with pytest.raises(web.RenderError, match="content version 99 does not exist"):
        web.render_world(3, "html", "en", content=99)
    with pytest.raises(web.RenderError, match="unknown format"):
        web.render_world(3, "pdf", "en")
    with pytest.raises(web.RenderError, match="unknown language"):
        web.render_world(3, "html", "fr")
    with pytest.raises(web.RenderError):
        web.load_world(json.dumps([{"name": "1-x.json", "profile": {}}]))
    # a world that did not load leaves the last one in place
    assert web.render_world(3, "json", "en").startswith("{")
    assert web.load_world(files_json(skip=3)) == 7
    with pytest.raises(web.RenderError, match="no burg 3"):
        web.render_world(3, "html", "en")
