#!/usr/bin/env python3
"""Best Excuse Wins -- one-line deadline excuse writer.

Writes a single sentence -- the funniest excuse for missing a deadline --
to entry.txt in the output directory handed to the program.
"""

import os
from pathlib import Path

EXCUSE = (
    "I merged the fix at 11:58, watched the deploy turn green, "
    "and then the deadline quietly moved itself to yesterday."
)


def output_dir() -> Path:
    """Resolve the output directory: env var first, /output otherwise."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check_line(line: str) -> None:
    """Refuse to write a line the gate would reject: not one sentence
    of 1-140 characters, or blank."""
    if not line.strip():
        raise ValueError("excuse is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse is {len(line)} characters, gate needs 1-140")


def main() -> None:
    check_line(EXCUSE)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
