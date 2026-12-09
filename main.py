#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line -- the review the cat would write about its
human's life choices, in the cat's own voice -- to /output/entry.txt.

The line is a fixed, hand-written string: no randomness, no network,
no input files, so every run produces byte-identical output.
Standard library only.
"""

import os
from pathlib import Path

# The entry: one line, at most 199 characters (gate: 1-199).
ENTRY = (
    "Two stars. My human works 60-hour weeks to buy my salmon, "
    "then calls ME spoiled -- the only sound financial decision "
    "he's ever made."
)


def output_path() -> Path:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
    except OSError:
        return Path("output") / "entry.txt"
    return root / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)} (gate: 1-199)")


if __name__ == "__main__":
    main()
