#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You."""

import os

LINE = (
    "You open me at 2 a.m. in your socks, stare like I owe you rent, then "
    "eat shredded cheese by the handful over the sink and whisper, "
    "'just checking.' "
    "I've guarded your expired ranch since March; I'm not a fridge "
    "anymore, I'm evidence storage."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) + 1 <= 280, len(LINE) + 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
