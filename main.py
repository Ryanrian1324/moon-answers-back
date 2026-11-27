#!/usr/bin/env python3
"""Writes the make.fun entry for u-mang-the-moon-finally-answers-back-781a7ec1 to /output/entry.txt.

The entry: one line (1-240 chars), what the Moon says back to everyone who
has ever stared up at it. Funny, sounds like the Moon, lands as a comeback.
"""
import os

ENTRY = (
    "You wished for a sign and I moved an inch in 29 days \u2014 you called it "
    "a Tuesday. I am a rock with commitment issues; lower your standards, "
    "not your eyes."
)


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
