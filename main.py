#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes one mouth-watering sentence naming a single real-world upgrade
that turns an instant noodle packet into a restaurant-grade bowl, to
/output/entry.txt. Deterministic: the same line every run, stdlib only.
"""

import os

LINE = (
    "Whisk 1 egg yolk with 1 tablespoon Kewpie mayo in the bowl, temper "
    "with 1/2 cup hot noodle water, then add the noodles for a silky, "
    "golden broth that coats every strand."
)

# Why this line: one upgrade only -- an egg-yolk emulsion tempered with
# the noodle water, the real trick behind rich, tonkotsu-style instant
# ramen. Exact amounts (1 yolk, 1 tablespoon, 1/2 cup) make it doable
# tonight, and the sentence ends on the sensory payoff: a silky, golden
# broth coating every strand. No list of toppings, no second upgrade.
# Winner of the 10-candidate duel recorded in DUEL.md.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
    # one sentence, not only white space.
    assert 1 <= len(LINE) <= 180, "line outside the 1-180 character gate"
    assert LINE.strip() and "\n" not in LINE, "line must be one non-blank line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
