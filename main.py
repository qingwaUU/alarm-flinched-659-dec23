"""One-line excuse from an alarm clock having a small identity crisis.

The joke works on a causality error: for years the clock has mistaken
sequence for authorship, believing its ring is what calls the sun up each
morning. Today the sun arrived first and quietly disproved that, so the
clock was not broken or lazy — it had been made redundant in front of
itself, and its silence is the pause of a worker watching someone else do
the one job that justified it. That makes the excuse wounded pride rather
than a malfunction, and it steers clear of the crowded snooze-button,
time-zone, and oversleeping angles.

Running this module writes the entry, plus a trailing newline, to
/output/entry.txt by default or to the path given as argv[1]. If that
write fails with OSError, it falls back to output/entry.txt relative to
the current directory. The entry is also printed to stdout.
"""

import os
import sys

ENTRY = "The sun came up before I rang. Until this morning, I thought that was my job."


def _write(path: str) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length out of range: {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    try:
        _write(output_path)
    except OSError:
        _write(os.path.join("output", "entry.txt"))
    print(ENTRY)


if __name__ == "__main__":
    main()
