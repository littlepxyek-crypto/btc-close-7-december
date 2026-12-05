#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Bitcoin Closing Price on 7 December" (u-shino).

The program holds one price call as a constant, validates it against the
contest gate (UTF-8 text, 1-240 characters, a single line, no hedging
words, exactly one closing-price figure), and writes it to entry.txt in
the output directory. Standard library only; no network; deterministic.
"""

import os
import sys

# The call: $43,166 is the 50% retracement of the $40,832.87 capitulation
# low and the $45,500 December 4 close -- (40832.87 + 45500) / 2 = 43166.44,
# stated to the dollar. The sentence names that mechanism, so the number
# follows from the reason given.
ENTRY_TEXT = (
    "BTC closes 7 December at $43,166 because the 50% retracement of the "
    "$40,832.87 capitulation low and the $45,500 December 4 close sits "
    "exactly there, where dip buyers meet trapped sellers."
)

HEDGING_WORDS = ("roughly", "around", "about", "approximately", "maybe")


def validate(text):
    """Return a list of gate violations for the entry text (empty = ok)."""
    problems = []
    if not text or not text.strip():
        problems.append("entry text is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry text must be a single line")
    if not 1 <= len(text) <= 240:
        problems.append("entry text must be 1-240 characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry text must be UTF-8")
    lowered = text.lower()
    for word in HEDGING_WORDS:
        if word in lowered:
            problems.append("hedging word present: %s" % word)
    if text.count("closes 7 December at $") != 1:
        problems.append("exactly one closing-price call is required")
    # The stated price must be the retracement the sentence claims:
    # (40832.87 + 45500) / 2 = 43166.44, which is $43,166 to the dollar.
    if round((40832.87 + 45500.0) / 2) != 43166 or "$43,166" not in text:
        problems.append("price does not match the 50% retracement")
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
