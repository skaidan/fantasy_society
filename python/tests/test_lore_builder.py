from fantasy_lore import EnclaveLorelibrary
from fantasy_lore.paths import ANALYSIS_MD, ENCLAVES_MD


def test_data_files_exist():
    assert ANALYSIS_MD.is_file()
    assert ENCLAVES_MD.is_file()


def test_build_library_from_data():
    lib = EnclaveLorelibrary(str(ANALYSIS_MD), str(ENCLAVES_MD))
    places = lib.build()
    assert len(places) > 0
    assert all(p.name for p in places)


def test_missing_file_raises(tmp_path):
    import pytest

    from fantasy_lore import EnclaveAnalysisExtractor, EnclavesMarkdownExtractor

    missing = tmp_path / "nope.md"
    with pytest.raises(FileNotFoundError):
        EnclaveAnalysisExtractor(str(missing))
    with pytest.raises(FileNotFoundError):
        EnclavesMarkdownExtractor(str(missing))


def test_lore_builder_is_reproducible_with_seed():
    def lore(seed):
        lib = EnclaveLorelibrary(str(ANALYSIS_MD), str(ENCLAVES_MD), seed=seed)
        return [p.lore for p in lib.build()]

    assert lore(42) == lore(42)


def test_committed_lore_matches_seeded_build(tmp_path):
    import json

    from fantasy_lore.lore_builder import DEFAULT_LORE_SEED
    from fantasy_lore.paths import LORE_OUTPUT_DIR

    lib = EnclaveLorelibrary(str(ANALYSIS_MD), str(ENCLAVES_MD), seed=DEFAULT_LORE_SEED)
    lib.build()
    out = tmp_path / "enclave_lore.json"
    lib.export_json(str(out))
    committed = LORE_OUTPUT_DIR / "enclave_lore.json"
    assert json.loads(out.read_text(encoding="utf-8")) == json.loads(
        committed.read_text(encoding="utf-8")
    )
