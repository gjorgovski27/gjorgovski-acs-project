"""Pure, read-only scanning and planning for AutoSort.

This checkpoint deliberately never moves, renames, or deletes files.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass
from hashlib import sha256
from pathlib import Path


EXTENSIONS = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".md", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".ods", ".csv"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv", ".webm"},
    "Archives": {".zip", ".7z", ".rar", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".java", ".c", ".cpp", ".html", ".css", ".json", ".xml", ".sql", ".sh"},
}


@dataclass(frozen=True)
class FilePreview:
    filename: str
    category: str
    size: int
    destination: str
    duplicate_of: str | None
    destination_exists: bool

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class ScanResult:
    source: str
    files: tuple[FilePreview, ...]

    @property
    def file_count(self) -> int:
        return len(self.files)

    @property
    def categories(self) -> dict[str, int]:
        totals: dict[str, int] = {}
        for item in self.files:
            totals[item.category] = totals.get(item.category, 0) + 1
        return dict(sorted(totals.items()))

    @property
    def duplicate_count(self) -> int:
        return sum(item.duplicate_of is not None for item in self.files)

    @property
    def conflict_count(self) -> int:
        return sum(item.destination_exists for item in self.files)

    def to_dict(self) -> dict:
        return {
            "source": self.source,
            "file_count": self.file_count,
            "categories": self.categories,
            "duplicate_count": self.duplicate_count,
            "conflict_count": self.conflict_count,
            "files": [item.to_dict() for item in self.files],
            "dry_run": True,
        }


def classify(filename: str) -> str:
    """Classify by extension only, case-insensitively."""
    suffix = Path(filename).suffix.lower()
    for category, extensions in EXTENSIONS.items():
        if suffix in extensions:
            return category
    return "Other"


def file_digest(path: Path) -> str:
    """Hash file bytes in chunks; identical contents have the same digest."""
    digest = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def scan_folder(folder: str | Path) -> ScanResult:
    """Scan immediate regular files, propose destinations; do not modify files.

    The checkpoint intentionally does not recurse into subfolders.
    Symlinked files are skipped to avoid scanning unexpected paths.
    Files with unique sizes do not need content hashes for duplicate detection.
    """
    root = Path(folder).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Not a directory: {root}")

    candidates: list[tuple[Path, int]] = []
    for path in sorted(root.iterdir(), key=lambda p: p.name.casefold()):
        if path.is_symlink() or not path.is_file():
            continue
        candidates.append((path, path.stat().st_size))

    size_counts = Counter(size for _, size in candidates)
    first_seen: dict[tuple[int, str], str] = {}
    entries: list[FilePreview] = []
    for path, size in candidates:
        original: str | None = None
        if size_counts[size] > 1:
            # Equal byte length is necessary (not sufficient) for a duplicate.
            fingerprint = (size, file_digest(path))
            original = first_seen.get(fingerprint)
            if original is None:
                first_seen[fingerprint] = path.name

        category = classify(path.name)
        destination = root / category / path.name
        entries.append(
            FilePreview(
                filename=path.name,
                category=category,
                size=size,
                destination=str(destination.relative_to(root)),
                duplicate_of=original,
                destination_exists=destination.exists(),
            )
        )

    return ScanResult(source=str(root), files=tuple(entries))
