#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Running this script writes the entry sentence to entry.txt.
"""

from pathlib import Path

ENTRY = """You don't need it for your hair, sir — you need it so every man with hair knows you chose this."""


def main() -> None:
    path = Path(__file__).resolve().parent / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
