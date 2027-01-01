"""Phase 7, step 1: the report as Markdown and HTML (one content, three renderers)."""

import html
import json
import re
from dataclasses import asdict
from html.parser import HTMLParser
from pathlib import Path

import pytest
from support import PROFILES, check_goldens, harmless_habits, profile_of
from support import generate as gen

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.cli import main
from fantasy_lore.export.html import render_html
from fantasy_lore.export.markdown import escape, front_matter, render_markdown, unescape, yaml_quote
from fantasy_lore.export.tree import settlement_markdown, settlements_html
from fantasy_lore.formatting import settlement_full, settlement_report
from fantasy_lore.i18n import Language
from fantasy_lore.report import Fields, Items, Lore, Report, lore_groups, render_text

T = SettlementType
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "export"
HOSTILE = '<script>alert(1)</script> & "x"'
SPECIAL = "*bold* _it_ [link](http://x.y) # head | <b> `code` \\ ~~x~~"


def strings(report: Report) -> list[str]:
    """Every piece of text of the report that a reader must find in any rendering."""
    found = [report.name]
    for section in report.sections:
        found.append(section.title)
        for block in section.blocks:
            if isinstance(block, Fields):
                for label, value in block.rows:
                    found += [label, value]
            elif isinstance(block, Items):
                if block.label and block.heading != "none":
                    found.append(block.label)
                for item in block.items:
                    found += [item.text, *item.details]
                if block.empty:
                    found.append(block.empty)
            else:
                for _, lines in lore_groups(block.narrative):
                    found += lines
                if block.master:
                    for _, lines in lore_groups(block.master):
                        found += lines
    return [s for s in found if s]


def settlements():
    for stype in T:
        for seed in (1, 2, 3, 42):
            yield gen(stype, seed), f"{stype.value}-{seed}"
    for name in PROFILES:
        for stype in (T.VILLAGE, T.CITY, T.CAPITAL):
            yield gen(stype, 5, profile_of(name)), f"{name}-{stype.value}"
    yield EnclaveGenerator().generate_settlement(T.VILLAGE, seed=9, census=True), "census"


# -- the report model --------------------------------------------------------------------------


def test_the_text_renderer_is_the_full_report():
    for s, _ in settlements():
        for language in Language:
            for players in (False, True):
                report = settlement_report(s, language, players=players)
                assert render_text(report) == settlement_full(s, language, players=players)


def test_the_report_splits_the_game_master_part_from_the_lore():
    s = gen(T.CITY, 42)
    full = settlement_report(s, Language.EN).lore()
    players = settlement_report(s, Language.EN, players=True).lore()
    assert isinstance(full, Lore) and isinstance(players, Lore)
    assert full.narrative == players.narrative == s.lore.en
    assert full.master and not players.master
    assert full.master.startswith("FOR THE GAME MASTER")
    es = settlement_report(s, Language.ES).lore()
    assert es is not None and es.master.startswith("PARA EL MÁSTER")


# -- the same content in every rendering --------------------------------------------------------


@pytest.mark.parametrize("language", list(Language))
def test_markdown_and_html_carry_every_string_of_the_report(language):
    for s, label in settlements():
        report = settlement_report(s, language)
        md = unescape(render_markdown([report]))
        page = html.unescape(render_html([[report]]))
        for text in strings(report):
            assert text in md, (label, text[:60])
            assert text in page, (label, text[:60])
        assert md.count("\n## ") == len(report.sections)
        assert page.count("<h2>") == len(report.sections)


def test_the_renderings_are_deterministic_and_carry_no_dates():
    s = gen(T.CITY, 42)
    assert settlement_markdown(s) == settlement_markdown(s)
    assert settlements_html([s]) == settlements_html([s])
    assert not re.search(r"\b20\d\d-\d\d-\d\d\b", settlement_markdown(s) + settlements_html([s]))


