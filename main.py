#!/usr/bin/env python3
"""Write one excuse for being late because a cat sat on the shoes.

Candidate selection: I drafted about ten lines (see build-log.md) and threw
out the plain "couldn't move him, he's cute" premise, since that is the line
every entrant sends. The survivors all gave the cat control of the household
system instead: a partner who had already sent the boss a photo, a landlord
granting the cat seniority, a treaty that moving him would break. I picked
the version where the stakes are already in motion before the excuse is even
sent -- a sleeping baby who would wake, and a partner who has already ranked
the baby, the cat, and the boss's meeting -- because the consequence has
happened, a second person has already reacted, and the closing ranking lands
in three words. The warm shoes keep it a concrete, relatable cat-hostage
detail rather than a generic cat joke, and it still reads as a natural text
to a boss.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: cat asleep on my warm shoes; lifting him wakes the "
    "baby, and my partner ranked baby, cat, your meeting \u2014 in that order."
)


def validate(text):
    """Gate: UTF-8 text of 1 to 159 characters, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry is not a single line")
    if not 1 <= len(text) <= 159:
        raise ValueError("entry is outside 1..159 characters")
    text.encode("utf-8")
    return text


def main():
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
