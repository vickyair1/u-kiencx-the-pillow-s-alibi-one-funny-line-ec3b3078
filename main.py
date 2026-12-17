#!/usr/bin/env python3
"""Write the pillow's alibi to entry.txt.

The pillow is not sorry. It had a paying customer scheduled
under its owner's head, the customer ran late, and a pillow
does not move a head in the middle of a transaction.
"""

import os

ENTRY = (
    "I held your head still for a Tooth Fairy pickup. "
    "She pays cash, she was late. "
    "Take it up with her."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Readable by whichever user the grader runs as.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
