#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. Pure Python standard library only; no network, no
third-party packages, deterministic output.
"""

import os

JOKE = "The office plant has outlived three managers, so HR asked it to mentor the new hires."

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Mirror the competition gate: 1-199 chars, one sentence, no newline."""
    if not 1 <= len(text) <= 199:
        raise ValueError("joke must be 1-199 characters")
    if text != text.strip():
        raise ValueError("joke must not carry leading/trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    return text.encode("utf-8")


def main():
    payload = validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
