# Upgrading the sources

The project reads files from Azgaar's Fantasy Map Generator and from watabou's generators (City,
Village, Dwellings, One Page Dungeon). The versions it was checked against are in
[data/tested_sources.json](../data/tested_sources.json).

## The weekly check

`.github/workflows/sources.yml` runs `scripts/check_sources.py` every Monday (and on demand). It makes
two read-only requests: the latest Azgaar release from the GitHub API, and watabou's City Generator
devlog feed (one GET of the RSS file). If either is newer than `data/tested_sources.json`, it opens an
issue labelled `upstream-versions`, or updates the one that is open. Nothing else is fetched: the
generators' pages and Azgaar's website are never loaded.

## When the issue opens

This is a stub; the full checklist is item "An upgrade checklist" of phase 26 in
[ROADMAP.md](ROADMAP.md).

1. Read what changed upstream (the release notes or the devlog post).
2. Export fresh files of every kind and compare them with the readers and with
   [JSON_SCHEMA.md](JSON_SCHEMA.md).
3. Fix what changed and add a small synthetic file for the new format.
4. Update the tested version in `data/tested_sources.json` (and `TESTED_AZGAAR_VERSION` in
   `typescript/src/azgaar/types.ts`: a test checks that the two agree), and set the devlog's `last_seen`
   to the post you handled.
5. Close the issue.
