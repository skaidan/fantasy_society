import json
import shutil
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.cli import main
from fantasy_lore.hooks import lore_text
from fantasy_lore.i18n import Language
from fantasy_lore.interactive import InteractiveSession
from fantasy_lore.paths import analysis_md, enclaves_md, lore_output_dir


def run(capsys, *argv):
    code = main(list(argv))
    captured = capsys.readouterr()
    return code, captured.out, captured.err


@pytest.mark.parametrize("stype", list(SettlementType))
def test_generate_full_contains_name(capsys, stype):
    code, out, _ = run(capsys, "generate", "--type", stype.name, "--seed", "42")
    expected = EnclaveGenerator().generate_settlement(stype, seed=42)
    assert code == 0
    assert expected.name in out
    assert "NARRATIVE" in out


def test_type_is_case_insensitive(capsys):
    code, out, _ = run(capsys, "generate", "--type", "city", "--seed", "7", "--format", "json")
    assert code == 0
    assert json.loads(out)["settlement_type"] == "city"


@pytest.mark.parametrize("text", ["TRADING_POST", "trading_post", "trading-post", "Trading_Post"])
def test_type_accepts_name_and_value(capsys, text):
    code, out, _ = run(capsys, "generate", "--type", text, "--seed", "7", "--format", "json")
    assert code == 0
    assert json.loads(out)["settlement_type"] == "trading_post"


@pytest.mark.parametrize("stype", list(SettlementType))
def test_json_matches_export(capsys, stype):
    code, out, _ = run(capsys, "generate", "--type", stype.name, "--seed", "6578", "-f", "json")
    system = EnclaveGenerator()
    expected = system.export_to_json(system.generate_settlement(stype, seed=6578))
    assert code == 0
    assert json.loads(out) == json.loads(expected)


def test_count_json_is_reproducible_array(capsys):
    args = ("generate", "--type", "VILLAGE", "--count", "3", "--seed", "5", "--format", "json")
    code, first, _ = run(capsys, *args)
    _, second, _ = run(capsys, *args)
    assert code == 0
    data = json.loads(first)
    assert len(data) == 3
    assert [d["seed"] for d in data] == [5, 6, 7]
    assert first == second


def test_count_defaults_to_summary(capsys):
    code, out, _ = run(capsys, "generate", "--type", "CITY", "--count", "2", "--seed", "1")
    names = [s.name for s in EnclaveGenerator().generate_multiple(2, SettlementType.CITY, seed=1)]
    assert code == 0
    assert "NARRATIVE" not in out
    assert all(name in out for name in names)


def test_seed_text_equals_numeric_seed(capsys):
    _, by_text, _ = run(
        capsys, "generate", "--type", "CITY", "--seed-text", "dragon", "--format", "json"
    )
    _, by_seed, _ = run(
        capsys, "generate", "--type", "CITY", "--seed", "925260", "--format", "json"
    )
    assert by_text == by_seed


def test_custom_name(capsys):
    code, out, _ = run(capsys, "generate", "--type", "VILLA", "--seed", "1", "--name", "Eldoria")
    assert code == 0
    assert "Eldoria" in out


def test_invalid_type_fails(capsys):
    code, out, err = run(capsys, "generate", "--type", "castle")
    assert code != 0
    assert out == ""
    assert "castle" in err
    assert "city" in err


def test_usage_error_returns_code(capsys):
    code, _, err = run(capsys, "generate", "--seed", "x")
    assert code == 2
    assert err


def test_name_with_count_rejected(capsys):
    code, _, err = run(capsys, "generate", "--count", "2", "--name", "X")
    assert code == 2
    assert "--name" in err


@pytest.fixture
def lore_data(tmp_path):
    """A private copy of the data files so builds never touch the repository."""
    if not enclaves_md().is_file():
        pytest.skip("data/enclaves.md (the source book) is not distributed")
    shutil.copy(enclaves_md(), tmp_path / "enclaves.md")
    shutil.copy(analysis_md(), tmp_path / "ENCLAVE_ANALYSIS.md")
    return tmp_path


def test_lore_stats(capsys, lore_data):
    code, out, _ = run(capsys, "--data-dir", str(lore_data), "lore", "stats")
    assert code == 0
    assert "ENCLAVE LORE SUMMARY" in out


def test_lore_search(capsys, lore_data):
    code, out, _ = run(capsys, "--data-dir", str(lore_data), "lore", "search", "inn")
    assert code == 0
    assert "Found" in out


