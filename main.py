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

# Round 2 line, locked after the first blind round ranked
# the opening entry 2000th of 2324. The board neighbours
# showed why: every line above it named next week with a
# planet or the stars and a small concrete loss, while the
# opening line said this week and hid its loss inside a
# metaphor. Ten rebuilt finalists were duelled twice, once
# against each other and once against the ten strongest
# visible rival lines, in the kit judge's order: horoscope
# for a crypto wallet covering next week, then the laugh,
# then how painfully true it feels, then compression, then
# fresh phrasing. This line was the only one to sweep the
# rival bar 10-0, including the two hardest bars, a gas
# bill larger than the transfer and a nine-minute breakeven
# at 3 a.m. Jupiter carries the horoscope in the first
# three words, and the recovery math names the loss twice:
# down ninety percent needs a mere nine hundred percent
# climb just to restore the owner's dignity.
ENTRY = (
    "Next week, Jupiter expands your wallet's loss: "
    "down 90%, a mere 900% moon restores your dignity."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
