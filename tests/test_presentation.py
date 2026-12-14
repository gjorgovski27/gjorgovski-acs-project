"""Pure GUI model helpers can be tested without opening a Tk window."""

from autosort.core import scan_folder
from autosort.gui import format_size, visible_files


def test_size_formatter():
    assert format_size(0) == "0 B"
    assert format_size(900) == "900 B"
    assert format_size(1024) == "1.0 KiB"
    assert format_size(1536) == "1.5 KiB"
    assert format_size(1024 * 1024) == "1.0 MiB"


def test_duplicates_only_filters_cached_scan(tmp_path):
    (tmp_path / "a.txt").write_bytes(b"same")
    (tmp_path / "b.txt").write_bytes(b"same")
    (tmp_path / "c.txt").write_bytes(b"unique contents")
    result = scan_folder(tmp_path)
    assert len(visible_files(result, False)) == 3
    duplicate_only = visible_files(result, True)
    assert [item.filename for item in duplicate_only] == ["b.txt"]
    assert result.file_count == 3
    assert result.duplicate_count == 1
