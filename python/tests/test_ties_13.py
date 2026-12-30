"""The wordings, secrets and colours of the ties between towns (``world_ties_text`` and ``_13``)."""

import json
import re
import shutil
from pathlib import Path

import pytest
from test_world_run import DATA

from fantasy_lore import world_ties
from fantasy_lore.i18n import Language
from fantasy_lore.world_ties import KINDS
from fantasy_lore.world_ties_text import COLOURS, SECRETS, WORDINGS
from fantasy_lore.world_ties_text_13 import COLOURS_13, SECRETS_13, WORDINGS_13

LEFT_OVER = re.compile(r"[<>{}\[\]|]|\([^()]*\|")
MARK = re.compile(r"<\w+>")
MARKS = {
    "<me>",
    "<you>",
    "<me_de>",
    "<you_a>",
    "<you_de>",
    "<town>",
    "<here>",
    "<mystate>",
    "<yourstate>",
    "<myleader>",
    "<yourleader>",
}


_NEW = [
    w for table in (WORDINGS_13, SECRETS_13, COLOURS_13) for items in table.values() for w in items
]


def _new(options):
    return [w for w in options if w in _NEW]


def _everything():
    for name, table in (("wording", WORDINGS), ("secret", SECRETS), ("colour", COLOURS)):
        for key, options in table.items():
            yield name, key, options


# -- the lists --------------------------------------------------------------------------------------


def test_every_kind_has_fifteen_wordings_and_twelve_of_them_are_new():
    assert len(WORDINGS) == 17 and set(WORDINGS) == {k.key for k in KINDS}
    for key, options in WORDINGS.items():
        assert len(options) == 15, key
        assert len(_new(options)) == 12, key


def test_every_kind_that_can_have_a_secret_has_at_least_eight_secrets_and_the_newer_ones_come_last():
    can = {k.key for k in KINDS if k.secret_chance > 0}
    assert set(SECRETS) >= can
    for key, options in SECRETS.items():
        assert len(options) >= 8, key
        old = len(options) - len(_new(options))
        assert old in (0, 1, 2, 3) and list(options[:old]) == [
            w for w in options if w not in _NEW
        ], key
    assert all(len(_new(SECRETS[key])) >= 5 for key in can)


def test_every_mood_has_thirteen_colours_and_ten_of_them_are_new():
    assert set(COLOURS) == {"hostile", "allied", "bound"}
    for mood, options in COLOURS.items():
        assert len(options) == 13, mood
        assert len(_new(options)) == 10, mood
        assert all(w.states for w in options), mood


def test_a_wording_with_states_exists_only_where_the_text_names_a_state():
    for _, key, options in _everything():
        for w in _new(options):
            texts = " ".join((*w.en, *w.es))
            named = "<mystate>" in texts or "<yourstate>" in texts
            assert named == w.states, (key, w.en[0])


def test_the_new_options_use_only_the_documented_marks_the_same_in_both_languages():
    for name, key, options in _everything():
        for w in _new(options):
            for en, es in zip(w.en, w.es, strict=True):
                found = set(MARK.findall(en)) | set(MARK.findall(es))
                assert found <= MARKS, (key, found - MARKS)
                norm = lambda t: {re.sub(r"_(a|de)>", ">", m) for m in MARK.findall(t)}  # noqa: E731
                assert norm(en) == norm(es), (name, key, en, es)
                for text in (en, es):
                    assert text.strip() and "  " not in text
                    assert (
                        text.count("{")
                        == text.count("}")
                        == len(re.findall(r"\{[^{}|]*\|[^{}|]*\}", text))
                    )
                    assert (
                        text.count("[")
                        == text.count("]")
                        == len(re.findall(r"\[[^\[\]|]*\|[^\[\]|]*\]", text))
                    )
                    assert (
                        text.count("(")
                        == text.count(")")
                        == len(re.findall(r"\([^()|]*\|[^()|]*\)", text))
                    )


def test_no_option_is_said_twice_in_a_kind():
    for name, key, options in _everything():
        for language in ("en", "es"):
            first = [getattr(w, language)[0] for w in options]
            assert len(set(first)) == len(first), (name, key, language)


# -- who reads what ---------------------------------------------------------------------------------


@pytest.fixture
def both_states(monkeypatch):
    monkeypatch.setattr(world_ties, "_state", lambda town: "State")


def _usable(options):
    return world_ties._usable(options, _Town(), _Town())


class _Town:
    """Enough of a town for ``_usable``: it has a state, so every wording can be told."""

    world = None


def test_every_option_is_read(both_states):
    for _, key, options in _everything():
        assert _usable(options) == list(options), key


def test_without_two_states_the_wordings_with_states_are_not_read(both_states, monkeypatch):
    monkeypatch.setattr(world_ties, "_state", lambda town: "")
    for key, options in WORDINGS.items():
        assert _usable(options) == [w for w in options if not w.states], key


# -- worlds -----------------------------------------------------------------------------------------


def _worlds(tmp_path: Path, count: int) -> list[Path]:
    """Folders of the sample profiles, each with other seeds, so every one has other ties."""
    folders = []
    for number in range(count):
        folder = tmp_path / f"world{number}"
        shutil.copytree(DATA, folder)
        for path in folder.glob("*.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            data["seed"] += number * 1_000_003
            path.write_text(json.dumps(data), encoding="utf-8")
        folders.append(folder)
    return folders


def _ties(out: Path) -> list[dict]:
    found = []
    for path in sorted(out.glob("[0-9]*.json")):
        found += json.loads(path.read_text(encoding="utf-8")).get("ties", [])
    return found


def test_in_many_worlds_every_mark_of_every_tie_is_filled_in_both_languages(tmp_path):
    from fantasy_lore.world_run import run_world

    seen = secrets = 0
    for number, folder in enumerate(_worlds(tmp_path, 12)):
        out = tmp_path / f"out{number}"
        run_world(folder, out, fmt="json", say=lambda _line: None)
        for tie in _ties(out):
            seen += 1
            for language in ("en", "es"):
                assert not LEFT_OVER.search(tie["text"][language]), tie["text"][language]
                if tie.get("secret"):
                    secrets += 1
                    assert not LEFT_OVER.search(tie["secret"][language]), tie["secret"][language]
    assert seen > 100 and secrets > 10


@pytest.mark.parametrize("language", [Language.EN, Language.ES])
def test_the_markdown_of_a_world_leaves_no_mark_open(tmp_path, language):
    from fantasy_lore.world_run import run_world

    for number, folder in enumerate(_worlds(tmp_path, 3)):
        out = tmp_path / f"md{number}"
        run_world(folder, out, fmt="markdown", language=language, say=lambda _l: None)
        for page in out.glob("[0-9]*.md"):
            text = page.read_text(encoding="utf-8")
            start = text.find("TIES WITH" if language is Language.EN else "LAZOS CON")
            if start >= 0:
                tail = text[start:].split("\n## ")[0]
                assert not re.search(r"<(me|you|town|here|mystate|yourstate)\w*>", tail)
                assert not re.search(r"\{\w+\|\w+\}|\[\w+\|\w+\]", tail)
