from pathlib import Path

from fantasy_lore import paths


def test_default_data_dir_is_repo_data(monkeypatch):
    monkeypatch.delenv(paths.ENV_VAR, raising=False)
    assert paths.data_dir().name == "data"
    assert paths.lore_output_dir().name == "enclave_lore"


def test_env_var_overrides_default(monkeypatch, tmp_path):
    monkeypatch.setenv(paths.ENV_VAR, str(tmp_path))
    assert paths.data_dir() == tmp_path
    assert paths.lore_json() == tmp_path / "enclave_lore" / "enclave_lore.json"
    assert paths.lore_output_dir() == tmp_path / "enclave_lore"


def test_explicit_argument_beats_env_var(monkeypatch, tmp_path):
    monkeypatch.setenv(paths.ENV_VAR, str(tmp_path / "env"))
    explicit = tmp_path / "explicit"
    assert paths.data_dir(explicit) == explicit
    assert paths.lore_output_dir(str(explicit)) == Path(explicit) / "enclave_lore"


def test_lore_json_defaults_to_the_packaged_file(monkeypatch):
    monkeypatch.delenv(paths.ENV_VAR, raising=False)
    assert paths.lore_json() == paths.PACKAGED_LORE_JSON
    assert paths.PACKAGED_LORE_JSON.is_file()
