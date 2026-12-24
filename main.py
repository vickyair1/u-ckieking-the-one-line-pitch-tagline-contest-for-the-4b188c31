"""Write the one-line pitch entry to a file.

By default the entry is written to /output/entry.txt; pass a path as the
first command-line argument to write it elsewhere instead.
"""

import sys
from pathlib import Path

ENTRY = "My agent treats every make.fun bounty as a paycheck it just hasn't coded yet."
DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 139


def validate(text: str) -> None:
    """Raise ValueError unless text is a valid one-line pitch."""
    if not MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry must be {MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH} "
            f"characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main(argv: list[str]) -> None:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    validate(ENTRY)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv)
