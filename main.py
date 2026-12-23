#!/usr/bin/env python3
# An elevator blames a fused limit switch on Floor 7 and deadpanly tells riders to take the stairs.
"""Write a one-line elevator excuse to /output/entry.txt."""

import os


def main():
    line = "Limit switch on Floor 7 fused shut — I've parked us between levels until maintenance resets me; take the stairs, and no I don't care."
    text = line + "\n" if line else ""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
