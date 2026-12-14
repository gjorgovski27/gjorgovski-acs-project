"""Small Tkinter interface for showing actual read-only scan results."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from .core import FilePreview, ScanResult, scan_folder

BG = "#f6f7f9"
INK = "#23282e"
MUTED = "#69737c"
ACCENT = "#31689e"


def format_size(byte_count: int) -> str:
    """Format the recorded file size without changing its original value."""
    if byte_count < 1024:
        return f"{byte_count} B"
    for unit in ("KiB", "MiB", "GiB", "TiB"):
        byte_count /= 1024
        if byte_count < 1024:
            return f"{byte_count:.1f} {unit}"
    return f"{byte_count:.1f} PiB"


def visible_files(result: ScanResult, duplicates_only: bool) -> tuple[FilePreview, ...]:
    """Filter an existing scan snapshot; never rescan or mutate the folder."""
    if duplicates_only:
        return tuple(item for item in result.files if item.duplicate_of is not None)
    return result.files


class AutoSortApp:
    def __init__(self, root: tk.Tk, initial_folder: str = "") -> None:
        self.root = root
        root.title("AutoSort  |  checkpoint prototype v0.2")
        root.geometry("1060x630")
        root.minsize(800, 500)
        root.configure(background=BG)
        self.folder_var = tk.StringVar(value=initial_folder)
        self.summary_var = tk.StringVar(value="Choose a folder to preview its files.")
        self.duplicates_only_var = tk.BooleanVar(value=False)
        self.last_result: ScanResult | None = None
        self._create_widgets()
        if initial_folder:
            self.scan()

    def _create_widgets(self) -> None:
        tk.Label(self.root, text="AutoSort", bg=BG, fg=INK, font=("DejaVu Sans", 24, "bold")).pack(
            anchor="w", padx=32, pady=(24, 0)
        )
        tk.Label(
            self.root, text="A safe preview of how your files could be organized",
            bg=BG, fg=MUTED, font=("DejaVu Sans", 11),
        ).pack(anchor="w", padx=32, pady=(0, 20))

        toolbar = tk.Frame(self.root, bg=BG)
        toolbar.pack(fill="x", padx=32)
        ttk.Entry(toolbar, textvariable=self.folder_var).pack(side="left", fill="x", expand=True, ipady=5)
        ttk.Button(toolbar, text="Browse", command=self.browse).pack(side="left", padx=(10, 0))
        ttk.Button(toolbar, text="Scan folder", command=self.scan).pack(side="left", padx=(10, 0))

        tk.Label(
            self.root, textvariable=self.summary_var, bg=BG, fg=INK,
            font=("DejaVu Sans", 10, "bold"),
        ).pack(anchor="w", padx=32, pady=(23, 12))

        ttk.Checkbutton(
            self.root, text="Show duplicate copies only",
            variable=self.duplicates_only_var, command=self.render,
        ).pack(anchor="w", padx=32, pady=(0, 10))

        table_frame = tk.Frame(self.root, background=BG)
        table_frame.pack(fill="both", expand=True, padx=32, pady=(0, 12))
        cols = ("filename", "category", "size", "duplicate", "destination")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", selectmode="browse")
        for key, label, width in [
            ("filename", "File", 200), ("category", "Category", 130),
            ("size", "Size", 95), ("duplicate", "Duplicate of", 160),
            ("destination", "Proposed destination", 340),
        ]:
            self.tree.heading(key, text=label)
            self.tree.column(key, width=width, minwidth=80)
        self.tree.tag_configure("duplicate", foreground="#ab5b28")
        self.tree.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(table_frame, command=self.tree.yview)
        scroll.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scroll.set)

        line = tk.Frame(self.root, height=1, bg="#dfe3e8")
        line.pack(fill="x", padx=32, pady=(2, 12))
        tk.Label(
            self.root,
            text="CHECKPOINT VERSION  •  Preview only: no files are moved, renamed or deleted",
            bg=BG, fg=MUTED, font=("DejaVu Sans", 9),
        ).pack(anchor="w", padx=32, pady=(0, 20))

    def browse(self) -> None:
        chosen = filedialog.askdirectory()
        if chosen:
            self.folder_var.set(chosen)
            self.scan()

    def scan(self) -> None:
        try:
            result = scan_folder(Path(self.folder_var.get()))
        except (ValueError, PermissionError, OSError) as exc:
            messagebox.showerror("Unable to scan", str(exc))
            return
        self.last_result = result
        self.render()

    def render(self) -> None:
        """Render the cached scan, optionally filtering to duplicate copies."""
        self.tree.delete(*self.tree.get_children())
        result = self.last_result
        if result is None:
            return
        visible = visible_files(result, self.duplicates_only_var.get())
        for item in visible:
            self.tree.insert(
                "", "end", values=(
                    item.filename, item.category, format_size(item.size),
                    item.duplicate_of or "—", item.destination,
                ), tags=("duplicate",) if item.duplicate_of else (),
            )
        self.summary_var.set(
            f"{result.file_count} files found   •   {len(result.categories)} categories"
            f"   •   {result.duplicate_count} duplicate copies   •   {result.conflict_count} conflicts"
            f"   •   {len(visible)} shown"
        )


def launch(initial_folder: str = "") -> None:
    root = tk.Tk()
    ttk.Style().theme_use("clam")
    AutoSortApp(root, initial_folder)
    root.mainloop()
