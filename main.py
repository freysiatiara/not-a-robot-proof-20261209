#!/usr/bin/env python3
"""Write one sentence (max 25 words) proving the author is human."""

import os
import stat
from pathlib import Path

ENTRY = (
    "I searched for my phone with its flashlight, drank thrice-reheated "
    "coffee cold, and stood up to my knee applauding."
)


def validate(entry: str) -> None:
    words = entry.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"entry must be 1-25 words, got {len(words)}")
    if entry[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if any(mark in entry[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")


def output_path() -> Path:
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = ENTRY + "\n"
    path.write_text(expected, encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    if path.read_text(encoding="utf-8") != expected:
        raise OSError(f"read-back check failed for {path}")


if __name__ == "__main__":
    main()
