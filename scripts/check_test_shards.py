"""Check that the CI shards of the Python tests are the whole collection, each test once.

Collects the tests without running them, once with no shard and once per shard
(``FANTASY_SHARD=k/N``, see ``python/tests/conftest.py``), and fails if the shards together are not
exactly the full collection or if a test is in two of them.

    python scripts/check_test_shards.py [N]      (N defaults to 4)
"""

from __future__ import annotations

import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

PYTHON_DIR = Path(__file__).resolve().parent.parent / "python"


def collect(shard: str | None) -> list[str]:
    env = dict(os.environ)
    env.pop("FANTASY_SHARD", None)
    if shard:
        env["FANTASY_SHARD"] = shard
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
        cwd=PYTHON_DIR,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    ids = [line for line in result.stdout.splitlines() if "::" in line]
    if result.returncode not in (0, 5) or not ids and shard is None:
        sys.exit(f"collection failed ({shard or 'all'}):\n{result.stdout}\n{result.stderr}")
    return ids


def main() -> int:
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    everything = collect(None)
    counts: Counter[str] = Counter()
    sizes = []
    for k in range(1, total + 1):
        ids = collect(f"{k}/{total}")
        sizes.append(len(ids))
        counts.update(ids)
    twice = sorted(i for i, n in counts.items() if n > 1)
    missing = sorted(set(everything) - set(counts))
    extra = sorted(set(counts) - set(everything))
    print(f"{len(everything)} tests; shard sizes {sizes}")
    if twice or missing or extra or len(everything) != len(set(everything)):
        print(f"twice: {twice[:10]}\nmissing: {missing[:10]}\nunknown: {extra[:10]}")
        return 1
    print("OK: the shards are the full collection, every test exactly once")
    return 0


if __name__ == "__main__":
    sys.exit(main())
