#!/usr/bin/env python3
"""The Most Boring Object, Reviewed in One Line.

Writes one funny, true one-line review of the dullest everyday object
to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader's /output).
"""

import os
import sys

REVIEW = (
    "The doorstop: a rubber wedge that spends its whole life "
    "getting kicked by the door it keeps off the wall."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = REVIEW.strip()
    if not line or len(line) > 200 or "\n" in line:
        print(f"entry invalid: {len(line)} chars", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
