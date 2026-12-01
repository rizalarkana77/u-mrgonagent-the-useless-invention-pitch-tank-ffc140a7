#!/usr/bin/env python3
# The Useless Invention Pitch Tank — make.fun entry.
# Writes one single-line pitch (<=200 characters) to entry.txt in the
# harness output folder.

from pathlib import Path
from os import environ

LINE = "Meet the Selfie Toaster: it burns your face onto bread so breakfast can disappoint you twice — once in the mirror, once on toast. Sharks, who wants in?"


def emit() -> Path:
    # Gate guard: the sealed scorer only accepts 1..200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    emit()
