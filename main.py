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


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 120, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
