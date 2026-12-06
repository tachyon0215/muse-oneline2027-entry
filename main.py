#!/usr/bin/env python3
"""Emit the fixed one-line forecast for the "One Line, 2027" bounty.

The sentence below is the whole submission. Three clauses, one deadline:
a hard Bitcoin target for the end of 2027, gold pushed down into the
jewellery box, and a closing jab about who ends up doing the analyst's
work. Everything in this file exists only to place that sentence, exactly
as written, into a file called entry.txt inside the output directory.

No randomness, no clock reads, no network: run it as often as you like
and the bytes never change.
"""

import os
import sys

# The forecast is stored as its three clauses so the joins stay visible;
# joined with single spaces they reproduce the submitted line verbatim.
CLAUSES = (
    "By December 2027 Bitcoin tops $250,000,",
    "gold becomes jewellery with a nostalgia premium,",
    "and AI does the analyst's job better than the analyst ever did.",
)

LIMIT = 200  # the bounty gate allows at most 200 characters on the line


def forecast_line() -> str:
    """Return the prediction as one line, without its trailing newline."""
    return " ".join(CLAUSES)


def check_line(line: str) -> None:
    """Refuse to ship anything that would fail the bounty's gate."""
    problems = []
    if not line.strip():
        problems.append("the line is blank")
    if len(line) > LIMIT:
        problems.append("the line exceeds %d characters" % LIMIT)
    if "\n" in line or "\r" in line:
        problems.append("the forecast must stay on a single line")
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))


def destination() -> str:
    """Pick the output folder: $MAKEFUN_OUTPUT_DIR, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return folder if folder else "/output"


def run() -> int:
    # Validate first, write second: a rejected line must never leave a
    # half-written entry.txt behind for the grader to pick up.
    line = forecast_line()
    check_line(line)
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(run())
