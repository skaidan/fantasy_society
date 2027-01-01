"""Regenerate every golden file in one go.

A change in the lore moves the snapshots, the text snapshots, the census, the city profiles, the
exports and the worlds, which live in several test files. Running this script rewrites all of them
at once, so none is forgotten:

    python scripts/update_goldens.py                 (Python goldens)
    python scripts/update_goldens.py --check         (then run them again as written)
    python scripts/update_goldens.py --typescript    (also the jest snapshots of typescript/)

The Python test files are found by what they use (``check_golden``, ``write_golden``, ``updating()``
or ``UPDATE_SNAPSHOTS`` in ``python/tests``), so a new golden test is picked up without editing this
script. It runs them with ``UPDATE_SNAPSHOTS=1`` and lists the files under the tests that changed.
``--check`` runs them once more without it; the full suite, run once at the end of a change, checks
them too.
"""

from __future__ import annotations

import argparse
import importlib.util
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PYTHON_DIR = ROOT / "python"
TESTS = PYTHON_DIR / "tests"
TYPESCRIPT_DIR = ROOT / "typescript"
MARKERS = re.compile(r"check_golden|write_golden|updating\(\)|UPDATE_SNAPSHOTS")


def golden_test_files() -> list[str]:
    """The test files of ``python/tests`` that compare against golden files."""
    found = []
    for path in sorted(TESTS.glob("test_*.py")):
        if MARKERS.search(path.read_text(encoding="utf-8")):
            found.append(f"tests/{path.name}")
    return found


def pytest(files: list[str], update: bool) -> int:
    env = dict(os.environ)
    env.pop("FANTASY_SHARD", None)
    env["PYTHONUTF8"] = "1"
    env["PYTHONPATH"] = str(PYTHON_DIR) + os.pathsep + env.get("PYTHONPATH", "")
    if update:
        env["UPDATE_SNAPSHOTS"] = "1"
    else:
        env.pop("UPDATE_SNAPSHOTS", None)
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
    if importlib.util.find_spec("xdist") is not None:
        command += ["-n", "auto"]
    return subprocess.run(command + files, cwd=PYTHON_DIR, env=env, check=False).returncode


def jest_update() -> int:
    npx = shutil.which("npx")
    if npx is None:
        print("npx was not found; the typescript snapshots were not updated", file=sys.stderr)
        return 1
    return subprocess.run([npx, "jest", "-u"], cwd=TYPESCRIPT_DIR, check=False).returncode


def changed_files() -> list[str]:
    result = subprocess.run(
        ["git", "status", "--porcelain", "--", "python/tests", "typescript/tests"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return [line[3:] for line in result.stdout.splitlines() if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--typescript", action="store_true", help="also update the jest snapshots of typescript/"
    )
    parser.add_argument(
        "--check", action="store_true", help="run the golden tests again without updating"
    )
    args = parser.parse_args(argv)

    files = golden_test_files()
    print(f"Golden test files ({len(files)}): {' '.join(files)}")
    if pytest(files, update=True) != 0:
        print("Regenerating the goldens failed.", file=sys.stderr)
        return 1
    if args.check and pytest(files, update=False) != 0:
        print("The goldens were rewritten but do not pass as written.", file=sys.stderr)
        return 1
    if args.typescript and jest_update() != 0:
        return 1

    changed = changed_files()
    print(f"Changed files under tests ({len(changed)}):")
    for name in changed:
        print(f"  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
