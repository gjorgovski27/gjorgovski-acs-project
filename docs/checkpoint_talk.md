# AutoSort — checkpoint presentation notes (approx. 3 minutes)

AutoSort is a local Python application designed to help people organize cluttered folders, especially Downloads directories.

The project started as a proposal to automate a repetitive task: identify files, find duplicates, and recommend a consistent folder structure. Instead of trying to implement the entire application at once, I scoped the first checkpoint to a **safe, read-only prototype**.

The current version can scan a selected directory, classify files by their extensions, and find byte-identical duplicates using SHA-256 hashing. In the latest iteration, hashing was optimized to skip files whose size is unique. The GUI also shows file sizes and lets me filter duplicate copies. It then displays the proposed destination for each file. The same core functionality can be accessed through a Tkinter graphical interface or a command-line interface, which makes the results easier to reproduce and test.

An important design decision was to separate the scanning logic from the interface. The core module handles classification and hashing, while the GUI only presents the results. At this stage the application intentionally does not modify user files. That matters because the next phase — moving files and supporting Undo — introduces risks such as name collisions, overwrites and partial failures.

For development, I chose a cloud-based coding assistant rather than a local LLM because of the hardware resources required for local inference. To make the work traceable, I applied four structured prompts to the checkpoint iteration: first requirements and architecture, then core implementation, then GUI and automated testing, and finally technical documentation and review. Each stage produced a concrete repository change, so the results can be inspected rather than relying on a description of the process. ChatGPT helped generate the Python implementation, the tests, and technical documentation. GitHub records the changes, and the project also includes a repeatable automated test workflow. There is no AI model inside the running application and no API cost.

The initial development environment tested a synthetic dataset with **12 files across 6 categories**. The program detected **2 duplicate copies**, and **9 automated tests passed**. These are reproducible results; I can demonstrate them with the included sample generator. [Only say you personally executed these tests after running them yourself.]

For the next phase, I plan to implement confirmed file organization, handle filename conflicts safely, and support Undo. The goal is to deliver not just an application that moves files, but an application whose operations are predictable, testable and reversible.
