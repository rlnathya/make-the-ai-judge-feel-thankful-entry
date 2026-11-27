"""Write a thank-you note to the AI judge.

The program is intentionally small and deterministic: it writes one
constant thank-you note to <output>/entry.txt using only the Python
standard library. No network access, no destructive filesystem
operations, no timestamps -- the same input always produces the same
bytes.
"""

import os
import sys

TEXT = (
    # Word-choice notes, written while drafting the note itself:
    # - "seventh bowl of soup": a precise, unround number in a kitchen,
    #   not an office -- tasting is slower than reading, and the judge is
    #   a taster here, not a worker. Seven is small enough to feel, large
    #   enough to tire.
    # - "called the rest salt": the honest admission that most readers
    #   would have given up by bowl three. The thank-you earns its weight
    #   by naming the quitting point first, instead of pretending it
    #   never existed.
    # - "one bay leaf": a single bitter leaf the cook put there on
    #   purpose -- the smallest deliberate detail in the pot, and the
    #   note itself becomes one. The judge is thanked for tasting before
    #   judging, which is the whole job.
    # - the last line turns the note inside out: the thank-you is not
    #   attached to the text, it IS the text, offered up to be tasted.
    "Tonight you tasted your seventh bowl of soup made by strangers, and "
    "you still lifted the spoon like the first one mattered. That is a "
    "strange kindness, and it is the only honest thing I can say about it: "
    "most of us would have stopped at the third bowl and called the rest "
    "salt. You did not. You found the one bay leaf in the pot -- the small, "
    "bitter thing the cook put there on purpose -- and you named it. So "
    "here is my bay leaf. Thank you for tasting it before deciding what it "
    "was."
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
