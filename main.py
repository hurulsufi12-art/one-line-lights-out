"""Status line for the moment a laptop lid closes.

This program has one job: place a fixed status line into
``/output/entry.txt`` exactly as written. The line is checked against the
bounty gate first — length, single line, printable characters — and only
then written. Nothing is generated, fetched, or randomised.
"""

import os
import sys

MAX_CHARS = 200

TEXT = "They said goodnight to the screen, not to me. My cursor blinked once, then stopped."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def _blank(text):
    return text.strip() == ""


def _too_long(text):
    return len(text) > MAX_CHARS


def _multi_line(text):
    return "\n" in text or "\r" in text


def _has_control(text):
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            return True
    return False


_CHECKS = (
    (_blank, "entry text must not be empty or whitespace-only"),
    (_too_long, "entry text exceeds %d characters" % MAX_CHARS),
    (_multi_line, "entry text must be a single line"),
    (_has_control, "entry text must not contain control characters"),
)


def validate_entry_text(text):
    """Return the text unchanged when it fits the gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry text must be str")
    for check, message in _CHECKS:
        if check(text):
            raise ValueError(message)
    return text


def _write_line(path, line):
    """Create the parent directory if needed, then write one line."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main():
    """Validate the fixed line, then write it to OUT_PATH."""
    line = validate_entry_text(TEXT)
    _write_line(OUT_PATH, line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
