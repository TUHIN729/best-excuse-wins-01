#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny, specific excuse for missing a deadline.

The excuse is a single sentence, well inside the 1-140 character gate:
a laptop update wipes the finished work, and the blank document that
comes back is far too sure of itself.
"""

import os

EXCUSE = (
    "I missed it because my laptop updated at midnight and reopened "
    "a blank document with the confidence of a man who has never been wrong."
)


def main() -> None:
    # Self-check the sealed gate before writing: UTF-8, 1-140 chars,
    # one sentence, not only whitespace.
    assert 1 <= len(EXCUSE) <= 140, "excuse outside the 1-140 char gate"
    assert EXCUSE.strip() and EXCUSE.count(".") == 1 and EXCUSE.endswith(".")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Only ever touch the file, never the /output directory itself.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
