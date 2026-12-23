#!/usr/bin/env python3
"""Write one-line entry for AI Stocks or Bitcoin contest."""
import os

ENTRY = (
    "Bitcoin beats AI stocks this year: AI must earn its valuation "
    "every quarter, while scarce Bitcoin just needs governments "
    "to keep printing money."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
