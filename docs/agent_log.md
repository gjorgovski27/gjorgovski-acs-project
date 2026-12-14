# AutoSort — agentic development record

## Verified history

- **16 November 2026:** Project idea pitched as AutoSort — Intelligent File Organizer. This is a project/pitch date, not evidence that implementation took place that day.
- **14 December 2026:** Cloud-assisted v0.1 prototype, unit tests, demonstration assets and checkpoint documentation were produced and published.
- **14 December 2026, follow-up:** Four structured prompt instructions were applied to a v0.2 refinement: architecture/specification, core implementation, GUI and tests, documentation/review.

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

The original v0.1 request was conversational. In the follow-up session on 14 December the student asked the assistant to **run the four structured checkpoint prompts** from the previous draft and modify the project accordingly. The actual task directives and the resulting artifacts are now in [`docs/prompting_guide.md`](prompting_guide.md). These instructions were executed sequentially in one ChatGPT session (planning, coding, verification, documentation roles), **not** by four separate independently configured agents. The v0.2 iteration preserves the earlier Git history.

### v0.2 prompt-to-commit trace

| Prompt stage | Actual artifact | Commit |
| --- | --- | --- |
| 1 — Architecture/specification | `docs/checkpoint_v02_spec.md`; acceptance criteria and safety invariants | `c1347ef` |
| 2 — Core implementation | Size-prefiltered SHA-256 scanning and v0.2 version | `f7d50fc` |
| 3 — GUI and verification | File sizes, duplicate-only filtering; tests increased from 9 to 16 | `722f05c` |
| 4 — Documentation/review | Prompt record, review findings, reproducible results | Latest documentation commit |

**Verification for this iteration:** 16 pytest tests passed in the assistant's Python environment; a synthetic dataset still produced 12 files, 6 categories and 2 exact duplicate copies; a GUI smoke test under Xvfb showed 12 entries before filtering and 2 after filtering. [CI run 49286442956](https://github.com/gjorgovski27/gjorgovski-acs-project/actions/runs/49286442956) passed on Python 3.10/3.11/3.12. The student has not yet reported independent local test execution.

## Roles and responsibilities

- **Human:** Project selection and scope; approving design decisions; inspecting source; independently testing and demonstrating behavior; describing trade-offs and limitations.
- **Cloud coding assistant:** Source implementation, test generation, documentation drafting, code changes.
- **Test tools:** Python/pytest and GitHub Actions execute deterministic checks. They do not generate code as agents.
- **Version control:** GitHub preserves changes, reviewable commits and a linkable record.

Student-side verification and model details should be added only when actually performed/observed.

## What remains

v0.1 only previews; it does not move files, implement Undo, recurse into subfolders or classify content semantically. Next: formal safety requirements for moving files, filename conflict handling, reversible operations and tests for partial failures.
