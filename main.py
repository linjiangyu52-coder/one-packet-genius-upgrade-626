#!/usr/bin/env python3
"""Entry for make.fun's "One Packet, One Genius Upgrade".

Writes one sentence (at most 180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

The upgrade: peanut butter whisked in off the heat with lime. The fat
emulsifies into the seasoned broth instead of floating on it, so the
sauce clings to every strand the way a satay sauce does, while the
lime keeps the richness bright rather than heavy. Both ingredients
are cheap, keep for months, and need no extra pan or cooking step.
"""

import argparse
import os
import sys

TITLE = "Satay-Slick Peanut Lime"

ENTRY = (
    "Off the heat, whisk a heaped spoon of peanut butter and a squeeze "
    "of lime into the broth, turning every strand satay-slick, nutty "
    "and tangy under a silky, clinging sauce."
)

MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Fail loudly if the entry would not pass the competition gate."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one terminal full stop, at the end.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")


def write_entry(path: str) -> None:
    validate(ENTRY)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read back and verify byte-for-byte, so a silent write problem
    # can never turn into a blank or truncated submission.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise IOError(f"read-back mismatch: {written!r} != {ENTRY!r}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"where to write the entry (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)
    write_entry(args.output)
    print(f"{TITLE}: wrote {len(ENTRY)} characters to {args.output}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
