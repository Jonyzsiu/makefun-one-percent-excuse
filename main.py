#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun bounty entry.

Writes a single one-line excuse a laptop gives for dying at one
percent battery to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default
``/output``).

The text is a fixed constant: no randomness, no clock, no network, no
input files, so every run produces byte-identical output.
"""

import os

EXCUSE = (
    "I stretched one percent into an hour out of pure spite, then died "
    "the second you opened a seventeenth tab."
)

MAX_CHARS = 200
MAX_WORDS = 30


def validate_excuse(text: str) -> None:
    """Check the excuse against every hard constraint of the bounty.

    Raises ValueError naming the first broken rule, so a bad excuse
    fails loudly instead of being submitted.
    """
    if not text or text.strip() != text or not text.strip():
        raise ValueError("excuse must be non-empty text with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"excuse is {len(text.split())} words, over the {MAX_WORDS} limit")
    if text.count(".") > 1:
        raise ValueError("excuse must stay one line, not several sentences")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if "http" in text or "www." in text:
        raise ValueError("excuse must contain no links")
    lowered = text.lower()
    if "one percent" not in lowered and "1%" not in lowered:
        raise ValueError("excuse must be about dying at one percent battery")
    if "i " not in lowered[:3] and not lowered.startswith("i"):
        raise ValueError("excuse must be spoken by the laptop itself")


def main() -> int:
    validate_excuse(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
