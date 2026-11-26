#!/usr/bin/env python3
"""Delete one word from the dictionary: kerfuffle.

The program writes exactly one word to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): "kerfuffle". No explanation, no
punctuation, no trailing newline -- one word, spelled correctly,
with nothing added around it.
"""

import os

WORD = "kerfuffle"


def validate(word: str) -> str:
    """The gate needs 1-77 chars of non-whitespace UTF-8 text, one word."""
    if not word or len(word) > 77 or word != word.strip() or " " in word:
        raise ValueError("entry must be a single word of 1-77 characters")
    return word


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validate(WORD))


if __name__ == "__main__":
    main()