def test_text_json_and_lore_are_untouched_by_the_report():
    s = gen(T.CITY, 42)
    before = (settlement_full(s), settlement_full(s, Language.ES), s.lore.en, s.lore.es)
    settlement_markdown(s)
    settlements_html([s])
    assert before == (settlement_full(s), settlement_full(s, Language.ES), s.lore.en, s.lore.es)


# -- players -----------------------------------------------------------------------------------


@pytest.mark.parametrize("language", list(Language))
def test_players_never_see_the_game_master_truths(language):
    checked = 0
    for s, label in settlements():
        truths = [h.truth.get(language) for h in s.hooks]
        secrets = [p.secret.get(language) for p in s.society.people]
        if not truths:
            continue
        secret_md = unescape(settlement_markdown(s, [language], players=True))
        secret_html = html.unescape(settlements_html([s], [language], players=True))
        full_md = unescape(settlement_markdown(s, [language]))
        full_html = html.unescape(settlements_html([s], [language]))
        # the secrets are told with a capital letter, the rest as they are stored
        for text in (*truths, *secrets):
            low = text.lower()
            assert low not in secret_md.lower() and low not in secret_html.lower(), (label, low)
            assert low in full_md.lower() and low in full_html.lower(), (label, low[:50])
        master = "FOR THE GAME MASTER" if language is Language.EN else "PARA EL MÁSTER"
        assert master not in secret_md and master not in secret_html
        assert 'class="master"' in full_html and 'class="master"' not in secret_html
        checked += 1
    assert checked > 10


def test_the_players_copy_has_what_the_full_one_has_but_the_master():
    s = gen(T.CITY, 42)
    full = settlement_report(s, Language.EN)
    players = settlement_report(s, Language.EN, players=True)
    # the encounter tables are a section of the game master's copy only
    own = [x for x in full.sections[:-1] if x.title != "ENCOUNTERS"]
    told = [json.dumps([asdict(x) for x in found]) for found in (own, players.sections[:-1])]
    assert harmless_habits(told[0], s, Language.EN) == told[1]
    full_lore, players_lore = full.lore(), players.lore()
    assert full_lore is not None and players_lore is not None
    assert full_lore.narrative == players_lore.narrative


# -- Markdown ----------------------------------------------------------------------------------


def parse_front_matter(text: str) -> dict[str, object]:
    """A minimal reader for what ``front_matter`` writes."""
    lines = text.split("\n")
    assert lines[0] == "---"
    end = lines.index("---", 1)
    data: dict[str, object] = {}
    for line in lines[1:end]:
        key, _, value = line.partition(": ")
        if value.startswith('"'):
            assert value.endswith('"') and not value.endswith('\\"') or value.endswith('\\\\"')
            body = value[1:-1]
            out, i = [], 0
            while i < len(body):
                if body[i] == "\\":
                    nxt = body[i + 1]
                    if nxt == "x":
                        out.append(chr(int(body[i + 2 : i + 4], 16)))
                        i += 4
                        continue
                    out.append({"n": "\n", "r": "\r", "t": "\t"}.get(nxt, nxt))
                    i += 2
                else:
                    assert body[i] != '"', "an unescaped quote inside a value"
                    out.append(body[i])
                    i += 1
            data[key] = "".join(out)
        elif value.startswith("["):
            data[key] = [v.strip() for v in value[1:-1].split(",")]
        elif value == "null":
            data[key] = None
        else:
            data[key] = int(value)
    return data


def test_front_matter_has_the_fields_and_parses():
    s = gen(T.CITY, 42)
    md = settlement_markdown(s, [Language.EN])
    data = parse_front_matter(md)
    assert md.startswith("---\n")
    assert data == {
        "name": s.name,
        "type": "city",
        "seed": 42,
        "location": data["location"],
        "size": data["size"],
        "language": "en",
        "tags": ["settlement", "city"],
    }
    both = parse_front_matter(settlement_markdown(s))
    assert both["language"] == "both"
    assert list(both) == ["name", "type", "seed", "location", "size", "language", "tags"]
    assert parse_front_matter(settlement_markdown(gen(T.TRADING_POST, 3), [Language.ES]))[
        "tags"
    ] == ["settlement", "trading_post"]


