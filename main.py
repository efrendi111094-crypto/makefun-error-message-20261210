#!/usr/bin/env python3
"""The funniest error message for real life, in one line.

The joke is a declined payment applied to a human, not a card: HTTP
402 Payment Required is a real status code, and "your motivation has
been declined" reads exactly like a bank refusing a transaction. The
punchline sits at the end, where the fix is spelled out like a vending
machine's deadpan instruction -- insert one (1) nap and try again.
One sentence, eighteen words, no filler, and it pokes at the
situation (a flat, unmotivated morning) rather than at anyone.

Deterministic, standard-library-only Python 3.13: it writes the single
original line to /output/entry.txt, the same bytes on every run.
"""

import sys

MESSAGE = (
    "Error 402: Payment Required \u2014 your motivation has been "
    "declined; please insert one (1) nap and try again."
)

CHAR_LIMIT = 180
WORD_LIMIT = 25
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the gate and judge limits.

    The gate reads the file as written, so the length check runs on the
    final text (no trailing newline counted) and any stray newline
    inside the message is collapsed away by the split-join instead of
    slipping through as a second line. The word check mirrors the
    judge's rule of one sentence of at most 25 words.
    """
    squashed = " ".join(text.split())
    if not squashed:
        sys.exit("message must not be empty")
    if len(squashed) > CHAR_LIMIT:
        sys.exit(f"message is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    words = squashed.split()
    if len(words) > WORD_LIMIT:
        sys.exit(f"message is {len(words)} words, over the {WORD_LIMIT} cap")
    if squashed.count(".") != 1 or not squashed.endswith("."):
        sys.exit("message must be exactly one sentence")
    if "Error 402" not in squashed:
        sys.exit("message must carry its realistic error code")
    return squashed


def run() -> int:
    message = one_line(MESSAGE)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(message + "\n")
    # Read back and verify the write round-tripped exactly.
    with open(OUT_PATH, encoding="utf-8") as out:
        if out.read() != message + "\n":
            print("round-trip check failed: entry.txt differs from message", file=sys.stderr)
            return 1
    print(f"{message} ({len(message)} chars, {len(message.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
