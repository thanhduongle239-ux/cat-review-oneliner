#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You - one-liner entry for make.fun.

The line is a two-star review written by the cat about its human. It
rates the human's food service as slow, praises the warm laptop-bed,
and complains about the closed doors. The twist is that the cat
deducts stars yet still wakes the human at 3am anyway — the punishment
continues regardless of the rating, which is exactly how a cat sizing
up its person would behave: the review changes nothing, the zoomies
policy stays in force.

Writes the single line (under the 120 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "Food service is slow, the laptop bed is warm, but he keeps closing doors. Two stars. Still waking him at 3am."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the line fits the 120-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    # The bounty wants one line: no newline characters anywhere.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
