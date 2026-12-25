"""``scripts/check_sources.py``: the weekly look at Azgaar and watabou's devlog (no network)."""

import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "check_sources", ROOT / "scripts" / "check_sources.py"
)
assert _spec and _spec.loader
cs = importlib.util.module_from_spec(_spec)
sys.modules["check_sources"] = cs
_spec.loader.exec_module(cs)

STATE = json.loads((ROOT / "data" / "tested_sources.json").read_text(encoding="utf-8"))


def feed(*items: tuple[str, str]) -> bytes:
    body = "".join(
        f"<item><title>{t}</title><link>https://x.test/{i}</link><pubDate>{d}</pubDate></item>"
        for i, (t, d) in enumerate(items)
    )
    return f"<?xml version='1.0'?><rss><channel>{body}</channel></rss>".encode()


def test_tested_azgaar_agrees_with_typescript():
    source = (ROOT / "typescript" / "src" / "azgaar" / "types.ts").read_text(encoding="utf-8")
    match = re.search(r"TESTED_AZGAAR_VERSION = '([^']+)'", source)
    assert match and match.group(1) == STATE["azgaar"]["tested"]


def test_versions_compare():
    assert cs.is_newer("v1.163.1", "1.162.0")
    assert cs.is_newer("0.12.0", "0.11.5")
    assert not cs.is_newer("1.162.0", "1.162.0")
    assert not cs.is_newer("v1.9.0", "1.10.0")
    assert not cs.is_newer("0.12.0-preview", "0.12.0")
    assert cs.is_newer("0.12.0", "0.12.0-preview-2")


def test_newest_post_first():
    posts = cs.parse_feed(
        feed(
            ("old", "Sat, 01 Feb 2025 10:00:00 GMT"), ("0.12.0 is released", "Fri, 18 Dec 2026 GMT")
        )
    )
    assert posts[0].title == "0.12.0 is released"
    assert posts[0].day == "2026-12-18"


@pytest.mark.parametrize("data", [b"not xml", b"<rss><channel></channel></rss>", b""])
def test_bad_feed_is_refused(data):
    with pytest.raises(cs.FeedError):
        cs.parse_feed(data)


def test_huge_feed_is_refused():
    with pytest.raises(cs.FeedError):
        cs.parse_feed(b"<rss>" + b" " * (cs.MAX_BYTES + 1) + b"</rss>")


def test_entities_are_not_expanded():
    bomb = b'<?xml version="1.0"?><!DOCTYPE r [<!ENTITY a "boom">]><rss><item><title>&a;</title></item></rss>'
    with pytest.raises(cs.FeedError):
        cs.parse_feed(bomb)


def test_release_answer():
    assert cs.parse_release(b'{"tag_name": "v1.163.1", "html_url": "https://h.test/r"}') == (
        "v1.163.1",
        "https://h.test/r",
    )
    with pytest.raises(cs.FeedError):
        cs.parse_release(b'{"name": "x"}')


def test_nothing_new_opens_nothing():
    posts = cs.parse_feed(feed(("0.12.0 is released", "Fri, 18 Dec 2026 GMT")))
    report, title = cs.build_report(STATE, ("v1.162.0", "u"), posts, [])
    assert title == ""
    assert "up to date" in report
    assert "Known, not yet tested" in report


def test_new_versions_make_a_title_and_safe_report():
    posts = cs.parse_feed(
        feed(
            ("Hi `<b>x</b>`", "Sat, 02 Jan 2027 GMT"),
            ("0.12.0 is released", "Fri, 18 Dec 2026 GMT"),
        )
    )
    report, title = cs.build_report(STATE, ("v1.163.1", "https://h.test/r"), posts, [])
    assert title.startswith("New upstream versions: Azgaar v1.163.1, watabou devlog post ")
    assert "`Hi 'x'`" in report  # markup is dropped and a backtick cannot close the code span
    assert "UPGRADING_SOURCES.md" in report


def test_failed_fetch_is_reported_not_raised():
    report, title = cs.build_report(STATE, None, None, ["boom"])
    assert title == ""
    assert "Problems" in report and "`boom`" in report
