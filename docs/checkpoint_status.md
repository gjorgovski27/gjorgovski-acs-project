# AutoSort — checkpoint status (14 December 2026)

**Status:** v0.1 read-only prototype implemented. Moving and Undo remain future work.

## Implemented

- Tkinter desktop interface for selecting and scanning a folder.
- Top-level file classification based on extension.
- SHA-256 checksums for detecting byte-identical duplicate copies.
- Destination folder preview, including existing-path conflict flags.
- Command-line and JSON reporting for repeatable demonstrations.

## Recorded verification

The prototype was tested in the assistant's execution environment using a generated folder with **12 files in 6 categories**; it correctly flagged **2 duplicate copies**. The automated test suite reported **9 passing tests**. The instructor can reproduce the demo and checks using the commands in the repository README. These were *not* tests performed on the student's own computer. In addition, the [GitHub Actions verification run](https://github.com/gjorgovski27/gjorgovski-acs-project/actions/runs/49284645243) succeeded on **Python 3.10, 3.11, and 3.12**, executing the test suite and checking the synthetic demo results.

## Use of AI

Cloud-based ChatGPT (interface model name GPT-6) was used on 14 December 2026 to implement the application and test suite. No paid API or local model is required to run AutoSort. The exact immutable backend model version is not exposed and has not been invented.

## Planned work

Allow user-approved file moves with name-collision safeguards, implement undo/recovery, and expand tests to empty folders, mixed formats, permissions, and move failures. Record each development stage in GitHub and document the method honestly.


## Project tracking

The next implementation steps are specified as [Issue #1: user-approved file moves](https://github.com/gjorgovski27/gjorgovski-acs-project/issues/1) and [Issue #2: Undo and operation history](https://github.com/gjorgovski27/gjorgovski-acs-project/issues/2). Both remain open and are not represented as implemented features.
