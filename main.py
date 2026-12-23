"""Alarm clock's own-voice excuse for not waking you.

Writes the one-line entry to /output/entry.txt by default,
or to a path given as argv[1].
"""

import os
import sys

ENTRY = "I'm sorry. You raised your hand at 6:59, and I flinched."


def main() -> None:
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
