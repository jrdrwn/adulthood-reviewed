#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes the entry to /output/entry.txt (or $ENTRY_OUT when set).
"""
import os
import sys
from pathlib import Path

ENTRY = "One star: no manual, no refund, and the free trial childhood ended without warning \u2014 now I pay rent to be tired."


def verify() -> int:
    text = ENTRY
    words = text.split()
    if not (1 <= len(text) <= 160):
        print(f"verify fail: {len(text)} chars, gate 1-160")
        return 1
    if len(words) > 25:
        print(f"verify fail: {len(words)} words, gate <=25")
        return 1
    if "\n" in text or "\r" in text:
        print("verify fail: entry must be a single line")
        return 1
    print(f"verify ok: {len(text)} chars, {len(words)} words, UTF-8, within gate 1-160")
    return 0


def main() -> int:
    if "--verify" in sys.argv:
        return verify()
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
