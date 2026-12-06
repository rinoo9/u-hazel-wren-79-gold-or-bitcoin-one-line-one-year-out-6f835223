"""Gold or Bitcoin — one line, one year out.

Writes the verdict to /output/entry.txt. Pure standard library.
Deterministic: the same bytes on every run.
"""

import os


def verdict_line():
    """Return the one-line verdict: gold wins one year out."""
    return (
        "Gold outlived every empire; Bitcoin panics 13% on a rumor. "
        "One year out, the metal that survived Rome beats a coin that fears a tweet."
    )


def main():
    line = verdict_line()
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 140:
        raise SystemExit("entry must be at most 140 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != line:
        raise SystemExit("read-back mismatch: entry.txt does not match the verdict")
    print("verified %d characters in %s" % (len(back), target))
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
