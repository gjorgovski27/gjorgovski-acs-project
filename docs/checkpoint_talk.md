# AutoSort — three-minute checkpoint speaking notes

AutoSort is a local desktop application intended to organize files automatically. Many people keep documents, images, archives, and other downloads mixed in the same folder, making it difficult to find anything.

For the checkpoint, I focused on a safe first milestone rather than immediately changing files on disk. The current Python application scans a selected folder and classifies its files based on extensions. It checks SHA-256 hashes to flag files with identical byte content, and displays suggested category folders. There is also a command-line version that prints the same results.

I chose cloud-based AI coding assistance because I don't want to run a large local LLM on my own hardware. A ChatGPT coding model generated the implementation and tests, while my role was to choose the problem and scope and to review the resulting behavior. The final application does not currently need an AI model at runtime, which means it is free to operate.

During development, the prototype was run on a synthetic test folder containing twelve files. It identified six categories and two duplicate copies, and nine automated tests passed in the development environment. The GitHub commits document the work in stages. I still need to independently test the code on my own computer.

For the final version, I plan to add an explicit button to organize the files, protection against overwriting existing files, and an Undo function. These operations are intentionally missing from the first prototype so I can test safety before modifying any real folders.
