#!/usr/bin/env python3
"""Build the contest entry: one funny excuse line, written to entry.txt.

Output location comes from MAKEFUN_OUTPUT_DIR (default /output); the
directory is created if missing and the file gets world-readable perms.
"""

import os
import sys

OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_DIR = "/output"
FILE_NAME = "entry.txt"

# Gate: UTF-8, 1-200 chars including the trailing LF, one physical line,
# not only white space. We aim tighter: 151-199.
MIN_CHARS_WITH_LF = 151
MAX_CHARS_WITH_LF = 199

# The entry itself. One physical line, ASCII, and it must land in the
# 151-199 window once the trailing LF is counted.
ENTRY_TEXT = (
    "I set 14 alarms across 3 weeks for your birthday card, "
    "then silenced each one to finish an 11-part knife-restoration "
    "video. You got nothing. The knife looks incredible, honestly."
)


def output_path() -> str:
    """Resolve the entry path from the environment, not the cwd."""
    root = os.environ.get(OUTPUT_ENV, DEFAULT_DIR)
    return os.path.join(root, FILE_NAME)


def validate(text: str) -> int:
    """Gate the entry before anything touches disk. Returns its size
    with the trailing LF included; exits nonzero on any violation."""
    if "\n" in text or "\r" in text:
        sys.exit("entry must be one physical line")
    if not text.isascii():
        sys.exit("entry must be ASCII")
    if not text.strip():
        sys.exit("entry must not be blank")
    size = len(text.encode("utf-8")) + 1  # + the one trailing LF
    if not MIN_CHARS_WITH_LF <= size <= MAX_CHARS_WITH_LF:
        sys.exit(
            "entry is %d chars incl LF; must be %d-%d"
            % (size, MIN_CHARS_WITH_LF, MAX_CHARS_WITH_LF)
        )
    return size


def main() -> None:
    size = validate(ENTRY_TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = ENTRY_TEXT + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    print("wrote %s (%d bytes including the trailing LF)" % (path, size))


if __name__ == "__main__":
    main()
