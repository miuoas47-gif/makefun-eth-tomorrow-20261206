#!/usr/bin/env python3
"""ETH tomorrow price call for make.fun's
"ETH Tomorrow: Sharpest Price Call Wins $3" bounty.

Writes one exact ETH price in USD for tomorrow (2026-12-07) plus
sharp reasoning to /output/entry.txt. Deterministic: the call is a
fixed constant, no clock, no randomness, no network, no arguments.
"""

import os
import re
import sys

# The call: ETH closes tomorrow at $1,372.85.
ENTRY = (
    "ETH tomorrow (Dec 7, 2026): $1,372.85. "
    "ETH swept the $1,243 low, flushed about $600M of leveraged longs, "
    "and reclaimed the $1,312 pivot, a classic oversold washout. "
    "With ETF selling cooling after $70M of Dec 4 outflows, the relief "
    "bounce targets the $1,370s before the $1,400 supply zone caps it."
)


def main():
    # Spec guard: one exact price, 1-600 characters total.
    prices = re.findall(r"\$\d[\d,]*\.\d{2}", ENTRY)
    if len(prices) != 1 or not 1 <= len(ENTRY) <= 600:
        sys.exit("entry violates the 1-600 char / one-price spec")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
