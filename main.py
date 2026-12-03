"""Name the Final Boss — a make.fun entry.

Writes a single original final-boss name, and nothing else, to
/output/entry.txt: "The Quiet Unmaking" — a quiet thing that ends worlds.
"""

import os

ENTRY = "The Quiet Unmaking"  # three words, 18 characters
MAX_CHARS = 60

assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-60 characters"
assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
assert 1 <= len(ENTRY.split()) <= 3, "entry must be one to three words"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
