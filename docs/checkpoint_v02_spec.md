# AutoSort checkpoint hardening — v0.2 specification

**Date:** 14 December 2026  
**Origin:** Architecture/specification prompt from the current AI-assisted development session (recorded in `docs/prompt_sessions.md`).  
**Status:** Approved scope for a small checkpoint iteration, **not** the complete file-organizing product.

## Problem and intended user

People accumulate mixed files in their Downloads folders. Before touching their files, AutoSort should provide an understandable, reproducible preview of classification, exact duplicates and proposed destinations.

## Architectural boundaries

- `src/autosort/core.py`: filesystem inspection and deterministic results. No mutating filesystem calls, no GUI imports.
- `src/autosort/cli.py`: terminal output and machine-readable JSON via the same core API.
- `src/autosort/gui.py`: folder picker, table and view controls; it does not duplicate classification or hashing rules.
- `tests/`: exercise the core and pure presentation helpers using temporary directories.

## Scope of the checkpoint improvement

1. Preserve the existing read-only top-level directory scan, extension-based categories, SHA-256 exact duplicate detection and CLI.
2. Avoid unnecessary content hashing: group files by size first, and hash only groups containing at least two files. Unique sizes cannot be byte-identical duplicates.
3. Display file sizes in the GUI to make the scan results more informative.
4. Add a GUI filter to show only duplicate copies, without rescanning or modifying files.
5. Increase automated coverage of edge cases and the read-only invariant.

## Safety invariants

- Scanning never calls `move`, `unlink`, `rename`, `mkdir` or similar write operations.
- The scan does not recurse into nested folders, follow symlinks, or leave the selected directory.
- Existing destination paths are only *reported*, not overwritten.
- Duplicate detection means equal **bytes**, not similar filenames.
- The UI must always label this version as preview-only.

## Acceptance criteria

| ID | Checkable result |
| --- | --- |
| A1 | Synthetic demo produces 12 files, 6 categories and 2 duplicate copies. |
| A2 | Equal content is flagged, even with different filenames/extensions; different contents are not. |
| A3 | No SHA-256 call is made for uniquely sized files. |
| A4 | GUI size and duplicate-filter helpers show correct values without altering scan results. |
| A5 | Scanning leaves file and folder names and file bytes unchanged. |
| A6 | Automated tests and CLI smoke checks pass on the supported Python versions. |

## Deferred beyond the checkpoint

Actual file moving, confirmation dialogs for moves, collision resolution, persistent undo history, recursive scanning and semantic AI categorization remain future milestones. Their absence is a deliberate scope boundary.

## Validation plan

Generate synthetic test files, run `python -m pytest -q`, inspect `python run_autosort.py --folder samples/demo_downloads --json`, and check the GitHub Actions matrix after pushing the code. Review any discrepancies before marking this iteration complete.
