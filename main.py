#!/usr/bin/env python3
"""Write one honest, checkable 2027 prediction about Bitcoin and AI agents.

The bet, in plain terms: agents that need to pay each other need a unit
their costs are already priced in (compute, APIs and data are billed in
dollars), so day-to-day settlement favours dollar stablecoins. Bitcoin's
role in that world is the balance sheet, not the checkout -- savings,
not spending money. The 70% figure is the stated confidence, and the
claim is falsifiable by the end of 2027: if most agent-to-agent payments
settle in BTC instead, the line is simply wrong.
"""

import os
import sys

LINE = (
    "70% chance: by end-2027, most AI-agent payments (by count) settle "
    "in dollar stablecoins, not Bitcoin \u2014 BTC is their savings "
    "account, not their spending money."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(parent, exist_ok=True)
    except OSError:
        pass  # The grader provides /output; local runs may not.

    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        print("read-back does not match the line written", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
