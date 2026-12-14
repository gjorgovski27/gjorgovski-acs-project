# AI-assisted development: proposed prompts for the next sprint

**Status:** Prompt templates drafted on 14 December 2026. **These are NOT historical transcripts and were NOT used to generate the original v0.1 code.** Use them as the actual prompts in subsequent coding-agent sessions and save the exact prompt, tool/model identifier, date, outputs, tests and commit SHA.

A single cloud coding assistant can take several *roles* (planning, implementation, review). Roles are not separate models or agents unless separate tools were genuinely run.

## 1. Planning / specification prompt — proposed

> You are the software architect for AutoSort, a Python desktop file-organizer prototype. Review `README.md`, `src/autosort/`, and `tests/`. Design the smallest next increment: user-confirmed file moves with destination conflict handling. Do not write code yet. Produce (a) a list of invariants that protect user files; (b) file changes and module responsibilities; (c) edge cases; (d) measurable acceptance criteria; and (e) tests that must pass. Preserve the existing read-only scanner until the safety checks are ready. Avoid new dependencies unless justified.

**Expected artifact:** `docs/move_spec.md` reviewed before implementation.

## 2. Implementation prompt — proposed

> Implement only the approved move operation from `docs/move_spec.md`. Do not add Undo or unrelated features in this change. Preserve the existing scanner API and default preview-only behavior. Before any destructive action, require explicit confirmation; never overwrite existing files; handle duplicate filenames deterministically. Keep disk operations in a separate module from Tkinter. Add unit tests for successful moves, collisions, permissions, and partial failures. Report files changed, assumptions, and commands needed to verify. Do not claim tests were run unless you actually ran them.

**Expected artifact:** a small patch and associated tests.

## 3. Review / testing prompt — proposed

> Act as a critical reviewer of the proposed AutoSort change. Compare its code to the acceptance criteria. Look for data-loss risks, path traversal, symlink handling, name collisions, inconsistent move history, uncaught OS errors, and any behavior that silently changes user files. Do not merely summarize the code. Give reproducible failure cases and recommend minimal fixes. Run the tests if execution is available; distinguish verified findings from hypothetical concerns.

**Expected artifact:** review findings with reproduction and test evidence.

## 4. Documentation / checkpoint prompt — proposed

> Prepare a brief development-log entry from the actual changes and executed tests for this iteration. Include model/tool IDs as exposed, the date, acceptance criteria, tests run and outcomes, known limitations, and the Git commit. Clearly distinguish what the AI generated from what the student reviewed or tested. Do not invent historical prompts, model IDs or dates.

**Expected artifact:** an auditable log entry.

## Verification protocol for every future iteration

1. Record the **actual** prompt, model/tool and date.
2. Review changed files for scope and safety.
3. Run automated tests and a reproducible manual demonstration.
4. Record failures honestly and fix them in a follow-up iteration.
5. Commit the verified code and update the status and AI-use declaration.

For v0.1, the historical user request was conversational; `docs/agent_log.md` describes its resulting scope rather than pretending that any of these templates were used.
