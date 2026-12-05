#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — entry program.

Writes a single line (1-140 chars) naming the better store of value
a year out, with the reason, to /output/entry.txt.
"""
import os

ENTRY = "Bitcoin: fixed 21M supply meets ETF demand absorbing issuance, while gold mine output keeps growing — a crash could still halve it first."
# The entry is a single fixed string: no input, no randomness, no clock,
# so every run writes exactly the same bytes to /output/entry.txt.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
