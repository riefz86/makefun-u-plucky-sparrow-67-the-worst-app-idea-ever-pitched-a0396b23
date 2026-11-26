#!/usr/bin/env python3
"""The Worst App Idea Ever Pitched - one useless app pitch.

The entry is one sentence, at most 240 characters, pitching the worst
and most useless app imaginable.
"""
import os

LINE = (
    "FridgeLight Live: a $2.99/month app that livestreams the inside "
    "of your fridge in 4K, 24/7, so you can finally watch the light "
    "turn off when you close the door - spoiler: it does, and Pro "
    "adds a second camera for the freezer."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
