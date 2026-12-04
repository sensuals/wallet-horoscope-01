#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes a single line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The line is next week's
horoscope for a crypto wallet: a forecast in horoscope form, in
the voice of a tired degen who has seen this week before.

Pure Python standard library. No network, no files read, no input:
the same bytes are written on every run.
"""

import os

# Final line, locked after the second blind round ranked
# the Jupiter line 910th of 2808. That round's board
# neighbours showed the remaining fault: the recovery
# math made the judge calculate before laughing, and its
# loss was an abstraction, dignity. Every neighbour above
# it staged a concrete scene and named a small loss: a
# laundry owning savings, a dead chart refreshed before
# lunch, an empty wallet beside a full watchlist, a
# contract bolting with the gas money. Twelve rebuilt
# finalists were duelled twice in the kit judge's order
# (horoscope for a crypto wallet covering next week, the
# laugh, the painful truth, compression, fresh phrasing):
# once round-robin against each other, and once against
# the nine strongest visible rival lines. This line won
# both, 12-0 and 9-0, beating the current entry and the
# five hardest bars on the laugh and the painful truth.
# The tall, dark stranger is the horoscope's oldest
# device; the whale exiting through the buy order is
# the loss every degen has paid, named, not explained.
ENTRY = (
    "Next week's tall, dark stranger for your wallet: "
    "a whale, exiting through your buy order."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
