from pathlib import Path
import pytest
from autosort.core import classify, scan_folder


def test_known_extensions_case_insensitive():
    assert classify("holiday.JPG") == "Images"
    assert classify("work.PDF") == "Documents"
    assert classify("budget.csv") == "Spreadsheets"
    assert classify("myscript.py") == "Code"


def test_unknown_extension_falls_back_to_other():
    assert classify("file.unknown") == "Other"
    assert classify("LICENSE") == "Other"


def test_scans_only_immediate_files(tmp_path):
    (tmp_path / "notes.txt").write_text("hello")
    sub = tmp_path / "inner"
    sub.mkdir()
    (sub / "hidden.txt").write_text("not in v0.1")
    result = scan_folder(tmp_path)
    assert result.file_count == 1
    assert result.files[0].destination == "Documents/notes.txt"


def test_same_contents_detected_as_duplicate(tmp_path):
    (tmp_path / "a.txt").write_text("content")
    (tmp_path / "b.txt").write_text("content")
    result = scan_folder(tmp_path)
    assert result.duplicate_count == 1
    assert result.files[1].duplicate_of == "a.txt"


def test_similar_filenames_but_different_contents_are_not_duplicates(tmp_path):
    (tmp_path / "file.txt").write_text("one")
    (tmp_path / "file_copy.txt").write_text("two")
    assert scan_folder(tmp_path).duplicate_count == 0


def test_preview_does_not_change_files(tmp_path):
    (tmp_path / "report.pdf").write_bytes(b"abc")
    before = sorted(p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file())
    result = scan_folder(tmp_path)
    after = sorted(p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file())
    assert before == after == ["report.pdf"]
    assert not (tmp_path / "Documents").exists()
    assert result.files[0].destination == "Documents/report.pdf"


def test_destination_conflict_is_flagged(tmp_path):
    (tmp_path / "photo.png").write_bytes(b"x")
    folder = tmp_path / "Images"
    folder.mkdir()
    (folder / "photo.png").write_bytes(b"old")
    assert scan_folder(tmp_path).conflict_count == 1


def test_invalid_directory_raises(tmp_path):
    with pytest.raises(ValueError):
        scan_folder(tmp_path / "missing")


def test_symlinks_are_skipped_if_supported(tmp_path):
    target = tmp_path / "inside.txt"
    target.write_text("x")
    link = tmp_path / "link.txt"
    try:
        link.symlink_to(target)
    except (OSError, NotImplementedError):
        pytest.skip("Symlinks not supported")
    assert scan_folder(tmp_path).file_count == 1
