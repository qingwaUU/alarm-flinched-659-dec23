"""One-line excuse from an alarm clock taking an insult literally.

The joke runs on petty compliance. Last night the owner dismissed the
clock's glowing numbers as mere decoration, so this morning the clock
honored the job description exactly: the digits kept changing, beautifully
and silently, while the one useful thing it owns — its voice — stayed
off. The excuse is therefore not a malfunction or an oversleep; it is a
worker doing precisely the lesser job it was told it had, and the
escalating timestamps let the reader watch the minutes slip past in real
time before the final two words deliver the verdict.

That angle avoids the crowded lanes in this field: no snooze button
quitting, no sick day, no courtroom plea, no firing and rehiring. The
scene is concrete (last night's insult, the 7:00 display), the voice is
the clock's own, and the twist reframes silence as obedience — the
pettiest possible reading of "decorative," performed flawlessly.

Running this module writes the entry, plus a trailing newline, to
/output/entry.txt by default or to the path given as argv[1]. If that
write fails with OSError, it falls back to output/entry.txt relative to
the current directory. The entry is also printed to stdout.
"""

import os
import sys

ENTRY = (
    "You called my numbers decorative last night, so at 7:00 I committed "
    "to the role: 7:01... 7:02... 7:03... pure decoration."
)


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
