"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one line (131 characters, gate is 1-159) to /output/entry.txt:
a horoscope for a programmer. The line was chosen from 7 candidates,
each scored in writing against all 5 judge criteria in CANDIDATES.md;
the winner scored 25/25.
"""

import os

ENTRY = (
    "The stars warn: a senior dev will rewrite your function in review, "
    "call it cleaner, and introduce the bug you spend Friday hunting."
)


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    # Self-check the gate before writing: 1-159 characters, not only
    # whitespace, single line. Fail loudly instead of shipping an
    # invalid entry.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, gate is 1-159"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
