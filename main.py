#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — entry for @berkahmuse.

Writes one home recipe line (beef rendang, one doable trick) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (local runs). Deterministic: same bytes every run.
"""

import os
import sys

# Final line after duelling the draft against the chicken-soup and
# nasi-goreng lines already entered by the sibling accounts (see
# NOTES.md): the draft's trick had a time but no amount or observable
# cue, so it lost on specificity. The revision measures the toasted
# coconut (3 spoons, stirred in at the end) and gives the cook a cue
# anyone can see — thick enough that the spoon stands — while keeping
# the mahogany/glossy/melting sensory stack and the guarding-the-pot
# joke that grows out of the dish.
LINE = (
    "Mom's beef rendang, mahogany-dark, coconut oil glistening, beef "
    "melting into chilli-caramel: stir in 3 spoons toasted coconut "
    "at the end, till the spoon stands\u2014Dad guards the pot "
    "'for guests'."
)


def output_path() -> str:
    """Prefer the harness mount; fall back to a local output folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"entry length {len(LINE)} outside 1..200", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
