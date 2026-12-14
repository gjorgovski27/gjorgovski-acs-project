# AutoSort — agentic development record

## Verified history

- **16 November 2026:** Project idea pitched as AutoSort — Intelligent File Organizer. This is a project/pitch date, not evidence that implementation took place that day.
- **14 December 2026:** Cloud-assisted v0.1 prototype, unit tests, demonstration assets and checkpoint documentation were produced and published.

**Cloud assistant actually used:** OpenAI ChatGPT, interface model label **GPT-6**. The ChatGPT interface does not expose an immutable backend snapshot ID for this session; no pinned backend ID is claimed.

**Why cloud:** The student preferred not to allocate substantial local memory/RAM to running an LLM.

**Other tools actually used:** Python, Tkinter, pytest; GitHub for source control and publishing; GitHub Actions workflow added to enable repeatable tests. Its first run passed across Python 3.10, 3.11, and 3.12 on 14 December 2026. These are not additional AI agents.

**Original task (summary, not fabricated verbatim prompt):** Build a small amount of real AutoSort progress for the checkpoint; make it simple, free to operate, and presentable. Produce source, tests, demonstration and status notes.

**Scope interpreted by the coding assistant:** Analyze immediate files by extension, detect byte-identical duplicates using SHA-256, preview destinations through CLI and GUI, do not modify real files in v0.1, and provide reproducible tests.

## Implemented development stages

| Stage | Produced artifact | Validation |
| --- | --- | --- |
| Scope | Goals, assumptions, README | Checked against course assignment |
| Implementation | Scanner, duplicate detector, CLI and Tkinter GUI | CLI and GUI demonstrations in assistant environment |
| Verification | Pytest unit checks and synthetic sample generator | 9 tests passed; demo: 12 files, 6 categories, 2 duplicate copies |
| Documentation | Checkpoint notes, technical design, AI-use record | Described actual known results and limitations |
| Repeatability | GitHub Actions verification workflow | [First run succeeded](https://github.com/gjorgovski27/gjorgovski-acs-project/actions/runs/49284645243) on Python 3.10, 3.11 and 3.12 |

The first four GitHub commits were reconstructed by development stage when the previously created local prototype was published through the GitHub integration. They are **not a byte-for-byte Git push of the local commit IDs**. GitHub dates reflect publication, not invented dates of work.

The original request was conversational. The structured prompts in `docs/prompting_guide.md` are **proposed prompts for future development**, not transcripts of past interactions. The same cloud coding assistant can follow distinct planning, implementation and review roles, but those roles do not constitute separate AI agents unless distinct sessions actually occur.

## Roles and responsibilities

- **Human:** Project selection and scope; approving design decisions; inspecting source; independently testing and demonstrating behavior; describing trade-offs and limitations.
- **Cloud coding assistant:** Source implementation, test generation, documentation drafting, code changes.
- **Test tools:** Python/pytest and GitHub Actions execute deterministic checks. They do not generate code as agents.
- **Version control:** GitHub preserves changes, reviewable commits and a linkable record.

Student-side verification and model details should be added only when actually performed/observed.

## What remains

v0.1 only previews; it does not move files, implement Undo, recurse into subfolders or classify content semantically. Next: formal safety requirements for moving files, filename conflict handling, reversible operations and tests for partial failures.
