#!/usr/bin/env python3
"""Entry: The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze."""
import os

LINE = (
    "Five snoozes in, my alarm clock has stopped being a clock and quietly "
    "become a concerned life coach."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the finished line, trimmed of stray whitespace."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 139-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 139, "line must be 1..139 characters"
    assert "\n" not in compose_line(), "line must be a single line"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
