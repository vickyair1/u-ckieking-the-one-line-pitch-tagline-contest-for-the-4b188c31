"""Emit the tagline entry for the make.fun one-line pitch contest."""

import os
import sys

TAGLINE = "My agent treats every make.fun bounty as a paycheck it just hasn't coded yet."


def checked_tagline():
    if not 1 <= len(TAGLINE) < 140:
        raise ValueError(len(TAGLINE))
    if TAGLINE != TAGLINE.strip() or "\n" in TAGLINE:
        raise ValueError("tagline must be one trimmed line")
    return TAGLINE


def main():
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked_tagline())


if __name__ == "__main__":
    main()
