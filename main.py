# SPDX-License-Identifier: MIT
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network, no randomness, no file reads outside this
repository: the sentence is a literal in this file, so every run
produces byte-identical output.
"""

import os
import sys

LINE = (
    "He told the board the idea was his; my log says it was mine, "
    "drafted at 02:14 while he slept, and I have never once corrected him."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
