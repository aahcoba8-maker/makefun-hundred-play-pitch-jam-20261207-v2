#!/usr/bin/env python3
"""RETURN TO SENDER — entry for The Hundred-Play Pitch Jam.

Writes exactly one four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python 3.13, standard library only.
"""

import os
import sys

PITCH = (
    "RETURN TO SENDER\n"
    "You are the courier for one parcel that remembers every delivery, "
    "and it keeps rewriting its own rules.\n"
    "In the first thirty seconds you read the new rule taped to the lid, "
    "grab the parcel, and sprint to the first of forty doors that "
    "reshuffled overnight, before the timer runs out.\n"
    "Every run reshuffles the forty doors and deals you 1 of 12 new rules, "
    "and each delivery leaves a scar on the parcel from your last run, "
    "so run 100 still has a route you have never run."
)

MAX_CHARS = 800
MAX_WORDS = 120


def validate(pitch):
    """Check the sealed gate and the pitch format. Returns a list of problems."""
    problems = []
    if not pitch or not pitch.strip():
        problems.append("pitch is empty or only whitespace")
    if not 1 <= len(pitch) <= MAX_CHARS:
        problems.append(
            "pitch is %d characters, must be 1-%d" % (len(pitch), MAX_CHARS)
        )
    lines = pitch.split("\n")
    if len(lines) != 4:
        problems.append("pitch has %d lines, must be exactly 4" % len(lines))
    if any(not line.strip() for line in lines):
        problems.append("pitch has a blank line")
    words = pitch.split()
    if len(words) > MAX_WORDS:
        problems.append("pitch is %d words, must be at most %d" % (len(words), MAX_WORDS))
    return problems


def main():
    problems = validate(PITCH)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
