"""Look for new versions of the generators this project reads, and write a Markdown report.

Two read-only requests, made once a week by ``.github/workflows/sources.yml``:

* the latest release of Azgaar's Fantasy Map Generator, from the GitHub API (never its website);
* watabou's City Generator devlog feed (one GET of the RSS file).

The answers are compared with ``data/tested_sources.json``. Standard library only.

    python scripts/check_sources.py [--state FILE] [--report FILE] [--title FILE]

The exit code is 0 even when a request fails (the report says so); it is not 0 only if this script
itself is broken. The RSS feed is untrusted: it is capped in size, entity declarations are refused,
only each item's title, link and date are read, and titles go into the report as code spans.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = ROOT / "data" / "tested_sources.json"
AZGAAR_API = "https://api.github.com/repos/Azgaar/Fantasy-Map-Generator/releases/latest"
FEED_URL = "https://watabou.itch.io/medieval-fantasy-city-generator/devlog.rss"
USER_AGENT = "fantasy-society-version-check (+https://github.com/skaidan/fantasy_society)"
MAX_BYTES = 1_000_000
TIMEOUT = 20
MAX_ITEMS = 200
MAX_TEXT = 200


class FeedError(Exception):
    """The feed or the API answer cannot be used."""


@dataclass(frozen=True)
class Post:
    title: str
    link: str
    pub_date: str  # as the feed gives it
    day: str  # YYYY-MM-DD, or "" if the date cannot be read


def version_key(text: str) -> tuple[tuple[int, ...], int]:
    """Order key of a version such as ``1.163.1``, ``v1.163.1`` or ``0.12.0-preview``.

    A pre-release sorts before the release with the same numbers.
    """
    match = re.search(r"(\d+(?:\.\d+)*)(.*)", text.strip())
    if not match:
        raise ValueError(f"no version in {text!r}")
    numbers = tuple(int(part) for part in match.group(1).split("."))
    return numbers, 0 if re.match(r"[-+.\s]*[A-Za-z]", match.group(2)) else 1


def is_newer(candidate: str, tested: str) -> bool:
    return version_key(candidate) > version_key(tested)


def parse_feed(data: bytes) -> list[Post]:
    """The posts of an RSS feed, newest first. Raises ``FeedError`` if it is not a safe feed."""
    if len(data) > MAX_BYTES:
        raise FeedError(f"the feed is larger than {MAX_BYTES} bytes")
    head = data.lower()
    if b"<!doctype" in head or b"<!entity" in head:
        raise FeedError("the feed declares a DOCTYPE or an entity: refused")
    try:
        root = ET.fromstring(data)
    except ET.ParseError as error:
        raise FeedError(f"the feed is not valid XML ({error})") from error
    posts: list[Post] = []
    for item in list(root.iter("item"))[:MAX_ITEMS]:
        title = _text(item, "title")
        if not title:
            continue
        pub = _text(item, "pubDate")
        posts.append(Post(title, _text(item, "link"), pub, _day(pub)))
    if not posts:
        raise FeedError("the feed has no posts")
    return sorted(posts, key=lambda post: post.day, reverse=True)


def _text(item: ET.Element, tag: str) -> str:
    node = item.find(tag)
    text = "".join(node.itertext()).strip() if node is not None else ""
    return re.sub(r"\s+", " ", text)[:MAX_TEXT]


def _day(pub_date: str) -> str:
    """The date of an RFC 822 ``pubDate`` as YYYY-MM-DD ("" if unreadable); the time may be absent."""
    match = re.search(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\s+(\d{4})", pub_date)
    if not match:
        return ""
    months = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
    month = match.group(2).lower()
    if month not in months:
        return ""
    return f"{match.group(3)}-{months.index(month) + 1:02d}-{int(match.group(1)):02d}"


def parse_release(data: bytes) -> tuple[str, str]:
    """``(tag, url)`` of a GitHub "latest release" answer."""
    if len(data) > MAX_BYTES:
        raise FeedError("the release answer is too large")
    try:
        release = json.loads(data)
        tag = str(release["tag_name"])[:MAX_TEXT]
        url = str(release.get("html_url", ""))[:MAX_TEXT]
    except (ValueError, KeyError, TypeError) as error:
        raise FeedError(f"the release answer cannot be read ({error})") from error
    version_key(tag)
    return tag, url


def fetch(url: str, headers: dict[str, str]) -> bytes:
    """One GET, with at most one retry after a short pause; the body is capped."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **headers})
    last: Exception | None = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:  # noqa: S310
                return response.read(MAX_BYTES + 1)
        except OSError as error:
            last = error
            if attempt == 0:
                time.sleep(5)
    raise FeedError(f"{url} could not be fetched ({last})")


