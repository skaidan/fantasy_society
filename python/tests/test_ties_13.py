"""Content version 13: more wordings, secrets and colours for the ties between towns.

The new options exist only from version 13 (versions 1 to 12 draw from the same lists as before,
so they give the same ties), they are appended after the old ones, they carry the same marks in
both languages and every mark is filled in.
"""

import json
import re
import shutil
from pathlib import Path

import pytest
from test_world_run import DATA

from fantasy_lore import content, world_ties
from fantasy_lore.i18n import Language
from fantasy_lore.world_ties import KINDS
from fantasy_lore.world_ties_text import COLOURS, SECRETS, WORDINGS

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


def _new(options):
    return [w for w in options if content.since(w) == 13]


def _old(options):
    return [w for w in options if content.since(w) < 13]


def _everything():
    for name, table in (("wording", WORDINGS), ("secret", SECRETS), ("colour", COLOURS)):
        for key, options in table.items():
            yield name, key, options


# -- the lists --------------------------------------------------------------------------------------


def test_every_kind_has_fifteen_wordings_and_twelve_of_them_are_new():
    assert len(WORDINGS) == 17 and set(WORDINGS) == {k.key for k in KINDS}
    for key, options in WORDINGS.items():
        assert len(options) == 15, key
        assert [content.since(w) for w in options] == [1] * 3 + [13] * 12, key


def test_every_kind_that_can_have_a_secret_has_at_least_eight_secrets_and_the_new_ones_come_last():
    can = {k.key for k in KINDS if k.secret_chance > 0}
    assert set(SECRETS) >= can
    for key, options in SECRETS.items():
        assert len(options) >= 8, key
        assert len(_old(options)) in (0, 1, 2, 3), key
        assert [content.since(w) for w in options] == sorted(content.since(w) for w in options)
    assert all(len(_new(SECRETS[key])) >= 5 for key in can)


def test_every_mood_has_thirteen_colours_and_ten_of_them_are_new():
    assert set(COLOURS) == {"hostile", "allied", "bound"}
    for mood, options in COLOURS.items():
        assert len(options) == 13, mood
        assert [content.since(w) for w in options] == [1] * 3 + [13] * 10, mood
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


def _usable(options, version):
    with content.using_content(version):
        return world_ties._usable(options, _Town(), _Town())


class _Town:
    """Enough of a town for ``_usable``: it has a state, so every wording can be told."""

    world = None


@pytest.fixture
def both_states(monkeypatch):
    monkeypatch.setattr(world_ties, "_state", lambda town: "State")


@pytest.mark.parametrize("version", range(1, 13))
def test_an_older_version_reads_exactly_the_old_options(both_states, version):
    for _, key, options in _everything():
        read = _usable(options, version)
        assert read == _old(options), (version, key)


def test_version_thirteen_reads_every_option(both_states):
    for _, key, options in _everything():
        assert _usable(options, 13) == list(options), key


def test_without_two_states_the_wordings_with_states_are_not_read(both_states, monkeypatch):
    monkeypatch.setattr(world_ties, "_state", lambda town: "")
    for key, options in WORDINGS.items():
        assert _usable(options, 13) == [w for w in options if not w.states], key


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
        run_world(folder, out, fmt="json", content=13, say=lambda _line: None)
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
        run_world(folder, out, fmt="markdown", language=language, content=13, say=lambda _l: None)
        for page in out.glob("[0-9]*.md"):
            text = page.read_text(encoding="utf-8")
            start = text.find("TIES WITH" if language is Language.EN else "LAZOS CON")
            if start >= 0:
                tail = text[start:].split("\n## ")[0]
                assert not re.search(r"<(me|you|town|here|mystate|yourstate)\w*>", tail)
                assert not re.search(r"\{\w+\|\w+\}|\[\w+\|\w+\]", tail)


def test_the_ties_of_versions_one_to_twelve_do_not_depend_on_the_new_options(tmp_path, monkeypatch):
    """A world of version 12 is the same whether the new options exist or not."""
    from fantasy_lore.world_run import run_world

    folders = _worlds(tmp_path, 2)
    for version in (12, 5, 1):
        with_new = []
        for number, folder in enumerate(folders):
            out = tmp_path / f"with{version}-{number}"
            run_world(folder, out, fmt="json", content=version, say=lambda _line: None)
            with_new.append(_ties(out))
        with monkeypatch.context() as patch:
            for name in ("WORDINGS", "SECRETS", "COLOURS"):
                table = getattr(world_ties, name)
                patch.setattr(
                    world_ties, name, {key: tuple(_old(opt)) for key, opt in table.items()}
                )
            without = []
            for number, folder in enumerate(folders):
                out = tmp_path / f"without{version}-{number}"
                run_world(folder, out, fmt="json", content=version, say=lambda _line: None)
                without.append(_ties(out))
        assert with_new == without, version
        assert sum(len(t) for t in with_new) > 20


def test_version_thirteen_tells_ties_that_older_versions_cannot(tmp_path):
    """The latest version reads a new wording somewhere in a handful of worlds."""
    from fantasy_lore.world_run import run_world

    old_texts = set()
    new_texts = set()
    for number, folder in enumerate(_worlds(tmp_path, 6)):
        for version, bag in ((12, old_texts), (13, new_texts)):
            out = tmp_path / f"v{version}-{number}"
            run_world(folder, out, fmt="json", content=version, say=lambda _line: None)
            bag |= {t["text"]["en"] for t in _ties(out)}
    assert len(new_texts) > 0 and new_texts != old_texts


def test_the_pins_of_the_version():
    assert content.CONTENT_VERSION >= 13
    latest = content.CONTENT_VERSION
    with pytest.raises(content.ContentVersionError, match=f"from 1 to {latest}"):
        content.check_content(latest + 1)
