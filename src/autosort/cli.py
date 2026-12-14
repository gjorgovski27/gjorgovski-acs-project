"""Command-line interface and launcher for AutoSort."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import __version__
from .core import ScanResult, scan_folder


def format_report(result: ScanResult) -> str:
    lines = [
        f"AutoSort v{__version__}  |  PREVIEW ONLY - no files modified",
        f"Folder: {result.source}",
        f"Scanned: {result.file_count} files  |  Categories: {len(result.categories)}"
        f"  |  Duplicate copies: {result.duplicate_count}  |  Destination conflicts: {result.conflict_count}",
        "",
        f"{'FILENAME':<27} {'CATEGORY':<15} {'DUPLICATE OF':<23} PROPOSED DESTINATION",
        "-" * 102,
    ]
    for item in result.files:
        duplicate = item.duplicate_of or "-"
        lines.append(
            f"{item.filename[:26]:<27} {item.category:<15} {duplicate[:22]:<23} {item.destination}"
            + ("  [EXISTS]" if item.destination_exists else "")
        )
    lines.extend(["", "This version never moves, renames or deletes any files."])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="AutoSort v0.1: safely preview file organization")
    parser.add_argument("--folder", type=Path, help="Folder to scan; launches GUI when omitted")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of a text report")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)

    if args.folder is None:
        from .gui import launch
        launch()
        return 0

    try:
        result = scan_folder(args.folder)
    except (ValueError, PermissionError, OSError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(result.to_dict(), indent=2) if args.json else format_report(result))
    return 0
