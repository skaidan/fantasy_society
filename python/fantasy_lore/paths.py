"""Locations of the data files used by the lore tools.

The place library (``enclave_lore.json``) ships inside the package. A data directory, given
as an explicit argument or in the ``FANTASY_LORE_DATA_DIR`` environment variable, overrides
it with its own ``enclave_lore/enclave_lore.json``.
"""

import os
from pathlib import Path

ENV_VAR = "FANTASY_LORE_DATA_DIR"

PACKAGED_LORE_JSON = Path(__file__).resolve().parent / "data" / "enclave_lore.json"
_DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def data_dir(override: str | Path | None = None) -> Path:
    """Return the data directory (explicit override > env var > repo default)."""
    if override is not None:
        return Path(override)
    env = os.environ.get(ENV_VAR)
    if env:
        return Path(env)
    return _DEFAULT_DATA_DIR


def lore_json(data: str | Path | None = None) -> Path:
    """The lore file: ``<data dir>/enclave_lore/enclave_lore.json`` when a data directory is
    given (argument or environment variable), else the copy packaged with the library."""
    if data is not None or os.environ.get(ENV_VAR):
        return lore_output_dir(data) / "enclave_lore.json"
    return PACKAGED_LORE_JSON


def lore_output_dir(data: str | Path | None = None) -> Path:
    """Directory where the generated lore is written."""
    return data_dir(data) / "enclave_lore"
