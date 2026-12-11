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