def code(text: str) -> str:
    """A code span that cannot be broken out of."""
    clean = text.replace("`", "'").replace("\n", " ")
    return f"`{clean}`"


def build_report(
    state: dict,
    release: tuple[str, str] | None,
    posts: list[Post] | None,
    problems: list[str],
) -> tuple[str, str]:
    """``(markdown report, issue title)``; the title is empty when nothing is newer."""
    lines = ["# Upstream versions", ""]
    title_parts: list[str] = []

    tested = state["azgaar"]["tested"]
    if release:
        tag, url = release
        if is_newer(tag, tested):
            title_parts.append(f"Azgaar {tag if tag.startswith('v') else 'v' + tag}")
            lines.append(
                f"- **Azgaar is newer**: latest release {code(tag)}, tested {code(tested)}. {url}"
            )
        else:
            lines.append(
                f"- Azgaar: latest release {code(tag)}, tested {code(tested)}: up to date."
            )
    else:
        lines.append("- Azgaar: not checked (see the problems below).")

    seen = state["devlog"]["last_seen"]
    if posts:
        newest = posts[0]
        is_new = (newest.day, newest.title) != (seen["date"], seen["title"]) and newest.day >= seen[
            "date"
        ]
        if is_new:
            title_parts.append(f"watabou devlog post {code(newest.title)}")
            lines.append(
                f"- **New devlog post**: {code(newest.title)} ({newest.day}) {newest.link}; "
                f"the last one seen was {code(seen['title'])} ({seen['date']})."
            )
            news = [p for p in posts if p.day > seen["date"]][:5]
            for post in news:
                lines.append(f"  - {post.day} {code(post.title)} {post.link}")
        else:
            lines.append(
                f"- watabou devlog: nothing newer than {code(seen['title'])} ({seen['date']})."
            )
        note = state["devlog"].get("known_untested")
        if note:
            lines.append(f"- Known, not yet tested: {note}.")
    else:
        lines.append("- watabou devlog: not checked (see the problems below).")

    for key in ("city_generator", "village_generator", "one_page_dungeon", "dwellings"):
        entry = state[key]
        lines.append(f"- {entry['name']}: tested {code(entry['tested'])}")
    if problems:
        lines += ["", "## Problems", ""] + [f"- {code(problem)}" for problem in problems]
    if title_parts:
        lines += ["", "What to do: docs/UPGRADING_SOURCES.md."]
    title = "New upstream versions: " + ", ".join(title_parts) if title_parts else ""
    return "\n".join(lines) + "\n", title


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--state", type=Path, default=STATE_FILE)
    parser.add_argument("--report", type=Path, default=Path("sources-report.md"))
    parser.add_argument("--title", type=Path, default=Path("sources-title.txt"))
    args = parser.parse_args(argv)

    state = json.loads(args.state.read_text(encoding="utf-8"))
    problems: list[str] = []
    release = posts = None

    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    try:
        release = parse_release(fetch(AZGAAR_API, headers))
    except FeedError as error:
        problems.append(str(error))
    try:
        posts = parse_feed(fetch(state["devlog"]["feed"], {"Accept": "application/rss+xml"}))
    except FeedError as error:
        problems.append(str(error))

    report, title = build_report(state, release, posts, problems)
    args.report.write_text(report, encoding="utf-8")
    args.title.write_text(title, encoding="utf-8")
    sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
