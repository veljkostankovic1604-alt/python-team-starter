from pathlib import Path

import example_script


def test_renames_uppercase_files(tmp_path: Path) -> None:
    (tmp_path / "REPORT.TXT").write_text("x")
    assert example_script.main([str(tmp_path)]) == example_script.EXIT_OK
    assert [p.name for p in tmp_path.iterdir()] == ["report.txt"]


def test_dry_run_changes_nothing(tmp_path: Path) -> None:
    (tmp_path / "REPORT.TXT").write_text("x")
    example_script.main([str(tmp_path), "--dry-run"])
    assert [p.name for p in tmp_path.iterdir()] == ["REPORT.TXT"]


def test_safe_to_rerun(tmp_path: Path) -> None:
    (tmp_path / "A.txt").write_text("x")
    assert example_script.lowercase_names(tmp_path, dry_run=False) == 1
    assert example_script.lowercase_names(tmp_path, dry_run=False) == 0


def test_bad_directory_returns_usage_code(tmp_path: Path) -> None:
    missing = tmp_path / "nope"
    assert example_script.main([str(missing)]) == example_script.EXIT_USAGE