def test_lore_show_and_unknown(capsys, lore_data):
    code, out, _ = run(capsys, "--data-dir", str(lore_data), "lore", "show", "Blacksmith")
    assert code == 0
    assert "PLACE DETAILS: Blacksmith" in out
    code, _, err = run(capsys, "--data-dir", str(lore_data), "lore", "show", "No Such Place")
    assert code == 1
    assert "not found" in err


def test_lore_list_json_and_type_filter(capsys, lore_data):
    code, out, _ = run(
        capsys, "--data-dir", str(lore_data), "lore", "list", "--type", "shop", "--json"
    )
    data = json.loads(out)
    assert code == 0
    assert data["total"] == len(data["places"]) > 0
    assert {p["type"] for p in data["places"]} == {"shop"}


def test_lore_list_invalid_type(capsys, lore_data):
    code, _, err = run(capsys, "--data-dir", str(lore_data), "lore", "list", "--type", "bogus")
    assert code == 2
    assert "bogus" in err


def test_lore_export_type(capsys, lore_data, tmp_path):
    target = tmp_path / "shops.json"
    code, _, _ = run(
        capsys, "--data-dir", str(lore_data), "lore", "export-type", "shop", str(target)
    )
    assert code == 0
    assert json.loads(target.read_text(encoding="utf-8"))["type"] == "shop"


def test_lore_build_writes_to_data_dir_and_matches_committed(capsys, lore_data):
    code, out, _ = run(capsys, "--data-dir", str(lore_data), "lore", "build")
    assert code == 0
    built = lore_data / "enclave_lore" / "enclave_lore.json"
    assert built.is_file()
    assert (lore_data / "enclave_lore" / "enclave_lore.md").is_file()
    committed = lore_output_dir() / "enclave_lore.json"
    assert json.loads(built.read_text(encoding="utf-8")) == json.loads(
        committed.read_text(encoding="utf-8")
    )


def test_empty_data_dir_fails_clearly(capsys, tmp_path):
    code, out, err = run(capsys, "--data-dir", str(tmp_path), "lore", "build")
    assert code != 0
    assert "file not found" in err
    assert "--data-dir" in err
    assert not (tmp_path / "enclave_lore").exists()


def test_env_var_data_dir_is_used(capsys, monkeypatch, tmp_path):
    monkeypatch.setenv("FANTASY_LORE_DATA_DIR", str(tmp_path))
    code, _, err = run(capsys, "lore", "stats")
    assert code == 1
    assert "file not found" in err


