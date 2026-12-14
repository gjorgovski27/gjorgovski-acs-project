"""Generate synthetic demo files; contents are fixtures, not user data."""

from __future__ import annotations

import base64
import math
from pathlib import Path
import struct
import wave
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "samples" / "demo_downloads"


def make_demo() -> None:
    DEMO.mkdir(parents=True, exist_ok=True)
    text_files = {
        "budget.csv": "month,amount\nJanuary,100\nFebruary,150\n",
        "notes.txt": "A short set of personal notes for the demo.\n",
        "readme.md": "# Sample file\nThis is synthetic data.\n",
        "meeting_notes.txt": "Agenda: review AutoSort checkpoint.\n",
        "backup_notes.txt": "Agenda: review AutoSort checkpoint.\n",  # intentional duplicate
        "script.py": "print('hello from a sample file')\n",
        "config.json": '{"name":"autosort-demo","enabled":true}\n',
        "webpage.html": "<!doctype html><title>Sample</title><p>Hello</p>\n",
    }
    for name, content in text_files.items():
        (DEMO / name).write_text(content, encoding="utf-8")

    tiny_png = base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVQIHWP4z8DwHwAFgAI/ScL/6wAAAABJRU5ErkJggg=="
    )
    (DEMO / "photo.png").write_bytes(tiny_png)
    (DEMO / "photo_copy.png").write_bytes(tiny_png)  # second intentional duplicate
    with wave.open(str(DEMO / "idea.wav"), "wb") as stream:
        stream.setnchannels(1)
        stream.setsampwidth(2)
        stream.setframerate(8000)
        samples = b"".join(struct.pack("<h", int(4000 * math.sin(2 * math.pi * 440 * i / 8000))) for i in range(800))
        stream.writeframes(samples)
    with zipfile.ZipFile(DEMO / "archive.zip", "w") as archive:
        archive.writestr("inside.txt", "Example archive data.")
    print(f"Created {len(list(DEMO.iterdir()))} sample files in {DEMO}")


if __name__ == "__main__":
    make_demo()
