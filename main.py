#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting (make.fun entry).

Writes one English sentence of at most 20 words to /output/entry.txt:
the excuse an employee could actually say to their boss after completely
forgetting an important meeting. The line is a confession with a timing
twist -- the memory was perfect, it just premiered after the credits.
"""

import os
import sys

ENTRY = (
    "Sorry, I remembered the meeting perfectly—eleven minutes "
    "after it ended, like a post-credit scene."
)


def output_path() -> str:
    """Default to the harness path; allow a local override for testing."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_entry(text: str) -> None:
    """Hold the line to the gate: 1-150 characters, at most 20 words."""
    if not 1 <= len(text) <= 150:
        raise ValueError("entry must be 1-150 characters")
    if len(text.split()) > 20:
        raise ValueError("entry must be at most 20 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_entry(ENTRY)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
