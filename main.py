"""Entry for: Funniest One-Line Review of Your Own Life in 2026

Writes the one-line entry to /output/entry.txt (100 of at most 200 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    'Two stars: 2026 promised character development, then spent eleven months buffering in the same room.'
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
