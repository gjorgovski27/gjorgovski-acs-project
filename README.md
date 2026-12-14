# AutoSort — Intelligent File Organizer

A lightweight desktop utility for organizing cluttered folders. AutoSort examines files, detects exact duplicates, and previews an organized folder structure **before any changes are made**.

**Project:** Agentic Computer Science · UL FRI · 2026/27  
**Current milestone:** v0.2 — reviewed checkpoint prototype  
**Implementation:** Python 3.10+, Tkinter, Python standard library · no paid runtime APIs

## Project overview

Files tend to accumulate in Downloads folders with little structure. AutoSort aims to make organization predictable and reversible by showing the user exactly what will happen before any files are moved.

The first development milestone deliberately separates **analysis** from **execution**. This makes classification, duplicate detection, and the proposed organization easy to verify without risking the user's files.

### Implemented in v0.2

- Folder selection and scan preview using a Tkinter desktop interface, with file sizes and a duplicate-only filter.
- File classification into categories based on filename extensions.
- SHA-256 detection of **byte-identical** duplicates, with a file-size prefilter to skip unnecessary hashing.
- Proposed destination folders with collision warnings.
- Reproducible CLI and JSON output for testing and demonstration.

**Not yet implemented:** file moving, Undo, recursive scanning, or AI-based semantic classification. The current program never moves, renames, or deletes files.

## Architecture

```text
run_autosort.py             Entry point
src/autosort/core.py        Classification, SHA-256 hashing, scan and preview
src/autosort/cli.py         CLI arguments, terminal and JSON reports
src/autosort/gui.py         Tkinter presentation layer
tests/                     Automated behavior and safety tests
scripts/make_demo_folder.py  Reproducible synthetic demonstration files
docs/                      Design decisions, AI methodology, checkpoint evidence
```

The scanner is independent of the UI, so the same logic supports the desktop app, terminal reports and automated tests.

## Measurable goals

| ID | Acceptance criterion | Status |
| --- | --- | --- |
| G1 | Scan immediate files in a selected folder and classify known extensions | Implemented |
| G2 | Identify files with exactly equal content using SHA-256 | Implemented |
| G3 | Preview destinations without modifying original files | Implemented |
| G4 | Report proposed destinations that already exist | Implemented |
| G5 | Move files only with user approval and safe collision handling | Planned |
| G6 | Restore file locations through Undo | Planned |

## Installation and demo

Requires Python 3.10+ and a Python installation with Tkinter. Runtime functionality uses only the standard library. Run from the repository root:

```bash
python scripts/make_demo_folder.py
python run_autosort.py
```

Select `samples/demo_downloads` and choose **Scan folder** in the GUI.

For a reproducible terminal demo:

```bash
python run_autosort.py --folder samples/demo_downloads
python run_autosort.py --folder samples/demo_downloads --json
```

To run the tests locally:

```bash
python -m pip install pytest
python -m pytest -q
```

Automated GitHub Actions checks run the test suite and validate the demo output on Python 3.10, 3.11 and 3.12. The [first CI run on 14 December 2026](https://github.com/gjorgovski27/gjorgovski-acs-project/actions/runs/49284645243) passed on all three versions.

## Development method and use of AI

AutoSort was proposed for the **16 November 2026** project pitch. Its working v0.1 prototype and the subsequent v0.2 checkpoint refinement were implemented with cloud-based AI coding assistance on **14 December 2026**. These dates distinguish the earlier project proposal from actual implementation, rather than suggesting undocumented development days.

- **Development assistant actually used:** OpenAI ChatGPT, interface model label **GPT-6**; assisted with implementation, tests, documentation and development planning.
- **Other tools actually used:** GitHub for version control and publishing; Python and `pytest` for executable checks. GitHub Actions provides a repeatable verification workflow.
- **Why cloud models:** avoids running resource-intensive local LLM inference on the development machine.
- **Runtime AI:** none. AutoSort operates entirely locally without an LLM, account, API key or paid service.

The project was developed using OpenAI ChatGPT (GPT-6) as a cloud-based coding assistant, supporting implementation, testing, and documentation. The application was verified through automated tests using pytest and GitHub Actions, with all 16 tests passing across Python 3.10, 3.11, and 3.12. Additionally, the application was executed and manually tested on the developer's local machine, confirming that the implemented functionality operates as intended. The current prototype satisfies the objectives defined for the initial development milestone.

**Process:** define a limited milestone → implement independent core logic → add a desktop/CLI interface → write and execute tests → document results and limitations → publish changes in Git. The [four structured checkpoint prompts](docs/prompting_guide.md) were **applied to the v0.2 development pass** on 14 December, with corresponding specification, implementation, GUI/test and review artifacts. They are documented as staged instructions in one cloud-assistant session, not four separate model deployments.

## Checkpoint evidence

On a synthetic sample dataset, the prototype identified **12 files in 6 categories and 2 exact duplicate copies**. The initial prototype had nine passing tests. The checkpoint refinement expanded this to **16 passing tests**, verified both locally and in [GitHub Actions on Python 3.10–3.12](https://github.com/gjorgovski27/gjorgovski-acs-project/actions/runs/49286442956). The sample generator and tests make those results independently reproducible; verify them on your computer before presenting them as personally tested.

## Next milestone

1. Explicit confirmation and a dry-run review before performing any move.
2. Safe handling of existing destinations and filename conflicts.
3. Persistent move history and Undo, including failure recovery.
4. Integration tests for real moves and regression tests in CI.

Read the [checkpoint specification](docs/checkpoint_v02_spec.md), [prompt execution record](docs/prompting_guide.md), and [engineering review](docs/review_findings.md). Follow planned tasks in [Issue #1 — safe organization](https://github.com/gjorgovski27/gjorgovski-acs-project/issues/1) and [Issue #2 — Undo](https://github.com/gjorgovski27/gjorgovski-acs-project/issues/2). For the trade-offs, see [technical decisions](docs/technical_decisions.md), [checkpoint status](docs/checkpoint_status.md), and the [prompting guide](docs/prompting_guide.md).
