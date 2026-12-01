#!/usr/bin/env python3
"""Writes the one-line 1-star review of Planet Earth to /output/entry.txt."""
import os

ENTRY = "Earth has too much water and it tastes bad. One star."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
