# Releasing

Two packages: `fantasy-lore` on PyPI (`python/`) and `fantasy-society` on npm (`typescript/`).
Both are at 0.1.0 and **nothing has been published yet**. The workflow
`.github/workflows/release.yml` runs only when a GitHub release is published; it never runs on
a push.

## One-time setup

1. **PyPI.** Create the project `fantasy-lore` (or use "pending publisher") and add a trusted
   publisher: owner `skaidan`, repository `fantasy_society`, workflow `release.yml`, environment
   `pypi`. No token is stored.
2. **npm.** Create an automation token for the account that owns `fantasy-society` and save it as
   the secret `NPM_TOKEN` of the environment `npm`.
3. **GitHub.** Create the two environments `pypi` and `npm` (Settings > Environments). Adding a
   required reviewer to each gives you a last chance to stop a release.

If a publisher or the secret is missing, the job fails with a message and publishes nothing.

## Try the packages before a release

```bash
# Python: build, check, and install the wheel and the sdist in fresh venvs
pip install build twine
python -m build python
twine check python/dist/*
python scripts/check_python_package.py python/dist/*.whl python/dist/*.tar.gz

# npm: pack, install the tarball in a fresh folder, use it
(cd typescript && npm ci)
node scripts/check_npm_package.mjs
```

The CI job `packages` does the same on every pull request. (The Python tests run there in four shards,
see `scripts/check_test_shards.py`; the checks `python (3.10)` and `python (3.13)` are green when all four are.)

## Release

1. Bump the version in `python/pyproject.toml` and `typescript/package.json` (the two may differ,
   but the release tag must equal the version of each package you publish; with one tag, keep
   them equal) and write the changelog (`typescript/CHANGELOG.md`).
2. Merge to `main` and check that CI is green.
3. Tag `vX.Y.Z` and create a GitHub release from the tag (Releases > Draft a new release >
   Publish). That starts the workflow.
4. Each publish job first checks that the tag is `v` plus the package version, and fails
   otherwise. Watch the run; then check https://pypi.org/project/fantasy-lore/ and
   https://www.npmjs.com/package/fantasy-society.

A version on PyPI or npm cannot be replaced: fix a mistake with a new version.
