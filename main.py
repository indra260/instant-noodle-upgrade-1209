#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade (v3).

Emits a single sentence naming one real-world upgrade for a packet
of instant noodles, written to /output/entry.txt. The output is
fixed, so every run produces identical bytes. Standard library only.
"""

import os

# The upgrade is a technique, not a shopping trip: butter already in
# the fridge, browned until nutty and amber, poured sizzling over
# the bowl. One ingredient, one move, and the toasted fat coats
# every strand -- the rich payoff without a specialty ingredient.
# Chosen by the twelve-candidate duel recorded in DUEL.md, where it
# scored 23.0/25 against the previous version's 19.5/25. The line
# is 168 characters, inside the gate with room to spare.
LINE = (
    "Brown 1 tablespoon of butter for 2 minutes until it smells "
    "nutty and turns amber, then pour it sizzling over the noodles "
    "so every strand glistens with toasted richness."
)


def write_entry() -> str:
    """Write LINE to the grader path, with a local fallback."""
    # Gate: UTF-8 text, 1 to 180 characters, one non-blank line.
    if not 1 <= len(LINE) <= 180:
        raise ValueError("line outside the 1-180 character gate")
    if not LINE.strip() or "\n" in LINE:
        raise ValueError("line must be one non-blank line")
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    write_entry()