@pytest.mark.parametrize(
    "name", [HOSTILE, SPECIAL, 'He said "hi": \\ ok', "a\nb", "tab\there", "---", "ñandú: 'x' #y"]
)
def test_front_matter_quotes_every_string(name):
    s = EnclaveGenerator().generate_settlement(T.VILLAGE, seed=1, name=name)
    data = parse_front_matter(settlement_markdown(s, [Language.EN]))
    assert data["name"] == name
    assert yaml_quote(name).startswith('"') and "\n" not in yaml_quote(name)
    assert front_matter([settlement_report(s, Language.EN)]).split("\n").count("---") == 2


def test_markdown_escapes_what_would_change_its_meaning():
    for text in (SPECIAL, HOSTILE, "1. one", "# not a heading", "- not a list", "+ plus", "==="):
        escaped = escape(text)
        assert unescape(escaped) == text
    assert "<script>" not in escape(HOSTILE)
    assert escape("*x*") == "\\*x\\*"
    assert escape("# x").startswith("\\#")
    assert escape("1. x").startswith("1\\.")
    assert escape("- x").startswith("\\-")
    assert escape("a | b") == "a \\| b"


def test_a_hostile_name_stays_text_in_markdown():
    s = EnclaveGenerator().generate_settlement(T.CITY, seed=3, name=SPECIAL)
    md = settlement_markdown(s, [Language.EN])
    body = md.split("\n---\n", 1)[1]
    assert f"# {escape(SPECIAL)}\n" in body
    assert SPECIAL not in body
    assert SPECIAL in unescape(body)
    # no line of the body starts a heading, a list or a table by accident, except the ones we write
    for line in body.split("\n"):
        assert not re.match(r"^\s*\|", line)
        assert "<b>" not in line


def test_markdown_structure():
    md = settlement_markdown(gen(T.CITY, 42), [Language.EN])
    body = md.split("\n---\n", 1)[1]
    assert re.search(r"^# .+\n\n## BASIC INFORMATION\n\n- \*\*Type:\*\* ", body, re.M)
    assert "[[" not in md  # no wikilinks
    assert "\n### Shops (" in md
    assert md.endswith("\n") and not md.endswith("\n\n")


def test_lang_both_markdown_follows_both_languages_in_order():
    s = gen(T.CITY, 42)
    md = settlement_markdown(s)
    assert md.count("\n---\n") == 1  # one front matter only
    english, spanish = md.split(f"\n# {escape(s.name)} (español)\n")
    assert f"# {escape(s.name)}\n" in english and "BASIC INFORMATION" in english
    assert "INFORMACIÓN BÁSICA" in spanish and "BASIC INFORMATION" not in spanish


# -- HTML --------------------------------------------------------------------------------------

VOID = {"meta", "br", "link", "hr", "img", "input"}
PLAN_LINK = re.compile(r"https://watabou\.github\.io/(dwellings|one-page-dungeon)/\?[^\s<>\"]*")


