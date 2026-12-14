# AutoSort — agentic development record

**Date:** 14 December 2026

**Cloud coding assistant:** OpenAI ChatGPT, interface label GPT-6. No immutable backend snapshot identifier is exposed in this ChatGPT session. The finished v0.1 application does not use a model or API at runtime.

**User's direction:** Build a small amount of real AutoSort progress for the Agentic Computer Science checkpoint, using cloud LLMs because a local model would consume too much RAM.

**Agent-derived implementation scope (not verbatim user instructions):** Classify immediate files by extension, detect byte-identical duplicates using SHA-256, show preview destinations in a CLI and Tkinter GUI, avoid making changes to source files, generate automated tests and a reproducible demo.

## Development stages

| Stage | AI-generated work | Verification | Git commit |
|---|---|---|---|
| Scope | Goals, assumptions, project documentation | Checked against the assignment | `docs: define AutoSort checkpoint scope and goals` |
| Implementation | Python scanner, duplicate hashing, CLI, GUI | Local CLI run and GUI launch | `feat: implement read-only AutoSort preview` |
| Tests | Nine pytest checks and synthetic sample generator | Automated tests and sample run | `test: add reproducible sample generator and unit tests` |
| Evidence | Status notes and test evidence | Reported from assistant's development environment | `docs: document checkpoint progress and test evidence` |

The repository was published through the connected GitHub integration from a previously created local prototype. **The four remote commits are reconstructed by development stage, not a byte-for-byte Git push of the original local commit SHAs.** The binary sample files and slide/screenshots are omitted from this repository version; the provided generator recreates sample files.

**Human responsibility:** The student chose the project and cloud development approach, should run the software and tests independently, review the implementation and be able to defend the architecture, and should record their own verification in subsequent commits.

## Limitations and next steps

The current scanner only checks immediate regular files, never moves files, and does not provide Undo. Duplicate detection means equal bytes, not similar content. Next stages: confirmation-based moving, collision protection, undo/recovery, more edge-case tests, then final report and demo. The API/model tag should only be reported as pinned if actually available and verifiable.
