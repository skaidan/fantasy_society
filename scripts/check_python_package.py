"""Smoke test of a built Python package: install it in a fresh venv and compare with the checkout.

Usage: python scripts/check_python_package.py python/dist/*.whl python/dist/*.tar.gz

For each archive: a new virtual environment, a plain ``pip install`` of the archive and then,
from an empty folder (so nothing comes from the checkout):

- ``fantasy-lore generate --type city --seed 42 --format json`` is what the checkout prints,
  byte for byte;
- so is ``generate --profile -`` with the committed Underhill profile;
- ``--format html`` works;
- ``fantasy-lore lore stats`` works from the lore file shipped in the package, and with a
  ``--data-dir`` that holds no lore it gives the clean "file not found" message, no traceback;
- both licence files are installed with the package.

Nothing is uploaded or published.
"""

import os
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "data" / "city_profiles" / "underhill.json"


def run(cmd, *, cwd, stdin=None, env=None):
    return subprocess.run(
        cmd,
        cwd=cwd,
        input=stdin,
        capture_output=True,
        env=env,
        timeout=600,
        check=False,
    )


def check_archive(archive: Path, work: Path) -> list[str]:
    problems: list[str] = []
    env_dir = work / "venv"
    venv.EnvBuilder(with_pip=True).create(env_dir)
    bindir = env_dir / ("Scripts" if os.name == "nt" else "bin")
    python = str(bindir / "python")
    installed = run([python, "-m", "pip", "install", "--quiet", str(archive)], cwd=work)
    if installed.returncode != 0:
        return [f"pip install failed:\n{installed.stderr.decode(errors='replace')}"]

    empty = work / "empty"
    empty.mkdir()
    clean = {
        k: v
        for k, v in os.environ.items()
        if k not in ("PYTHONPATH", "FANTASY_LORE_DATA_DIR")
    }
    clean["PYTHONIOENCODING"] = "utf-8"
    checkout_env = {**clean, "PYTHONPATH": str(ROOT / "python")}
    installed_cli = [python, "-m", "fantasy_lore"]
    checkout_cli = [sys.executable, "-m", "fantasy_lore"]
    profile = PROFILE.read_bytes()

    where = run(
        [python, "-c", "import fantasy_lore; print(fantasy_lore.__file__)"],
        cwd=empty,
        env=clean,
    )
    location = where.stdout.decode().strip()
    if "site-packages" not in location:
        problems.append(
            f"fantasy_lore was imported from {location}, not from site-packages"
        )

    for label, args, stdin in (
        (
            "json",
            ["generate", "--type", "city", "--seed", "42", "--format", "json"],
            None,
        ),
        (
            "profile",
            ["generate", "--profile", "-", "--format", "json", "--coherent"],
            profile,
        ),
        (
            "profile (markdown, es)",
            ["generate", "--profile", "-", "--format", "markdown", "--lang", "es"],
            profile,
        ),
    ):
        got = run([*installed_cli, *args], cwd=empty, stdin=stdin, env=clean)
        want = run(
            [*checkout_cli, *args], cwd=ROOT / "python", stdin=stdin, env=checkout_env
        )
        if got.returncode != 0 or want.returncode != 0:
            problems.append(
                f"{label}: exit status {got.returncode} (package) / {want.returncode} (checkout)"
            )
        elif got.stdout != want.stdout:
            problems.append(f"{label}: the output differs from the checkout's")

    html = run(
        [
            *installed_cli,
            "generate",
            "--type",
            "village",
            "--seed",
            "1",
            "--format",
            "html",
        ],
        cwd=empty,
        env=clean,
    )
    if html.returncode != 0 or not html.stdout.lstrip().lower().startswith(
        b"<!doctype html"
    ):
        problems.append("--format html does not give an HTML page")

    stats = run([*installed_cli, "lore", "stats"], cwd=empty, env=clean)
    if stats.returncode != 0 or b"ENCLAVE LORE SUMMARY" not in stats.stdout:
        problems.append(
            "lore stats does not read the packaged lore file: "
            f"{stats.stderr.decode(errors='replace')!r}"
        )

    missing = run(
        [*installed_cli, "lore", "stats", "--data-dir", str(empty / "no-data")],
        cwd=empty,
        env=clean,
    )
    err = missing.stderr.decode(errors="replace")
    if missing.returncode == 0 or "Traceback" in err or "file not found" not in err:
        problems.append(
            f"lore stats with an empty data dir: expected a clean 'file not found', got {err!r}"
        )

    script = (
        "import importlib.metadata as m;"
        "print(sorted(str(f) for f in m.files('fantasy-lore') if 'licenses' in str(f)))"
    )
    licences = run([python, "-c", script], cwd=empty, env=clean).stdout.decode()
    for name in ("LICENSE", "LICENSE-OGL.txt"):
        if name not in licences:
            problems.append(f"{name} is not installed with the package")
    return problems


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    failed = False
    for name in argv:
        archive = Path(name).resolve()
        with tempfile.TemporaryDirectory() as tmp:
            problems = check_archive(archive, Path(tmp))
        if problems:
            failed = True
            print(f"FAIL {archive.name}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"ok   {archive.name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
