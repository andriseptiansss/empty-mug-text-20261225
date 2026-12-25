#!/usr/bin/env python3
"""Writes one short text from an empty desk mug at 3 PM to /output/entry.txt."""
import os

TEXT = (
    "3:04pm. still empty. you've walked past me 6 times to get water. "
    "i have a handle for a reason, pick me up and fill me before i start "
    "texting the kettle"
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
