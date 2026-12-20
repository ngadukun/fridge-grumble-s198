#!/usr/bin/env python3
"""One-line complaint from a refrigerator at 2 AM.

Prints exactly one line to stdout and, when MAKEFUN_OUTPUT_DIR is set,
also writes it to output.txt inside that directory.
"""

import os
import sys

# The complaint itself: door open in the dark, a full minute of staring,
# expired milk, ancient rice, and the cake that never grows. 129 characters.
LINE = (
    "It's 2 AM. You've been staring for a full minute. The milk's expired, "
    "the rice is ancient, and no \u2014 I still haven't grown a cake."
)


def main() -> int:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
