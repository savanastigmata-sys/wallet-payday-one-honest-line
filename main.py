#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes the single entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to ./output when the variable is unset).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "Your paycheck checked in Friday, checked out Saturday: rent $680, "
    "concert presale $74.99, 'free' delivery $31.40 \u2014 I'm the $3.91 "
    "tip it left on the dresser."
)


def output_dir():
    """Return the directory the grader expects entry.txt in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.join(os.getcwd(), "output")


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-200 chars, not only space."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def main():
    line = check_gate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    payload = line.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise IOError("entry.txt on disk does not match the entry line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