def test_interactive_generate_one_and_quit(monkeypatch, capsys, tmp_path):
    # menu 1 -> type 4 (City) -> name -> seed text -> menu 0
    answers = iter(["1", "4", "Testville", "dragon", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    session = InteractiveSession(export_dir=tmp_path)
    session.run()
    out = capsys.readouterr().out
    assert session.last_settlement is not None
    assert session.last_settlement.name == "Testville"
    assert session.last_settlement.seed == 925260
    assert "Testville" in out
    assert "Goodbye" in out


def test_interactive_export_last(monkeypatch, tmp_path):
    answers = iter(["1", "5", "", "42", "4", "1", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    session = InteractiveSession(export_dir=tmp_path)
    session.run()
    exported = list(tmp_path.glob("*.json"))
    assert len(exported) == 1
    assert json.loads(exported[0].read_text(encoding="utf-8"))["seed"] == 42


def test_interactive_batch(monkeypatch, capsys, tmp_path):
    answers = iter(["2", "2", "3", "10", "n", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    session = InteractiveSession(export_dir=tmp_path)
    session.run()
    assert "Generated 3 settlements" in capsys.readouterr().out
    assert session.last_settlement is not None
    assert session.last_settlement.seed == 12


def test_seed_and_seed_text_are_exclusive(capsys):
    code, _, err = run(capsys, "generate", "--seed", "1", "--seed-text", "x")
    assert code == 2
    assert "not allowed" in err


def test_interactive_eof_mid_action_ends_cleanly(monkeypatch, capsys, tmp_path):
    answers = iter(["1", "4"])  # menu -> type, then input closes at the name prompt

    def fake_input(prompt=""):
        try:
            return next(answers)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr("builtins.input", fake_input)
    InteractiveSession(export_dir=tmp_path).run()
    assert "Goodbye" in capsys.readouterr().out


def test_unexpected_exception_returns_1(monkeypatch, capsys, lore_data):
    def boom(self):
        raise ValueError("kaboom")

    monkeypatch.setattr("fantasy_lore.cli.LoreLibrary.build", boom)
    code, out, err = run(capsys, "--data-dir", str(lore_data), "lore", "stats")
    assert code == 1
    assert "Error: kaboom" in err


def test_export_type_unwritable_output_reports_file(capsys, lore_data, tmp_path):
    target = tmp_path / "missing_dir" / "out.json"
    code, _, err = run(
        capsys, "--data-dir", str(lore_data), "lore", "export-type", "shop", str(target)
    )
    assert code == 1
    assert "could not" in err and "out.json" in err
    assert "--data-dir" not in err


def test_data_dir_after_subcommand(capsys, tmp_path):
    code, _, err = run(capsys, "lore", "stats", "--data-dir", str(tmp_path))
    assert code == 1
    assert "file not found" in err
    code, _, err = run(capsys, "lore", "--data-dir", str(tmp_path), "stats")
    assert code == 1


def test_data_dir_top_level_not_clobbered(capsys, lore_data):
    code, out, _ = run(capsys, "--data-dir", str(lore_data), "lore", "stats")
    assert code == 0


def test_empty_data_dir_is_usage_error(capsys):
    code, _, err = run(capsys, "--data-dir", "", "lore", "stats")
    assert code == 2


def test_format_lore(capsys):
    code, out, _ = run(
        capsys, "generate", "--type", "CITY", "--seed", "3", "--format", "lore", "--lang", "en"
    )
    s = EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=3)
    assert code == 0
    assert out.strip() == lore_text(s, Language.EN)


def test_format_lore_count_has_headers(capsys):
    code, out, _ = run(
        capsys, "generate", "--type", "VILLA", "--count", "2", "--seed", "3", "-f", "lore"
    )
    batch = EnclaveGenerator().generate_multiple(2, SettlementType.VILLA, seed=3)
    assert code == 0
    for s in batch:
        assert f"# {s.name}\n" in out


def test_output_file(capsys, tmp_path):
    target = tmp_path / "city.json"
    code, out, _ = run(
        capsys, "generate", "--type", "CITY", "--seed", "9", "-f", "json", "-o", str(target)
    )
    assert code == 0
    assert out == ""
    system = EnclaveGenerator()
    expected = system.export_to_json(system.generate_settlement(SettlementType.CITY, seed=9))
    assert json.loads(target.read_text(encoding="utf-8")) == json.loads(expected)


# -- bilingual output ---------------------------------------------------------


def _lore(capsys, *argv):
    return run(capsys, "generate", "--type", "CITY", "--seed", "3", *argv)


@pytest.mark.parametrize("fmt", ["summary", "full", "lore"])
def test_lang_en_es_both(capsys, fmt):
    s = EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=3)
    _, en, _ = _lore(capsys, "-f", fmt, "--lang", "en")
    _, es, _ = _lore(capsys, "-f", fmt, "--lang", "es")
    _, both, _ = _lore(capsys, "-f", fmt)  # the default is both
    assert "ENGLISH" not in en and "ESPAÑOL" not in en and "Ciudad:" not in en
    assert "ENGLISH" not in es and "ESPAÑOL" not in es and "City:" not in es
    assert s.name in en and s.name in es
    if fmt == "lore":
        assert f"City: {s.name}" in en and f"Ciudad: {s.name}" in es
    heading_en, heading_es = "=" * 20 + " ENGLISH " + "=" * 20, "=" * 20 + " ESPAÑOL " + "=" * 20
    assert both == f"{heading_en}\n{en.rstrip(chr(10))}\n\n{heading_es}\n{es}"
    assert both.index(heading_en) < both.index(heading_es)


def test_default_is_both_languages(capsys):
    _, out, _ = run(capsys, "generate", "--type", "VILLAGE", "--seed", "42")
    assert "ENGLISH" in out and "ESPAÑOL" in out
    assert "NARRATIVE (LORE)" in out and "RELATO (LORE)" in out
    name = EnclaveGenerator().generate_settlement(SettlementType.VILLAGE, seed=42).name
    assert f"Village: {name}" in out and f"Pueblo: {name}" in out


def test_lang_does_not_change_json(capsys):
    outputs = [
        _lore(capsys, "-f", "json", *extra)[1] for extra in ((), ("--lang", "en"), ("-l", "es"))
    ]
    assert outputs[0] == outputs[1] == outputs[2]
    lore = json.loads(outputs[0])["lore"]
    assert set(lore) == {"en", "es"}
    assert lore["en"].startswith("City: ") and "#" not in lore["en"].split("\n")[0]
    assert lore["es"].startswith("Ciudad: ")


def test_lang_count_lore_has_headers_and_both(capsys):
    code, out, _ = run(
        capsys, "generate", "--type", "VILLA", "--count", "2", "--seed", "3", "-f", "lore"
    )
    assert code == 0
    assert out.count("ENGLISH") == out.count("ESPAÑOL") == 2


def test_invalid_lang_is_a_usage_error(capsys):
    code, _, err = run(capsys, "generate", "--lang", "fr")
    assert code == 2
    assert "fr" in err


def test_name_given_by_the_user_is_not_translated(capsys):
    _, out, _ = run(capsys, "generate", "--type", "CITY", "--seed", "3", "--name", "Eldoria")
    assert out.count("Eldoria") >= 4
    assert "Ciudad #" not in out


def test_lore_search_is_accent_and_case_insensitive_in_both_languages(capsys, lore_data):
    base = ("--data-dir", str(lore_data), "lore")
    for query in ("medico", "MÉDICO", "healer", "boticario"):
        _, out, _ = run(capsys, *base, "search", query)
        assert "Healer / Médico/boticario" in out, query
    _, out, _ = run(capsys, *base, "search", "posada", "--lang", "es")
    assert "Posada (service)" in out
    assert "Inn" not in out
    _, out, _ = run(capsys, *base, "search", "POSADA", "--lang", "en")
    assert "  - Inn (service)" in out


def test_lore_show_either_language_and_both_texts(capsys, lore_data):
    base = ("--data-dir", str(lore_data), "lore", "show")
    for name in ("Inn", "inn", "Posada", "POSADA"):
        code, out, _ = run(capsys, *base, name)
        assert code == 0
        assert "PLACE DETAILS: Inn / Posada" in out
        assert "--- English ---" in out and "--- Español ---" in out
        assert (
            "Su razón de ser son los servicios esenciales" in out
            and "Its essence is tied to" in out
        )
    _, out, _ = run(capsys, *base, "temple", "--lang", "es")
    assert "--- English ---" not in out and "Templo" in out
    _, out, _ = run(capsys, *base, "MEDICO/boticario")
    assert "Médico/boticario" in out


def test_lore_list_languages_and_json(capsys, lore_data):
    base = ("--data-dir", str(lore_data), "lore", "list")
    _, out, _ = run(capsys, *base, "--lang", "es")
    assert "  - Panadero" in out and "Baker" not in out
    _, out, _ = run(capsys, *base, "--lang", "en")
    assert "  - Baker" in out and "Panadero" not in out
    _, out, _ = run(capsys, *base)
    assert "  - Baker / Panadero" in out
    _, out, _ = run(capsys, *base, "--json", "--lang", "en")
    place = json.loads(out)["places"][0]
    assert set(place["name"]) == {"en", "es"}


def test_lore_json_places_have_both_languages(capsys, lore_data, tmp_path):
    target = tmp_path / "shops.json"
    run(capsys, "--data-dir", str(lore_data), "lore", "export-type", "shop", str(target))
    place = json.loads(target.read_text(encoding="utf-8"))["places"][0]
    for field in ("name", "description", "lore", "characteristics"):
        assert set(place[field]) == {"en", "es"}
    assert isinstance(place["characteristics"]["es"], list)


def test_lore_stats_languages(capsys, lore_data):
    _, es, _ = run(capsys, "--data-dir", str(lore_data), "lore", "stats", "--lang", "es")
    assert "RESUMEN DEL LORE" in es and "ENCLAVE LORE SUMMARY" not in es
    _, both, _ = run(capsys, "--data-dir", str(lore_data), "lore", "stats")
    assert "RESUMEN DEL LORE" in both and "ENCLAVE LORE SUMMARY" in both


def test_markdown_shows_both_languages_per_place(capsys, lore_data):
    run(capsys, "--data-dir", str(lore_data), "lore", "build")
    text = (lore_data / "enclave_lore" / "enclave_lore.md").read_text(encoding="utf-8")
    assert "### Inn / Posada" in text
    assert "**Lore (English):**" in text and "**Lore (español):**" in text


def test_interactive_shows_and_exports_both_languages(monkeypatch, capsys, tmp_path):
    answers = iter(["1", "6", "", "42", "4", "3", "0"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    InteractiveSession(export_dir=tmp_path).run()
    out = capsys.readouterr().out
    s = EnclaveGenerator().generate_settlement(SettlementType.FORTIFICATION, seed=42)
    assert "ENGLISH" in out and "ESPAÑOL" in out and f"Fortificación: {s.name}" in out
    stem = s.name.lower()
    text = (tmp_path / f"{stem}.txt").read_text(encoding="utf-8")
    assert "ENGLISH" in text and "ESPAÑOL" in text
    assert f"Fortification: {s.name}" in text and f"Fortificación: {s.name}" in text
    data = json.loads((tmp_path / f"{stem}.json").read_text(encoding="utf-8"))
    assert set(data["lore"]) == {"en", "es"}


def test_real_process_writes_utf8_to_pipes_and_files(tmp_path):
    import os
    import subprocess
    import sys

    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING")}
    env["PYTHONIOENCODING"] = "cp1252"  # what a legacy Windows pipe would use
    base = [sys.executable, "-m", "fantasy_lore", "generate", "-t", "city", "-s", "3", "-f", "lore"]
    done = subprocess.run(base + ["-l", "es"], capture_output=True, env=env, check=True)
    text = done.stdout.decode("utf-8")
    assert "UBICACIÓN" in text and "ANTIGÜEDAD" in text and "�" not in text
    target = tmp_path / "ciudad.txt"
    subprocess.run(base + ["-l", "both", "-o", str(target)], env=env, check=True)
    assert "ANTIGÜEDAD" in target.read_text(encoding="utf-8")


def test_lore_search_labels_languages_with_codes(capsys, lore_data):
    _, out, _ = run(capsys, "--data-dir", str(lore_data), "lore", "search", "inn")
    assert "[en]" in out and "[es]" in out
    assert "Language." not in out


def test_missing_lore_data_shows_the_data_dir_hint(capsys, tmp_path):
    code, _, err = run(capsys, "--data-dir", str(tmp_path), "lore", "stats")
    assert code == 1
    assert "file not found" in err and "--data-dir" in err


def test_unwritable_output_is_not_blamed_on_the_lore_data(capsys, tmp_path):
    target = tmp_path / "missing_folder" / "out.txt"
    code, _, err = run(capsys, "generate", "-t", "village", "-s", "1", "--output", str(target))
    assert code == 1
    assert "out.txt" in err and "could not" in err
    assert "--data-dir" not in err


# -- generate --profile ------------------------------------------------------

PROFILE = str(Path(__file__).resolve().parents[2] / "data" / "city_profiles" / "underhill.json")


def test_profile_sets_name_seed_type_and_districts(capsys):
    code, out, _ = run(capsys, "generate", "--profile", PROFILE, "-f", "json")
    assert code == 0
    data = json.loads(out)
    profile = json.loads(Path(PROFILE).read_text(encoding="utf-8"))
    assert data["name"] == "Underhill"
    assert data["seed"] == 12345
    assert data["settlement_type"] == "villa"
    assert [d["name"] for d in data["districts"]] == [d["name"] for d in profile["districts"]]
    assert len(data["worship_places"]) <= profile["buildings"]["temple"]


def test_profile_combines_with_other_options(capsys, tmp_path):
    out_file = tmp_path / "city.txt"
    code, out, _ = run(
        capsys,
        "generate",
        "--profile",
        PROFILE,
        "--type",
        "city",
        "--name",
        "Elsewhere",
        "--seed",
        "9",
        "--format",
        "lore",
        "--lang",
        "es",
        "--output",
        str(out_file),
    )
    assert code == 0 and out == ""
    text = out_file.read_text(encoding="utf-8")
    assert text.startswith("Ciudad: Elsewhere")
    names = [d["name"] for d in json.loads(Path(PROFILE).read_text(encoding="utf-8"))["districts"]]
    assert all(name in text for name in names)
    assert "se divide en 15 distritos" in text
    assert "--- English ---" not in text


def test_profile_with_count_is_a_usage_error(capsys):
    code, _, err = run(capsys, "generate", "--profile", PROFILE, "--count", "2")
    assert code == 2
    assert "--profile" in err


def test_invalid_profile_exits_1_naming_the_field(capsys, tmp_path):
    data = json.loads(Path(PROFILE).read_text(encoding="utf-8"))
    data["districts"][0]["wealth"] = "rich"
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(data), encoding="utf-8")
    code, _, err = run(capsys, "generate", "--profile", str(bad))
    assert code == 1
    assert "districts[0].wealth" in err and "Traceback" not in err

    code, _, err = run(capsys, "generate", "--profile", str(tmp_path / "missing.json"))
    assert code == 1 and "missing.json" in err
    assert "--data-dir" not in err


def test_profile_directory_and_non_object_errors(capsys, tmp_path):
    code, _, err = run(capsys, "generate", "--profile", str(tmp_path))
    assert code == 1 and "is a directory, not a profile file" in err
    array = tmp_path / "array.json"
    array.write_text("[]", encoding="utf-8")
    code, _, err = run(capsys, "generate", "--profile", str(array))
    assert code == 1 and "the profile must be a JSON object" in err
