#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem,
complete with a realistic error code, to /output/entry.txt.
"""

import os

ENTRY = "ERR_KEYS_404: Keys not found; last seen in the pocket of the jacket you are currently wearing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
