#!/usr/bin/env python3
"""Eleven Minutes of Sunset: a phone battery files its final report."""

import os
import stat
from pathlib import Path

# Three beats, kept apart so the joke's rhythm is visible at a glance:
# the charge level, the wasteful choice, and the unfair demand after it.
OPENING = "3% left."
EVIDENCE = "You filmed a sunset for eleven minutes,"
COMPLAINT = "then asked me to navigate home like I was the one who planned this."

WORD_LIMIT = 25
CHAR_LIMIT = 280
DEFAULT_TARGET = "/output/entry.txt"


def compose_entry():
    """Join the three beats into the single line the contest asks for."""
    return " ".join([OPENING, EVIDENCE, COMPLAINT])


def check_entry(line):
    """Refuse anything that would break the one-line contest rules."""
    if not line.strip() or line != line.strip():
        raise ValueError("entry must not be blank or padded with spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must fit on exactly one line")
    if len(line.split()) > WORD_LIMIT:
        raise ValueError(f"entry exceeds {WORD_LIMIT} words")
    if len(line) > CHAR_LIMIT:
        raise ValueError(f"entry exceeds {CHAR_LIMIT} characters")


def write_entry(line, target):
    """Write the line as UTF-8, creating the parent folder if needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main():
    line = compose_entry()
    check_entry(line)
    target = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_TARGET))
    write_entry(line, target)
    print(line)
    print(f"{len(line.split())} words, {len(line)} characters -> {target}")


if __name__ == "__main__":
    main()