class Balanced(HTMLParser):
    """Collects structural problems: unbalanced tags, scripts, external references."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.problems: list[str] = []
        self.tags: list[str] = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag in ("script", "iframe", "object", "embed", "link", "img"):
            self.problems.append(f"forbidden <{tag}>")
        for key, value in attrs:
            # a link to a plan is the one reference allowed: it is only opened by a click
            if tag == "a" and key == "href" and PLAN_LINK.fullmatch(value or ""):
                continue
            if key in ("src", "href") or (value and "url(" in value):
                self.problems.append(f"external reference {key}")
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            self.problems.append(f"</{tag}> closes a void element")
        elif not self.stack or self.stack[-1] != tag:
            self.problems.append(f"</{tag}> does not match {self.stack[-1:]}")
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "style" and ("@import" in data or "url(" in data):
            self.problems.append("style loads something")


def check_page(page: str) -> Balanced:
    parser = Balanced()
    parser.feed(page)
    parser.close()
    assert parser.problems == [], parser.problems[:3]
    assert parser.stack == []
    assert page.startswith("<!DOCTYPE html>\n<html lang=")
    assert '<meta charset="utf-8">' in page
    return parser


def test_every_page_is_balanced_and_self_contained():
    for s, label in settlements():
        for languages in ([Language.EN], [Language.ES], list(Language)):
            parser = check_page(settlements_html([s], languages))
            assert parser.tags.count("article") == len(languages), label
            assert parser.tags.count("h1") == len(languages)


def test_the_checker_notices_broken_pages():
    for bad in ("<p>x", "<ul><li>x</ul></li>", "<script>x</script>", '<a href="http://x">y</a>'):
        parser = Balanced()
        parser.feed(bad)
        parser.close()
        assert parser.problems or parser.stack


def test_a_hostile_name_is_escaped_in_html():
    s = EnclaveGenerator().generate_settlement(T.CITY, seed=3, name=HOSTILE)
    page = settlements_html([s], [Language.EN])
    check_page(page)
    assert "<script" not in page.lower()
    assert html.escape(HOSTILE, quote=True) in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt; &amp; &quot;x&quot;" in page
    assert page.count("</script>") == 0
    # and in the title too
    assert f"<title>{html.escape(HOSTILE, quote=True)}</title>" in page


def test_html_structure_and_print_style():
    s = gen(T.CITY, 42)
    page = settlements_html([s], list(Language))
    assert '<html lang="en">' in page
    assert page.count('<article lang="en">') == 1 and page.count('<article lang="es">') == 1
    assert "<section>\n<h2>" in page and "<dl>" in page and "<ul>" in page
    assert '<section class="master">' in page and page.count('<section class="master">') == 2
    assert "@media print" in page and "serif" in page
    assert "<script" not in page and "http" not in page.replace("\n", "")
    assert settlements_html([s], [Language.ES]).startswith('<!DOCTYPE html>\n<html lang="es">')


# -- the command line --------------------------------------------------------------------------


def cli(capsys, *argv):
    code = main(["generate", *argv])
    out = capsys.readouterr()
    return code, out.out, out.err


def test_cli_markdown_to_a_file(capsys, tmp_path):
    target = tmp_path / "ciudad.md"
    code, out, err = cli(
        capsys, "--type", "city", "--seed", "42", "--format", "markdown", "-o", str(target)
    )
    assert (code, out, err) == (0, "", "")
    text = target.read_text(encoding="utf-8")
    s = gen(T.CITY, 42)
    assert text == settlement_markdown(s)
    assert text.startswith("---\nname: ") and text.endswith("\n")


def test_cli_html_in_spanish_to_a_file(capsys, tmp_path):
    target = tmp_path / "ciudad.html"
    code, _, _ = cli(
        capsys, "--type", "city", "--seed", "42", "--format", "html", "--lang", "es",
        "--output", str(target),
    )  # fmt: skip
    page = target.read_text(encoding="utf-8")
    assert code == 0
    assert page.startswith('<!DOCTYPE html>\n<html lang="es">')
    assert "INFORMACIÓN BÁSICA" in page and "BASIC INFORMATION" not in page
    check_page(page)
    assert page == settlements_html([gen(T.CITY, 42)], [Language.ES])


def test_cli_prints_to_the_console_without_output(capsys):
    code, out, _ = cli(capsys, "--type", "village", "--seed", "3", "-f", "markdown", "-l", "en")
    assert code == 0 and out.startswith("---\n") and "## BASIC INFORMATION" in out


def test_cli_players_leaves_the_truths_out(capsys):
    s = gen(T.CITY, 42)
    truth = s.hooks[0].truth.en
    for fmt in ("markdown", "html"):
        _, secret, _ = cli(capsys, "--type", "city", "--seed", "42", "-f", fmt, "-l", "en")
        _, players, _ = cli(
            capsys, "--type", "city", "--seed", "42", "-f", fmt, "-l", "en", "--players"
        )
        assert html.unescape(unescape(secret)).count(truth) >= 1
        assert truth not in html.unescape(unescape(players))
        assert "FOR THE GAME MASTER" in secret and "FOR THE GAME MASTER" not in players


def test_cli_lang_both(capsys):
    _, md, _ = cli(capsys, "--type", "city", "--seed", "42", "-f", "markdown")
    assert 'language: "both"' in md and "(español)" in md and "INFORMACIÓN BÁSICA" in md
    _, page, _ = cli(capsys, "--type", "city", "--seed", "42", "-f", "html")
    assert page.count("<article ") == 2
    check_page(page)


def test_cli_count_writes_each_settlement_under_its_own_heading(capsys):
    _, md, _ = cli(
        capsys, "--type", "village", "--seed", "5", "--count", "3", "-f", "markdown", "-l", "en"
    )
    assert "---\nname:" not in md and not md.startswith("---")
    assert len(re.findall(r"^# ", md, re.M)) == 3
    _, page, _ = cli(
        capsys, "--type", "village", "--seed", "5", "--count", "3", "-f", "html", "-l", "en"
    )
    assert page.count("<article ") == 3 and page.count("<!DOCTYPE") == 1
    check_page(page)


def test_cli_name_is_escaped_in_both_formats(capsys):
    _, page, _ = cli(capsys, "--type", "city", "--seed", "1", "--name", HOSTILE, "-f", "html")
    assert "<script" not in page.lower()
    _, md, _ = cli(capsys, "--type", "city", "--seed", "1", "--name", SPECIAL, "-f", "markdown")
    assert parse_front_matter(md)["name"] == SPECIAL


def test_cli_profile_in_markdown(capsys):
    profile = Path(__file__).resolve().parents[2] / "data" / "city_profiles" / "underhill.json"
    _, md, _ = cli(capsys, "--profile", str(profile), "-f", "markdown", "-l", "en")
    assert 'name: "Underhill"' in md and "## MAP" in md and "Old City" not in md.split("---")[0]


def test_interactive_export_offers_markdown_and_html(monkeypatch, tmp_path, capsys):
    from fantasy_lore.interactive import InteractiveSession

    session = InteractiveSession(export_dir=tmp_path)
    session.last_settlement = gen(T.CITY, 42)
    for choice, suffix in (("4", ".md"), ("5", ".html")):
        monkeypatch.setattr("builtins.input", lambda _prompt, choice=choice: choice)
        session.export_last()
        assert any(p.suffix == suffix for p in tmp_path.iterdir()), suffix
    assert "Markdown" in capsys.readouterr().out


# -- goldens -----------------------------------------------------------------------------------


def golden_outputs() -> dict[str, str]:
    city = gen(T.CITY, 42)
    underhill = gen(T.VILLA, 12345, profile_of("underhill"))
    out = {}
    for label, s in (("city_42", city), ("underhill", underhill)):
        for language in Language:
            suffix = "" if language is Language.EN else ".es"
            out[f"{label}{suffix}.md"] = settlement_markdown(s, [language])
            out[f"{label}{suffix}.html"] = settlements_html([s], [language])
    return out


def test_export_goldens():
    check_goldens(GOLDEN_DIR, golden_outputs())


def test_lore_groups_keep_every_line():
    text = "A:\n- one\n- two\n\nplain\nmore\n\n1. x"
    assert lore_groups(text) == [
        ("para", ["A:"]),
        ("list", ["one", "two"]),
        ("para", ["plain", "more"]),
        ("para", ["1. x"]),
    ]
    assert json.dumps(lore_groups("")) == "[]"
