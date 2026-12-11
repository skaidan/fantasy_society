"""Locations of the data files used by the lore tools.

The data directory is resolved, in order, from an explicit argument, the
``FANTASY_LORE_DATA_DIR`` environment variable, or the ``data/`` folder of the
repository checkout (which only exists for editable installs).
"""

import os
from pathlib import Path

ENV_VAR = "FANTASY_LORE_DATA_DIR"

_DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def data_dir(override: str | Path | None = None) -> Path:
    """Return the data directory (explicit override > env var > repo default)."""
    if override is not None:
        return Path(override)
    env = os.environ.get(ENV_VAR)
    if env:
        return Path(env)
    return _DEFAULT_DATA_DIR


def enclaves_md(data: str | Path | None = None) -> Path:
    """Path to ``enclaves.md``."""
    return data_dir(data) / "enclaves.md"


def analysis_md(data: str | Path | None = None) -> Path:
    """Path to ``ENCLAVE_ANALYSIS.md``."""
    return data_dir(data) / "ENCLAVE_ANALYSIS.md"


def lore_output_dir(data: str | Path | None = None) -> Path:
    """Directory where the generated lore is written."""
    return data_dir(data) / "enclave_lore"
