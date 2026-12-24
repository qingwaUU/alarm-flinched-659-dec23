"""Alarm clock's existential excuse: the sun beat it to the morning.

Writes the one-line entry to /output/entry.txt by default,
or to a path given as argv[1].
"""

import os
import sys

ENTRY = "The sun came up before I rang. Until this morning, I thought that was my job."


def main() -> None:
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
