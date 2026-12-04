"""The Router's Alibi.

One line, 125 characters, in the router's own voice: it did not
crash, it took a scheduled break -- the schedule was its own, the
break was yours, and the timing was, it admits, exquisite. The
joke is the router owning its sabotage with bureaucratic pride,
which is exactly the voice the brief asks for: a plausible excuse
that is really a confession.

Duel record (10 candidates; funniest and freshest in the router's
voice wins): R6 won. R1's microwave-vs-2.4-GHz joke is technically
true but the most common router joke in the field. R9's cat is
relatable but the complaint gag is familiar. R10's 99% download
("where hope lives") is good, R8's "fainted with dignity" is good,
R2's "30-second holiday from your meeting" is good -- all lose to
R6's triple beat (schedule mine, break yours, timing exquisite),
which is the sharpest line and the most in-character. R3's firmware
update is plausible but plain, R4's prettier neighbour is cute but
thin, R5's buffering-your-face is funny but meaner than the brief
wants, R7's "as I was saying" is relatable but the setup eats the
line.
"""

import os
import sys

ENTRY_TEXT = (
    "I didn't crash, I took a scheduled break. The schedule was "
    "mine, the break was yours, and the timing was, I admit, exquisite."
)

MAX_CHARS = 140


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single line")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
