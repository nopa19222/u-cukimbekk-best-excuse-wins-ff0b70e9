#!/usr/bin/env python3
"""Best Excuse Wins: write one killer excuse line to /output/entry.txt.

The line is a single sentence, specific and sayable out loud, with a
sharp turn at the end: the reason for missing the deadline is the time
spent writing the apology for missing it.
"""

import os

EXCUSE = (
    "I missed it because I spent the whole morning writing "
    "a perfect apology for missing it."
)


def main():
    # Gate check, mirroring the scorer: 1-140 chars, not only whitespace,
    # and a single sentence (exactly one terminal full stop).
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars, gate is 1-140"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
