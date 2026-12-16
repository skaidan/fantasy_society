"""The package ships the licence files: their copies in python/ must be the root ones."""

from pathlib import Path

import pytest

PYTHON_DIR = Path(__file__).resolve().parents[1]
ROOT = PYTHON_DIR.parent


@pytest.mark.parametrize("name", ["LICENSE", "LICENSE-OGL.txt"])
def test_the_copies_of_the_licence_files_are_the_root_ones(name):
    assert (PYTHON_DIR / name).read_bytes() == (ROOT / name).read_bytes()


def test_the_metadata_names_both_licences_and_ships_the_files():
    tomllib = pytest.importorskip("tomllib")  # Python 3.11+
    data = tomllib.loads((PYTHON_DIR / "pyproject.toml").read_text(encoding="utf-8"))
    project = data["project"]
    assert project["license"] == "MIT AND LicenseRef-OGL-1.0a"
    assert project["license-files"] == ["LICENSE", "LICENSE-OGL.txt"]
    assert project["name"] == "fantasy-lore"
