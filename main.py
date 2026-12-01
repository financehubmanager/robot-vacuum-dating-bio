"""The Funniest Robot Vacuum Dating Bio — make.fun bounty entry (program/v1).

Writes one line of text, the funniest dating-app bio a robot vacuum
cleaner would post about itself, to /output/entry.txt.

The text is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.
"""

import os

TEXT = (
    "After 2,847 hours chasing crumbs, the cat filed a restraining order "
    "\u2014 but I come home to my dock. Swipe right \u2014 I never ghost, "
    "I just run out of battery."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
