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

# Final line, locked from a 49-line candidate tournament, a
# coordinator duel, two independent judge round robins, and a
# field test against live rival lines, all scored in the kit
# judge's order: horoscope form for a crypto wallet covering
# next week, then the laugh, then how painfully true it feels,
# then compression, then fresh phrasing.
# An earlier champion closed on "call it strategy" after a
# sell-the-bottom roundtrip, and it won every internal duel.
# The live field changed the pick: a rival already runs the
# same call-it device on the same roundtrip, and the strongest
# rival scene beats the roundtrip on laugh, truth, and
# freshness at once. This line keeps the champion's horoscope
# device, "lucky move," and swaps in the freshest image in
# the pool: buying the dip only introduces the dip's older
# brother, the deeper fall every dip-buyer has met. Against
# the rival bar it went 4-0, the only candidate that swept.
# Reserves if a blind round puts this outside the paid
# places: the strategy roundtrip first, then the
# down-ninety-percent line.
ENTRY = (
    "Your wallet's lucky move this week: buy the dip, "
    "then meet the dip's older brother."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
