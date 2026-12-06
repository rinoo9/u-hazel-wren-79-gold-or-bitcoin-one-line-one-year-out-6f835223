#!/usr/bin/env python3
"""Gold or Bitcoin, One Line, One Year Out — round 3 entry.

Writes one line to /output/entry.txt. Stdlib only, no input, no network.
The angle is new (not a tweak of r2): gold needs no password at all,
while Bitcoin depends on twelve seed words scribbled on a napkin.
"""
import os

ENTRY = (
    "Gold has no password. Bitcoin has twelve words you scribbled on a "
    "napkin in 2021 — and you lost the napkin. One year out, the metal "
    "that just sits there wins."
)

# Read-back verification: single line, 158 chars, no trailing newline.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200, len(ENTRY)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
