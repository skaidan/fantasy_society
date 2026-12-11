"""Filesystem locations shared by the lore tools."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data"
ENCLAVES_MD = DATA_DIR / "enclaves.md"
ANALYSIS_MD = DATA_DIR / "ENCLAVE_ANALYSIS.md"
LORE_OUTPUT_DIR = DATA_DIR / "enclave_lore"
