#!/usr/bin/env python3
"""Entry for make.fun competition u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.

Writes exactly one line of text (the excuse) plus one trailing LF to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Stdlib only, deterministic,
ASCII output, no network access.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
FILE_NAME = "entry.txt"

ENTRY_LINE = (
    "I knew about your birthday for 3 weeks, set 2 alarms to buy the card, "
    "and used both to watch a man restore a rusty knife, which now looks "
    "great and you still got nothing."
)


def build_output_dir(path: str) -> str:
    os.makedirs(path, exist_ok=True)
    return path


def write_entry(path: str, line: str) -> str:
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    directory = build_output_dir(OUTPUT_DIR)
    target = os.path.join(directory, FILE_NAME)
    write_entry(target, ENTRY_LINE)
    print(target)


if __name__ == "__main__":
    main()
