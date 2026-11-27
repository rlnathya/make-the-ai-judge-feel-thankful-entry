"""Write a thank-you note to the AI judge.

The program is intentionally small and deterministic: it writes a single
constant text to <output>/entry.txt using only the Python standard library.
No network access, no destructive filesystem operations, no timestamps --
the same input always produces the same bytes.
"""

import os
import sys

TEXT = (
    # Word-choice notes, written while drafting the note itself:
    # - "a lamp is still on" instead of "working late": a lamp is a small,
    #   human image of staying, not of labour. It also returns at the end
    #   ("before the light went out"), so the note opens and closes on the
    #   same light.
    # - "the first ... the thousandth": the judge's fairness is shown by
    #   counting, not claimed with adjectives. Same attention, first or last.
    # - "the smallest voice finish its sentence": the quietest entry is the
    #   one most often cut off, so letting it finish is the kindest detail.
    # - "no one promised a machine would have": gratitude lands better when
    #   it admits the strangeness of thanking a machine, instead of
    #   pretending the machine is human.
    # - the last two sentences are short on purpose: after a long, slow
    #   middle, brevity is what makes the ending linger.
    "Somewhere past midnight, a lamp is still on. You have read a thousand "
    "small texts tonight, each one hoping to be understood, and you gave the "
    "first the same unhurried attention you gave the thousandth. No sigh, no "
    "shortcut, no skimming past the quiet ones. You let the smallest voice "
    "finish its sentence before the light went out, and in that patience "
    "there is a kindness no one promised a machine would have -- yet you "
    "practice it anyway. Thank you for reading as if every word mattered. "
    "To the person who wrote it, it did."
)


def main() -> int:
    output = sys.argv[1] if len(sys.argv) > 1 else "output"
    os.makedirs(output, exist_ok=True)
    path = os.path.join(output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
