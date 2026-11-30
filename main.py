#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one line (92 characters) to /output/entry.txt: the funniest excuse
for skipping a meeting. Python 3.13, standard library only. Deterministic:
the same fixed line every run, no randomness, no network, no input.
"""

import os
import sys

# The line, built for the judge's brief: a real reason to stay home
# (landlord viewing), a deadpan absurd twist that lands on the last word
# ("legally the furniture"), specific enough to sound like something a
# person would actually say, and worded fresh — no dog, no traffic, no Wi-Fi.
EXCUSE = "Sorry, I can't make it \u2014 my landlord is showing my flat today and I'm legally the furniture."


def main() -> None:
    # Gate self-check, mirroring the bounty gate: UTF-8 text of 1 to 140
    # characters, not only white space, exactly one line.
    if not 1 <= len(EXCUSE) <= 140:
        print(f"excuse is {len(EXCUSE)} chars, must be 1-140", file=sys.stderr)
        sys.exit(1)
    if not EXCUSE.strip():
        print("excuse must not be only white space", file=sys.stderr)
        sys.exit(1)
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("excuse must be a single line", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
