# AutoSort v0.1 — technical decisions and verification

**Recorded:** 14 December 2026  
**Scope:** Read-only checkpoint implementation; not a completed file manager.

## Problem and boundary

A cluttered Downloads folder mixes documents, photos, archives, source files and other content. A useful organizer must first identify and explain its intended changes. Automatically changing users' files before testing recovery behavior would create an unnecessary data-loss risk.

The first checkpoint therefore delivers a **working preview**, not file-moving functionality.

## Design choices

| Decision | Rationale | Trade-off |
| --- | --- | --- |
| Python standard library and Tkinter | Minimal dependencies, cross-platform desktop demonstration | The GUI is intentionally basic |
| Separate `core.py` from GUI and CLI | Same rules can be tested without opening a desktop window | Multiple small modules to coordinate |
| File extension classification | Deterministic results, simple to explain and test | Cannot determine actual file content or semantics |
| SHA-256, streamed in chunks | Detects byte-identical copies without loading whole files into RAM | Processing time grows with file size; doesn't find near-duplicates |
| Scan immediate regular files; skip symlinks | Constrains the first milestone and unexpected filesystem traversal | Doesn't organize nested folders |
| No writes in v0.1 | Test analysis and safety first | Does not yet achieve automatic organization |
| Destination existence flag | Surfaces collisions before implementing moves | Collision resolution remains future work |

## Prototype acceptance checks

- Known extension categories are case-insensitive.
- Unknown extensions fall back to `Other`.
- Subfolders are not scanned recursively.
- Two files with identical bytes are marked as duplicates; similar filenames alone are not enough.
- Scanning does **not** create destination folders, move or delete files.
- Existing destination collisions are reported.
- Invalid folder paths generate an error.
- Symlinks are skipped where the platform supports them.

These acceptance checks are captured in `tests/test_core.py`.

## Reproducible demonstration

```bash
python scripts/make_demo_folder.py
python run_autosort.py --folder samples/demo_downloads --json
python -m pytest -q
```

Expected synthetic dataset result: **12 files, 6 categories, 2 duplicate copies**.

The recorded checkpoint result was produced in the assistant's development environment. Re-executing the tests or CI is independent verification; it must not be misrepresented as a historical test the student personally performed.

## Next implementation decision

File moving should be implemented as a separate module with explicit user approval, destination name resolution, journaled operations, rollback/Undo, and tests for partial failures. None of those safety properties is currently implemented.


## v0.2 checkpoint hardening — 14 December 2026

A structured architecture and implementation review identified unnecessary hashing in the original scanner. Since two different-sized files cannot have equal bytes, the scanner now groups candidates by file size and only calculates SHA-256 for size groups with two or more files. This is an optimization, not semantic duplicate matching. Test coverage explicitly verifies that uniquely sized files are not hashed, that same-size nonduplicates still are, and that large files spanning hashing chunks behave correctly.

The Tkinter GUI now shows human-readable file sizes and can filter an **already completed scan snapshot** to duplicate copies, avoiding repeated filesystem reads when toggling the filter. UI helper functions were separated to allow headless tests.

The app remains read-only. Files can change between size inspection and hashing; this snapshot/TOCTOU limitation and any handling of files deleted during a scan need further hardening in later iterations. CI for this change passed all 16 tests on Python 3.10, 3.11 and 3.12.
