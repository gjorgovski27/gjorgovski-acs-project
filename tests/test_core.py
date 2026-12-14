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

def test_empty_directory_returns_no_items(tmp_path):
    result = scan_folder(tmp_path)
    assert result.file_count == 0
    assert result.categories == {}
    assert result.duplicate_count == 0


def test_duplicate_detected_even_across_different_extensions(tmp_path):
    (tmp_path / "one.jpg").write_bytes(b"same bytes")
    (tmp_path / "two.txt").write_bytes(b"same bytes")
    result = scan_folder(tmp_path)
    assert result.duplicate_count == 1
    assert result.files[1].duplicate_of == "one.jpg"


def test_unique_file_sizes_not_hashed(tmp_path, monkeypatch):
    import autosort.core as core
    (tmp_path / "a.txt").write_bytes(b"a")
    (tmp_path / "b.txt").write_bytes(b"bb")
    (tmp_path / "c.txt").write_bytes(b"ccc")
    called = []

    def tracked_digest(path):
        called.append(path.name)
        return "placeholder"

    monkeypatch.setattr(core, "file_digest", tracked_digest)
    result = core.scan_folder(tmp_path)
    assert result.file_count == 3
    assert result.duplicate_count == 0
    assert called == []


def test_same_size_candidates_are_hashed(tmp_path, monkeypatch):
    import autosort.core as core
    (tmp_path / "a.txt").write_bytes(b"abc")
    (tmp_path / "b.txt").write_bytes(b"xyz")
    (tmp_path / "c.txt").write_bytes(b"different size")
    called = []
    original = core.file_digest

    def tracked_digest(path):
        called.append(path.name)
        return original(path)

    monkeypatch.setattr(core, "file_digest", tracked_digest)
    result = core.scan_folder(tmp_path)
    assert result.duplicate_count == 0
    assert called == ["a.txt", "b.txt"]


def test_large_file_hashing_reads_all_chunks(tmp_path):
    from autosort.core import file_digest
    (tmp_path / "large.bin").write_bytes(b"a" * 1_100_000 + b"b")
    (tmp_path / "same.bin").write_bytes(b"a" * 1_100_000 + b"b")
    (tmp_path / "different.bin").write_bytes(b"a" * 1_100_000 + b"c")
    assert file_digest(tmp_path / "large.bin") == file_digest(tmp_path / "same.bin")
    assert file_digest(tmp_path / "large.bin") != file_digest(tmp_path / "different.bin")
    assert scan_folder(tmp_path).duplicate_count == 1
