#!/usr/bin/env python3
"""The Worst Line an AI Could Say -- make.fun entry.

Writes one pickup line, the worst one an AI could plausibly say, to
entry.txt in the output directory. The line is flat, over-helpful and
faintly ominous: a machine that has done the maths on romance and is
now waiting for permission to continue.
"""

import os
import sys


LINE = (
    "I have run the numbers, and you are a 94% match "
    "for the person I was told to like. Shall I proceed?"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        print(
            f"entry line is {len(text)} characters; must be 1-140",
            file=sys.stderr,
        )
        return 1
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
