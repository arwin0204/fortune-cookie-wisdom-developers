#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer to
/output/entry.txt. Deterministic: no randomness, no time, no network.
"""

import os

ENTRY = (
    "The legacy code you fear was once someone's proudest Friday deploy "
    "\u2014 be gentle with it, and it will be gentle with you."
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> str:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 120, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
