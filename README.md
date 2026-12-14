# AutoSort — Intelligent File Organizer

A local Python desktop utility that previews how a folder could be organized. This is the **v0.1 checkpoint prototype** for Agentic Computer Science at UL FRI.

**Safety:** v0.1 is read-only. It does not move, rename, or delete files. No API key, paid service, or local LLM is required to run it.

## Goals

- **G1 — Implemented:** Scan top-level files in a selected folder and classify them by extension.
- **G2 — Implemented:** Detect byte-identical duplicate copies using SHA-256.
- **G3 — Implemented:** Show the suggested destination for every file without changing the source.
- **G4 — Planned:** Add a confirmed file-moving operation, safe collision handling, and Undo.

## Requirements

Python 3.10+ and a Python installation that includes Tkinter. Runtime dependencies are from the standard library. Pytest is only required to run developer tests.

## Quick start

After cloning:

```bash
python scripts/make_demo_folder.py
python run_autosort.py
```

In the GUI, browse to `samples/demo_downloads` and choose **Scan folder**. Or run the command-line demo:

```bash
python run_autosort.py --folder samples/demo_downloads
python run_autosort.py --folder samples/demo_downloads --json
```

Optional tests:

```bash
python -m pip install pytest
python -m pytest -q
```

## How AI was used

Cloud-based OpenAI ChatGPT (interface label **GPT-6**) assisted with code, tests, interface, and development documentation on **14 December 2026**. The immutable model snapshot was not provided by the interface, so no pinned backend identifier is claimed. The app **does not call an LLM at runtime**.

The student selected the problem, requested a small demonstrable checkpoint, and must review the source code, independently test it, and explain the architecture. Test results recorded in this repository were produced in the assistant's execution environment, not yet on the student's computer.

See `docs/agent_log.md` and `docs/checkpoint_status.md` for the process, results, and remaining work. Commits are split by implementation stage.

## Limitations

This first version uses file extensions rather than content semantics; it scans immediate files only; duplicate detection means exact equal bytes, not similar photos or documents; and no automatic organization or Undo is available yet.