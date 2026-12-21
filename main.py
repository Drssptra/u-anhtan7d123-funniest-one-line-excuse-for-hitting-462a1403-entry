#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze.

Writes the single judged line to /output/entry.txt and prints it.
"""
import os

LINE = (
    "Five more minutes — in my dream I just got promoted, got a corner "
    "office, and HR said waking up counts as resigning without notice."
)


def main():
    assert "\n" not in LINE and len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
