#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze.

Writes the single judged line to /output/entry.txt and prints it.
"""
import os

LINE = (
    "Please, five more minutes — my dream just promoted me, and if I "
    "wake up now I go back to being your unpaid employee."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
