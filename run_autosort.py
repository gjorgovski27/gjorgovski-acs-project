"""Run from the project directory: python run_autosort.py [--folder PATH]."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from autosort.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
