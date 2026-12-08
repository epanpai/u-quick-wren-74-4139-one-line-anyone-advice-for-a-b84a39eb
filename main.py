#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line, Anyone: Advice for a Fresh Start".

Writes one sentence of advice for someone starting over to
/output/entry.txt. The gate allows 1-120 characters of UTF-8 text.
The judge brief asks for advice a person could act on that day,
warmth, a specific insight about beginning again, freshness (no
journeys, chapters or silver linings), and a concise, rhythmic,
memorable sentence.

Final line (111 characters):
  "You don't need a new life today: eat something warm, send one
   honest text, and let that be proof you can begin."

It lowers the stakes first (no new life required today, which is
the part that overwhelms), then gives two tiny same-day actions --
feed yourself, reach one person honestly -- and closes by
reframing them as proof that beginning is possible, so the day
ends with evidence instead of a verdict. Plain words, one
sentence, no worn phrases. Deterministic, stdlib only, no
network, no secrets, no randomness.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "You don't need a new life today: eat something warm, send one "
    "honest text, and let that be proof you can begin."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry length {len(text)} outside the 1-120 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith(".") or text.count(".") != 1:
        raise SystemExit("entry must be one sentence ending in a full stop")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
