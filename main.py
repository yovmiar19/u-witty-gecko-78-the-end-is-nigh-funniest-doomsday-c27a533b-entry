#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends and a short
funny reason. The line is fixed and deterministic; the program exists only
to place it where the scorer expects it.

Chosen line (136 characters, single line, UTF-8):
    April 15, 2031: the IRS finally audits the Big Bang, and the
    universe can't produce a single receipt for 13.8 billion years of
    expenses.
"""

import os

ENTRY = (
    "April 15, 2031: the IRS finally audits the Big Bang, and the "
    "universe can't produce a single receipt for 13.8 billion years "
    "of expenses."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text) == 136, "entry length drifted"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read back and verify what the scorer will see: one UTF-8 line,
    # 1-200 characters, not only whitespace.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as fh:
        written = fh.read()
    assert written == text + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written.strip()) <= 200, "entry out of gate bounds"
    print(written.strip())


if __name__ == "__main__":
    main()
