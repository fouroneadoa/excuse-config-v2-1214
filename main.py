#!/usr/bin/env python3
"""Tickets to the Hello — one-line excuse entry.

Writes the entry text to entry.txt inside the grader output directory
(MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR). Standard library only.
"""

import os

ENTRY = (
    "Hello world asked me for privacy, so 399 config lines formed a "
    "human wall around it — and line 77 is selling tickets to the hello."
)


def validate_entry(text):
    """Check the entry fits the gate: 1 to 300 characters, one line."""
    if not 1 <= len(text) <= 300:
        raise ValueError("entry must be 1 to 300 characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-empty line")
    return text


def output_dir():
    """Return the grader output directory, MAKEFUN_OUTPUT_DIR first."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def check_scene(text):
    """Check the micro-scene anchors survive: the wall and the tickets."""
    for anchor in ("399 config lines", "human wall", "line 77", "tickets"):
        if anchor not in text:
            raise ValueError("entry lost its anchor: " + anchor)
    return text


def main():
    text = check_scene(validate_entry(ENTRY))
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
