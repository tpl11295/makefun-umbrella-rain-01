#!/usr/bin/env python3
"""Entry for "Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse" (make.fun).

One sentence, inside the 1-200 character gate. The mechanism is a better
job offer: the umbrella does not merely break, it quits, because the gust
offered it work as a kite with better benefits than standing over its
owner's head in the rain. Shameless, almost reasonable for half a second,
and grounded in the gust itself.
"""

import os
import sys

LINE = (
    "I flipped inside out because the gust offered me a better job as a "
    "kite, and frankly the benefits beat standing over your head in the rain."
)


def validate(line):
    """Enforce the bounty gate: one sentence, 1-200 characters."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded")
    if len(line) < 1 or len(line) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    return line


def output_path():
    """Resolve the output file path from $OUTPUT_DIR."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    return os.path.join(out, "entry.txt")


def main():
    line = validate(LINE)
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d chars" % len(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
