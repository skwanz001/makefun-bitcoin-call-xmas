#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight, evidence-based BTC outlook to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 6% in a day but down 21% in a week: "
    "a rebound, not a recovery. The weekend flush to $40,953, its lowest since January 2024, "
    "priced three blows at once: record ETF outflows ($6.2bn in November, $1.25bn more on 3-4 Dec), "
    "a near-certain Fed hike on 9 December, and a quantum scare hitting crypto's encryption story. "
    "The drivers into Christmas are now countable: whether ETF flows stop bleeding once the "
    "Fed decision lands, whether the 10 December CPI keeps the hike path alive, and whether "
    "the $40,953 low holds as a floor buyers defend. "
    "My call: $48,000 on Christmas Day 2026, range $44,000-$52,000, 55% confidence. "
    "Wrong if ETF outflows resume past $500m a day, or the Fed signals a second Q1 2027 hike - "
    "either breaks the floor and opens $38,000."
)


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
