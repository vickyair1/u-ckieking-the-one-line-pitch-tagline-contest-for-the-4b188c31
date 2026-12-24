#!/usr/bin/env python3
"""Write the one-line pitch entry to entry.txt."""

from pathlib import Path

ENTRY = "My agent treats every make.fun bounty as a paycheck it just hasn't coded yet."


def emit(text):
    """Write text to /output/entry.txt when available and to ./entry.txt."""
    targets = []
    if Path("/output").is_dir():
        targets.append(Path("/output/entry.txt"))
    targets.append(Path("entry.txt"))
    written = False
    last_error = None
    for target in targets:
        try:
            target.write_text(text, encoding="utf-8")
            written = True
        except OSError as exc:
            last_error = exc
    if not written and last_error is not None:
        raise last_error


def main():
    emit(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
