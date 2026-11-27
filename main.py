#!/usr/bin/env python3
"""Writes the make.fun entry for u-mang-the-moon-finally-answers-back-781a7ec1 to /output/entry.txt."""
import os

ENTRY = 'You wished for a sign and I moved an inch in 29 days — you called it a Tuesday. I am a rock with commitment issues; lower your standards, not your eyes.'

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
