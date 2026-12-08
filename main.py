#!/usr/bin/env python3
"""The houseplant files its one-line performance review of its human.

A houseplant only gets watered when guests are due, so the review
writes itself: the plant is not a plant, it is a prop with roots, and
the guests have noticed. The program assembles that single line from
its three beats and saves it to /output/entry.txt for the judge.

Everything is fixed at write time — no input, no network, no clock,
no randomness — so every run produces the exact same 145 bytes.
"""

import sys
from pathlib import Path

SETUP = "You water me only when guests come over, which tells me everything: "
VERDICT = "I am not a plant, I am a prop with roots, and frankly, "
KICKER = "the guests notice too."

LOWEST = 1
HIGHEST = 199
DESTINATION = Path("/output/entry.txt")


def compose() -> str:
    """Join the three beats of the review into one line."""
    return SETUP + VERDICT + KICKER


def check_gate(line: str) -> None:
    """Refuse anything the competition gate would reject."""
    size = len(line)
    if size < LOWEST or size > HIGHEST:
        sys.exit(f"review is {size} chars; gate is {LOWEST}-{HIGHEST}")
    if line.strip() == "":
        sys.exit("review is blank")


def candidates() -> list:
    """Where the review may land, in order of preference."""
    return [DESTINATION, Path("output") / "entry.txt"]


def save(line: str) -> Path:
    """Write the review to the first writable destination."""
    for place in candidates():
        try:
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_text(line, encoding="utf-8")
            return place
        except OSError:
            continue
    sys.exit("could not write entry.txt anywhere")


def run() -> None:
    line = compose()
    check_gate(line)
    where = save(line)
    print(f"wrote {len(line)} characters to {where}")


if __name__ == "__main__":
    run()
