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

ENTRY = (
    "This week your wallet learns the difference "
    "between a dip and a lifestyle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
