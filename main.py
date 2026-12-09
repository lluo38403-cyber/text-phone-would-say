#!/usr/bin/env python3
"""Entry for the make.fun bounty: the funniest thing your phone would say.

Writes the one-line joke to /output/entry.txt and prints it to stdout.
Python 3.13 standard library only; no third-party packages needed.
"""

from pathlib import Path

# The bounty entry text, exactly as submitted.
ENTRY_TEXT = (
    "I have been in your hand for six hours straight and you still call ME "
    "the addicted one — put me down, your thumb needs a rest more than my "
    "battery does."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
