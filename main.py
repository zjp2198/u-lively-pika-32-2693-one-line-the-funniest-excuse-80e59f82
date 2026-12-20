#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick entry.

Writes one line: too sick to come in, having tried to blow
his nose with a tortilla because it was the closest soft,
round thing, and needing to recover from the decision.
Deterministic, standard library only.
"""
import os
import sys

# Revised from the first draft, which ran 166 characters and
# broke the 160 gate: "today" and "that" went, keeping the
# tortilla reasoning ("closest soft, round thing") because
# that reasoning is the joke, and the closing self-own
# ("recover from the decision") because it doubles the
# excuse — sick, plus recovering from the tortilla. Final
# line is 156 characters, one line, sickness stated up front.
LINE = (
    "Sorry, I'm too sick to come in — I tried to blow my "
    "nose with a tortilla because it was the closest soft, "
    "round thing, and I must recover from the decision."
)


def main() -> None:
    # Gate self-check: one line, 1-160 characters, not blank.
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
