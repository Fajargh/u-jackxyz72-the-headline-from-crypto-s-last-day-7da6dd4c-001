#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt."""

import os

HEADLINE = "Crypto Dies at 17: Last Exchange Closes, Final HODLer Sells Lambo for Bus Fare"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
