#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one line to /output/entry.txt: the funniest single excuse for
arriving late, one sentence, under 140 characters.

The line is a fixed string. One concrete, checkable detail (floor 3,
25 minutes) anchors it, then the cause twists: the elevator did not
break — it stopped so a man in a wedding suit could rehearse his vows
to the mirror, twice. A flat, spoken-register excuse that a real person
could say at the office door, with the laugh landing in the last word.
"""

import os

LINE = (
    "I was on time until my elevator stopped on floor 3 for 25 minutes "
    "so a man in a wedding suit could rehearse his vows to the mirror, twice."
)


def main() -> None:
    # Self-check the gate before writing: one sentence, 1-140 chars.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert "\n" not in LINE, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the gate counts
    # characters, and a fixed string keeps every run byte-identical.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
